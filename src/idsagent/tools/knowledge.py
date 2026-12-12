"""Tool: retrieve_knowledge — BM25 over a small curated local corpus.

Why BM25 instead of dense embeddings (docs/DECISIONS.md D10): the corpus is ~26 passages full of
exact technical tokens (S0, REJ, SYN, slowloris, ssh); lexical matching is precise for such
tokens, deterministic, needs no extra model download, and costs ~0 energy. Passage tags are
appended to the indexed text to add domain synonyms.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from rank_bm25 import BM25Okapi

from .base import Context, ToolError

SCHEMA = {
    "name": "retrieve_knowledge",
    "description": ("Search the local security knowledge collection (MITRE ATT&CK, Zeek docs, RFC 4987, Nmap, "
                    "OWASP, NIST, dataset papers). Returns passages with passage IDs, source titles and URLs."),
    "args": {"query": "string (required) - describe what was OBSERVED (codes and their decoded meanings, service, "
                      "packet pattern); a separate query may test one competing hypothesis",
             "top_k": "int (optional, default 3, max 5)"},
}

_tok = re.compile(r"[a-z0-9]+")


def tokenize(s: str) -> list[str]:
    return _tok.findall(s.lower().replace("-", " ").replace("_", " "))


class KnowledgeBase:
    def __init__(self, path: Path):
        if not path.exists():
            raise ToolError(f"knowledge corpus missing: {path}")
        self.docs = [json.loads(l) for l in path.read_text().splitlines() if l.strip()]
        self.ids = {d["passage_id"]: d for d in self.docs}
        self.bm25 = BM25Okapi([tokenize(d["text"] + " " + " ".join(d["tags"]) + " " + d["title"])
                               for d in self.docs])

    def search(self, query: str, k: int) -> list[tuple[dict, float]]:
        scores = self.bm25.get_scores(tokenize(query))
        order = sorted(range(len(scores)), key=lambda i: -scores[i])[:k]
        return [(self.docs[i], float(scores[i])) for i in order if scores[i] > 0]


def run(ctx: Context, query: str, top_k: int = 3) -> dict:
    if not isinstance(query, str) or len(query.strip()) < 3:
        raise ToolError("query must be a non-empty string")
    try:
        top_k = max(1, min(int(top_k), 5))
    except (TypeError, ValueError):
        raise ToolError("top_k must be an integer")
    if ctx.compact:
        top_k = min(top_k, 2)
    hits = ctx.kb.search(query, top_k)
    ev = [{"kind": "passage", "passage_id": d["passage_id"], "source_title": d["title"], "url": d["url"],
           "bm25_score": round(s, 3), "text": d["text"]} for d, s in hits]
    return {"query": query, "evidence": ev, "n_hits": len(ev)}
