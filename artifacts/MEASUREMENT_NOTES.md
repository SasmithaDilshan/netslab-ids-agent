# Measurement notes for the reported runs (13 Dec 2026, prompt v1.5)

Read these before quoting any energy or CPU figure from `artifacts/comparison/` or `runs/*/summary.json`.

1. **CodeCarbon energy is an estimate, not a measurement.** CodeCarbon could not read the Apple power
   sensors (`powermetrics`) in this run and fell back to a constant power model on the Apple M1 Pro:
   15.3 W CPU, 0 W GPU, plus RAM. Its energy is therefore proportional to wall-clock time. It is valid for
   comparing arms on the same machine, but it omits GPU power, which does most of the inference work on
   Apple Silicon.
2. **The harness CPU-seconds energy model is invalid for E2.** When Ollama switched from the 7B to the
   1.5B model it started a new runner process; the CPU-time difference was computed across two processes
   and came out negative (`cpu_seconds_harness_plus_ollama: -8484.8`). The derived "energy_modelled_j" and
   the "-198%" in `comparison.md` are artefacts of this bug. Use CodeCarbon or latency for E2.
3. **D1 and D2 show `incomplete_rate = 1.0` by design**: a required tool is removed on purpose, and the
   status rule marks any investigation without all required tools as incomplete.
4. **The 24 test cases are enriched with hard cases** (12 of 24 chosen mostly from detector errors). The
   detector is right on 14 of 24 here against 92.8% on the full test split.
5. **Repeats.** B0, E1 and E2 ran 3 times; D1 and D2 once. B0 gave the same answer in all 3 repeats on 23 of
   24 cases.
