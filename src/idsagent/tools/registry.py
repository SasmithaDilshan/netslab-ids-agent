"""Tool registry: name -> (schema, callable). Used by the harness."""
from __future__ import annotations

from . import knowledge, model_tools, traffic

TOOLS = {
    "inspect_traffic": (traffic.SCHEMA, traffic.run),
    "run_detector": (model_tools.DETECTOR_SCHEMA, model_tools.run_detector),
    "explain_prediction": (model_tools.EXPLAIN_SCHEMA, model_tools.explain_prediction),
    "retrieve_knowledge": (knowledge.SCHEMA, knowledge.run),
}


def describe(names=None) -> str:
    """Tool list for the system prompt; `names` sets the listing order (default: registry order)."""
    lines = []
    for name in (names or list(TOOLS)):
        schema = TOOLS[name][0]
        args = ", ".join(f"{k}: {v}" for k, v in schema["args"].items())
        lines.append(f"- {name}({args})\n  {schema['description']}")
    return "\n".join(lines)
