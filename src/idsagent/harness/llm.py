"""LLM backends.

OllamaLLM  : the submitted agent backend (open-weight models served locally by Ollama).
MockLLM    : deterministic test double used ONLY by unit tests / CI smoke runs, never for reported
             results. It exists so the harness, trace and validator can be tested without a model.
"""
from __future__ import annotations

import json
import time

import requests


class LLMError(Exception):
    pass


class OllamaLLM:
    def __init__(self, cfg: dict):
        a = cfg["agent"]
        self.url = a["ollama_url"].rstrip("/")
        self.model = a["model"]
        self.options = {"temperature": a["temperature"], "top_p": a["top_p"], "num_ctx": a["num_ctx"],
                        "seed": a["seed"]}
        self.timeout = a["budgets"]["max_wall_seconds"]

    def info(self) -> dict:
        """Model provenance for the trace: digest, parameter count, quantisation, licence."""
        try:
            r = requests.post(f"{self.url}/api/show", json={"model": self.model}, timeout=30).json()
            d = r.get("details", {})
            tags = requests.get(f"{self.url}/api/tags", timeout=30).json().get("models", [])
            digest = next((m.get("digest") for m in tags if m.get("name") == self.model or m.get("model") == self.model), None)
            ver = requests.get(f"{self.url}/api/version", timeout=10).json().get("version")
            lic = (r.get("license") or "").strip().splitlines()
            return {"backend": "ollama", "ollama_version": ver, "model": self.model, "digest": digest,
                    "family": d.get("family"), "parameter_size": d.get("parameter_size"),
                    "quantization_level": d.get("quantization_level"), "format": d.get("format"),
                    "license_first_line": lic[0] if lic else None, "options": self.options}
        except Exception as e:  # provenance must never crash an investigation
            return {"backend": "ollama", "model": self.model, "info_error": str(e), "options": self.options}

    def chat(self, messages: list[dict], schema: dict | None = None, max_tokens: int = 1024) -> dict:
        body = {"model": self.model, "messages": messages, "stream": False,
                "options": {**self.options, "num_predict": max_tokens},
                "format": schema or "json", "keep_alive": "10m"}
        t0 = time.perf_counter()
        try:
            r = requests.post(f"{self.url}/api/chat", json=body, timeout=self.timeout)
            r.raise_for_status()
        except requests.RequestException as e:
            raise LLMError(f"ollama request failed: {e}") from e
        j = r.json()
        return {"text": j["message"]["content"],
                "prompt_tokens": int(j.get("prompt_eval_count") or 0),
                "completion_tokens": int(j.get("eval_count") or 0),
                "wall_s": time.perf_counter() - t0,
                "load_s": (j.get("load_duration") or 0) / 1e9,
                "prompt_eval_s": (j.get("prompt_eval_duration") or 0) / 1e9,
                "eval_s": (j.get("eval_duration") or 0) / 1e9,
                # "length" = generation hit num_predict (cut off); "stop" = the model ended normally
                "done_reason": j.get("done_reason")}


class MockLLM:
    """Scripted policy that follows the protocol; for tests only."""

    def __init__(self, cfg: dict, final_override: dict | None = None):
        self.model = "mock-policy (tests only)"
        self.final_override = final_override
        self.n = 0

    def info(self):
        return {"backend": "mock", "model": self.model, "note": "test double, not an evaluated agent"}

    def chat(self, messages, schema=None, max_tokens=1024):
        self.n += 1
        case = json.loads(messages[1]["content"].split("INPUT:", 1)[1])["case_id"]
        seen = "\n".join(m["content"] for m in messages if m["role"] == "user")
        plan = [("inspect_traffic", {"case_id": case}), ("run_detector", {"case_id": case}),
                ("explain_prediction", {"case_id": case}),
                ("retrieve_knowledge", {"query": "SYN flood half-open S0 distributed sources"})]
        for tool, args in plan:
            if f"tool={tool} " not in seen:
                out = {"thought": f"need {tool}", "action": "call_tool", "tool": tool, "args": args}
                break
        else:
            import re
            ev = re.findall(r"(E\d+\.\d+) = ", seen)
            pids = re.findall(r'"passage_id": "([^"]+)"', seen)
            out = {"thought": "all evidence gathered", "action": "finish", "assessment": self.final_override or {
                "decision": "attack", "suspected_class": "dos", "severity": "medium",
                "confidence_in_assessment": "medium", "summary": "mock summary",
                "key_findings": [{"claim": "detector output", "evidence_ids": ev[:2], "type": "model",
                                  "feature": None, "value": None, "direction": None, "passage_ids": []},
                                 {"claim": "mechanism", "evidence_ids": ev[-1:], "type": "knowledge",
                                  "feature": None, "value": None, "direction": None, "passage_ids": pids[:1]}],
                "alternative_explanations": ["benign burst"], "limitations": ["single flow"],
                "recommended_response": "review", "human_review": True}}
        txt = json.dumps(out)
        return {"text": txt, "prompt_tokens": sum(len(m["content"]) for m in messages) // 4,
                "completion_tokens": len(txt) // 4, "wall_s": 0.0, "load_s": 0, "prompt_eval_s": 0, "eval_s": 0,
                "done_reason": "stop"}
