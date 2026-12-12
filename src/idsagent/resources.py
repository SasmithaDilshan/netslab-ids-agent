"""Resource + energy measurement for the investigation boundary.

Boundary (docs/DECISIONS.md D17): harness process (tools: data access, detector, SHAP, BM25) + the
local Ollama server/runner processes (LLM). Excluded: OS/background apps (subtracted only in the
idle-baseline variant), display, network, dataset preparation and training (reported separately).

Energy:
  * CodeCarbon (if installed) — on Apple Silicon it uses `powermetrics` (measured, needs sudo);
    otherwise it falls back to a TDP/constant-power model (modelled). We record which mode was used.
  * Our own modelled estimate is always reported too: E = sum(process CPU-seconds) * P_core,
    which scales with work actually done and is comparable across configurations on one machine.
"""
from __future__ import annotations

import os
import platform
import threading
import time

import psutil


def _ollama_procs():
    out = []
    for p in psutil.process_iter(["name", "cmdline"]):
        try:
            n = (p.info["name"] or "").lower()
            cmd = " ".join(p.info["cmdline"] or []).lower()
            if "ollama" in n or "ollama" in cmd or "llama-server" in n:
                out.append(p)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass
    return out


def hardware_info() -> dict:
    info = {"platform": platform.platform(), "machine": platform.machine(), "processor": platform.processor(),
            "cpu_count_logical": psutil.cpu_count(), "cpu_count_physical": psutil.cpu_count(logical=False),
            "ram_gb": round(psutil.virtual_memory().total / 2**30, 1), "python": platform.python_version()}
    try:
        if platform.system() == "Darwin":
            import subprocess
            info["chip"] = subprocess.run(["sysctl", "-n", "machdep.cpu.brand_string"], capture_output=True,
                                          text=True).stdout.strip()
    except Exception:
        pass
    return info


class Monitor:
    """Samples RSS and CPU time of harness + Ollama processes; optional CodeCarbon tracker."""

    def __init__(self, interval: float = 0.2, codecarbon: bool = True, core_watts: float | None = None,
                 out_dir: str | None = None, label: str = "run"):
        self.interval = interval
        self.me = psutil.Process(os.getpid())
        self.peak_self = 0
        self.peak_ollama = 0
        self._stop = threading.Event()
        self.core_watts = core_watts or float(os.environ.get("IDS_CORE_WATTS", "5.0"))
        self.cc = None
        self.cc_mode = "disabled"
        if codecarbon:
            try:
                from codecarbon import OfflineEmissionsTracker
                self.cc = OfflineEmissionsTracker(country_iso_code=os.environ.get("IDS_COUNTRY", "IRL"),
                                                  measure_power_secs=1, project_name=label,
                                                  log_level="error", tracking_mode="machine")
            except Exception as e:
                self.cc_mode = f"unavailable: {e}"

    def _cpu_seconds(self):
        tot = 0.0
        for p in [self.me] + _ollama_procs():
            try:
                t = p.cpu_times()
                tot += t.user + t.system
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass
        return tot

    def _loop(self):
        while not self._stop.is_set():
            try:
                self.peak_self = max(self.peak_self, self.me.memory_info().rss)
                s = 0
                for p in _ollama_procs():
                    try:
                        s += p.memory_info().rss
                    except (psutil.NoSuchProcess, psutil.AccessDenied):
                        pass
                self.peak_ollama = max(self.peak_ollama, s)
            except Exception:
                pass
            time.sleep(self.interval)

    def __enter__(self):
        self.t0 = time.perf_counter()
        self.cpu0 = self._cpu_seconds()
        self.th = threading.Thread(target=self._loop, daemon=True)
        self.th.start()
        if self.cc:
            try:
                self.cc.start()
                self.cc_mode = "started"
            except Exception as e:
                self.cc, self.cc_mode = None, f"start_failed: {e}"
        return self

    def __exit__(self, *exc):
        self._stop.set()
        self.th.join(timeout=2)
        self.wall = time.perf_counter() - self.t0
        self.cpu = self._cpu_seconds() - self.cpu0
        self.cc_result = None
        # Ollama's own report of loaded models (on Apple Silicon, weights sit in GPU-shared memory that
        # process RSS does not capture reliably). size = total bytes, size_vram = bytes resident on GPU.
        self.ollama_ps = None
        try:
            import requests
            r = requests.get(os.environ.get("OLLAMA_HOST", "http://localhost:11434").rstrip("/") + "/api/ps", timeout=3).json()
            self.ollama_ps = [{"model": m.get("name"), "size_mb": round(m.get("size", 0) / 2**20, 1),
                               "size_vram_mb": round(m.get("size_vram", 0) / 2**20, 1)} for m in r.get("models", [])]
        except Exception:
            pass
        if self.cc:
            try:
                self.cc.stop()
                d = self.cc.final_emissions_data
                self.cc_result = {"energy_kwh": d.energy_consumed, "cpu_energy_kwh": d.cpu_energy,
                                  "gpu_energy_kwh": d.gpu_energy, "ram_energy_kwh": d.ram_energy,
                                  "cpu_power_w": d.cpu_power, "gpu_power_w": d.gpu_power,
                                  "duration_s": d.duration, "cpu_model": d.cpu_model,
                                  "tracking_mode": d.tracking_mode}
            except Exception as e:
                self.cc_result = {"error": str(e)}
        return False

    def summary(self) -> dict:
        return {"wall_s": round(self.wall, 3), "cpu_seconds_harness_plus_ollama": round(self.cpu, 3),
                "peak_rss_harness_mb": round(self.peak_self / 2**20, 1),
                "peak_rss_ollama_mb": round(self.peak_ollama / 2**20, 1),
                "ollama_loaded_models": self.ollama_ps,
                "energy_modelled_j": round(self.cpu * self.core_watts, 2),
                "energy_model": f"cpu_seconds x {self.core_watts} W/core (modelled, IDS_CORE_WATTS)",
                "codecarbon": self.cc_result, "codecarbon_status": self.cc_mode}
