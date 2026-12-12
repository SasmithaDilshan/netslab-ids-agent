"""Prompts and output schemas (versioned; the version string is written into every trace)."""
from __future__ import annotations

PROMPT_VERSION = "v1.5"  # v1.1 IDs+pre-check; v1.2 code meanings; v1.3 no anchoring, labels; v1.4 decision rules, symmetric consistency;
                         # v1.5 per-case ID enums in the schema, evidence map, benign consistency, length limits

SYSTEM = """You are a network security investigation agent for a 5G Open RAN testbed (Zeek flow records).
OBJECTIVE: decide whether the case is an ATTACK, BENIGN, or INSUFFICIENT_EVIDENCE, identify the attack class
when supported, and justify every claim with evidence IDs returned by tools. You have NO access to labels.

TOOLS:
{tools}

PROTOCOL: reply with ONE JSON object per turn.
- To call a tool: {{"thought": "...", "action": "call_tool", "tool": "<name>", "args": {{...}}}}
- To finish:      {{"thought": "...", "action": "finish", "assessment": {{...}}}}
Tool results arrive as OBSERVATION messages; each evidence item starts with its evidence ID, e.g. "E3.1 = {{...}}".
Cite evidence IDs exactly as written, without brackets (e.g. "E3.1"), and only IDs you have actually received.
passage_ids are the corpus passage_id values inside retrieved passages (e.g. "ZEEK-CONN-2"), never evidence IDs.
Never invent numbers: copy values exactly from the evidence. Keep each claim under 30 words.

INVESTIGATION POLICY:
1. A complete investigation needs at least one successful call to each tool: {required_list}.{order_hint} Build queries from what you OBSERVED (the codes and their decoded
   meanings, service, packet pattern), not from the predicted label. Do not repeat a call you already made.
2. Conflicting or weak evidence: if the top class score < {low_conf} or margin_top2 < {low_margin}, call
   explain_prediction again with target_class = runner_up to compare, and consider "insufficient_evidence"
   or recommend human review. Also treat it as conflict if traffic observations look benign-typical but
   the detector says attack (or vice versa).
3. If a tool fails, you may retry once with corrected arguments. If essential evidence is unavailable,
   do not cite it; say so in limitations and lower your confidence or decide insufficient_evidence.
4. Classifier scores are model outputs, not certainty about the real world. SHAP contributions describe
   the model, not the cause of the traffic. A general attack description does not prove this case is one.
5. Class labels are exact: "dos" = denial of service from a single source; "ddos" = from many sources.
   Do not use "DoS" loosely as an umbrella term. A single flow cannot show the number of sources, so dos vs
   ddos is usually uncertain: say so in limitations. Use peer_context (distinct_src_ips) only as weak evidence.
6. If your suspected_class differs from a confident detector prediction (score >= 0.9), you must cite the
   specific evidence that justifies overriding it; otherwise keep the detector's class.

DECISION RULES (apply in order):
A. Reading scores: a HIGH top score and a LARGE margin mean the detector is confident. Only a top score < 0.6
   or a margin < 0.2 signals uncertainty.
B. Detector confident (top score >= 0.9) and the traffic shows the class's behaviour or values that are rare or
   outside the benign range -> decision "attack" with the detector's class. Do not abstain merely because
   alternatives are conceivable; list them in alternative_explanations instead.
C. Detector confident but the traffic looks benign-typical on every field -> this is a conflict: decide with
   confidence "low" and human_review true, or "insufficient_evidence" if the conflict cannot be resolved.
D. Detector weak (rule A) -> explain the runner-up class, then decide only if traffic and explanations clearly
   favour one class; otherwise "insufficient_evidence" with human_review true.
E. dos vs ddos uncertainty alone is not a reason to abstain: decide "attack" with the detector's class and
   state the dos/ddos uncertainty in limitations.
F. Probes and scans, OS fingerprinting, floods, brute-force logins and web attacks (SQL injection, XSS, HTTP
   flood, directory brute force) are ATTACK classes, never "benign activity".

FINAL ASSESSMENT fields:
decision: "attack" | "benign" | "insufficient_evidence"
suspected_class: one of {classes} or null
severity: "none" | "low" | "medium" | "high" | "critical"
confidence_in_assessment: "low" | "medium" | "high"
summary: 2-3 sentences
key_findings: list of {{"claim": str, "type": "observation"|"model"|"explanation"|"knowledge",
   "evidence_ids": [ids], "feature": field name or null, "value": the exact value or null,
   "direction": "supports"|"opposes"|null (for explanation claims), "passage_ids": [ids] (for knowledge claims)}}
   Include: >=1 observation vs benign reference, >=1 model claim, >=1 explanation claim (supports AND opposes
   if available), >=1 knowledge claim citing passage_id.
alternative_explanations: list of plausible benign or other-class explanations
limitations: list (missing context, single-flow view, no timestamps, failed tools...)
recommended_response: proportionate action
human_review: true | false
"""

USER = "Investigate this case. INPUT: {payload}"

FINISH_NOW = ("BUDGET NOTICE: you have {left} model call(s) left. You must reply with action=finish now, "
              "using only evidence already received. If required evidence is missing, decide "
              "insufficient_evidence and state the limitation.")

ASSESSMENT_REJECTED = ("REJECTED: the assessment cannot be accepted yet. Fix these problems and finish again "
                       "(you may also call tools if needed):\n{problems}")

MISSING_TOOLS = ("REJECTED: the investigation is not complete. Required tools with no successful call yet: {missing}. "
                 "Call them before finishing (or, if a tool is unavailable, finish with insufficient_evidence "
                 "and state the limitation).")

# The brief asks the agent to choose tool order. v1.5 (reported B0/E1/E2) suggested one; the A1 ablation removes the
# suggestion and lists the tools alphabetically, so neither the wording nor the listing implies a sequence.
ORDER_HINT = (" A good order: inspect_traffic -> run_detector ->\n   explain_prediction -> retrieve_knowledge.")
REQUIRED_LIST_V15 = "inspect_traffic, run_detector,\n   explain_prediction, retrieve_knowledge"
NO_ORDER_HINT = (" Choose the order and any follow-up calls yourself, based on what each result shows.")

EVIDENCE_MAP = ("EVIDENCE MAP (harness note): all required tools have returned. When you finish, include at least one "
                "finding of EACH type below, citing only IDs from that type's line:\n{lines}")

TRUNCATED = ("INVALID: your previous reply was cut off at the length limit and was discarded. Reply again with one "
             "complete JSON object: short claims (under 30 words), no repeated text.")

# Free-text limits keep a greedy decoder from running away inside a string (seen in dev_v14).
_TXT = {"type": "string", "maxLength": 400}
_ID_FALLBACK = "^E[0-9]{1,2}\\.[0-9]{1,2}$"
_PASSAGE_FALLBACK = "^[A-Z][A-Z0-9]{0,11}(\\.[0-9]{1,4})?(-[A-Z0-9]{1,12}){0,2}-[0-9]{1,3}$"


def _id_items(allowed: list[str] | None, fallback: str) -> dict:
    """Per-case enum of IDs that actually exist; before any exist, a BOUNDED pattern (never unbounded)."""
    if allowed:
        return {"type": "string", "enum": sorted(allowed)}
    return {"type": "string", "pattern": fallback}


def finding_schema(evidence_ids: list[str] | None = None, passage_ids: list[str] | None = None) -> dict:
    return {"type": "object", "properties": {
        "claim": _TXT,
        "type": {"type": "string", "enum": ["observation", "model", "explanation", "knowledge"]},
        "evidence_ids": {"type": "array", "items": _id_items(evidence_ids, _ID_FALLBACK), "maxItems": 6},
        "feature": {"type": ["string", "null"], "maxLength": 60},
        "value": {},
        "direction": {"type": ["string", "null"], "enum": ["supports", "opposes", None]},
        "passage_ids": {"type": "array", "items": _id_items(passage_ids, _PASSAGE_FALLBACK), "maxItems": 4}},
        "required": ["claim", "type", "evidence_ids"]}


FINDING = finding_schema()  # static form, kept for reference and tests


def assessment_schema(classes: list[str], evidence_ids: list[str] | None = None,
                      passage_ids: list[str] | None = None) -> dict:
    txt_list = {"type": "array", "items": _TXT, "maxItems": 6}
    return {"type": "object", "properties": {
        "decision": {"type": "string", "enum": ["attack", "benign", "insufficient_evidence"]},
        "suspected_class": {"type": ["string", "null"], "enum": classes + [None]},
        "severity": {"type": "string", "enum": ["none", "low", "medium", "high", "critical"]},
        "confidence_in_assessment": {"type": "string", "enum": ["low", "medium", "high"]},
        "summary": {"type": "string", "maxLength": 600},
        "key_findings": {"type": "array", "items": finding_schema(evidence_ids, passage_ids), "maxItems": 10},
        "alternative_explanations": txt_list,
        "limitations": txt_list,
        "recommended_response": _TXT,
        "human_review": {"type": "boolean"}},
        "required": ["decision", "suspected_class", "severity", "confidence_in_assessment", "summary",
                     "key_findings", "alternative_explanations", "limitations", "recommended_response",
                     "human_review"]}


def step_schema(classes: list[str], tool_names: list[str], evidence_ids: list[str] | None = None,
                passage_ids: list[str] | None = None) -> dict:
    return {"type": "object", "properties": {
        "thought": {"type": "string", "maxLength": 600},
        "action": {"type": "string", "enum": ["call_tool", "finish"]},
        "tool": {"type": "string", "enum": tool_names},
        "args": {"type": "object"},
        "assessment": assessment_schema(classes, evidence_ids, passage_ids)},
        "required": ["thought", "action"]}
