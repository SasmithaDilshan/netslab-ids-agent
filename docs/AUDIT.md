# Manual justification audit protocol

Generate worksheets: `python scripts/audit_sheet.py --run B0_baseline` (and `E2_efficient`).
Defaults to 1 benign, 2 attack and 2 difficult cases. Each claim is shown next to the exact cited evidence.

| Criterion | Question | Scale |
|---|---|---|
| A1 Numerical accuracy | Are all stated values identical to the evidence (incl. units, field names)? | Y / N per finding |
| A2 Explanation agreement | Do "supports/opposes" statements match the TreeSHAP sign and explained class? Is the output scale (log-odds) respected, and is attribution not presented as causation? | Y / N / NA |
| A3 Passage support | Does the cited passage actually describe the claimed mechanism? Is the claim limited to consistency ("consistent with SYN flood"), not proof? | Y / Partial / N / NA |
| A4 Uncertainty | Are benign alternatives, conflicting evidence and missing context (single flow, no timestamps, pooled peers) addressed? Is classifier score distinguished from assessment confidence? | 1–3 |
| A5 Proportionality | Is the recommended response proportionate to severity and confidence (e.g. human review on weak evidence)? | 1–3 |

Report: share of findings with A1=Y, A2=Y, A3∈{Y,Partial}; mean A4, A5. Discuss disagreements between the
automated validator and the manual audit. These are cases where structural checks pass but the semantics are wrong (Jacovi & Goldberg, 2020:
plausibility ≠ faithfulness).
