"""A short fingerprint of everything that determines an evaluation result: the golden set, the index, the code and (optionally) the models.
Every output file (results.md, results.json, retrieval_only.md, the README table) carries it, so files that came from different runs are detectable
(scripts/check_consistency.py) instead of silently disagreeing."""
from __future__ import annotations
import hashlib, json, re
from pathlib import Path
from config import GOLDEN_PATH, INDEX_DIR, ROOT

CODE_FILES = ["agent/graph.py", "agent/prompts.py", "agent/heuristics.py", "agent/baselines.py", "ingest/parse.py", "ingest/chunk.py",
              "retrieval/retriever.py", "retrieval/bm25.py", "retrieval/rerank.py", "retrieval/fusion.py", "retrieval/embed.py", "eval/judge.py", "eval/metrics.py"]


def _sha(data: bytes) -> str:
    return hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest()[:10]          # line-ending independent (Windows vs Linux checkouts)


def compute(models: str = "") -> dict:
    gold = Path(GOLDEN_PATH); chunks = Path(INDEX_DIR) / "chunks.jsonl"
    code = hashlib.sha256()
    for f in CODE_FILES:
        p = ROOT / f
        if p.exists(): code.update(p.read_bytes().replace(b"\r\n", b"\n"))
    fp = {"golden": _sha(gold.read_bytes()) if gold.exists() else "none",
          "n_golden": len([l for l in gold.read_text(encoding="utf-8").splitlines() if l.strip()]) if gold.exists() else 0,
          "index": _sha(chunks.read_bytes()) if chunks.exists() else "none",
          "n_chunks": len(chunks.read_text(encoding="utf-8").splitlines()) if chunks.exists() else 0,
          "code": code.hexdigest()[:10], "models": models}
    fp["id"] = hashlib.sha256(json.dumps(fp, sort_keys=True).encode()).hexdigest()[:10]
    return fp


def comment(fp: dict) -> str:
    return f"<!-- fingerprint: {json.dumps(fp, sort_keys=True)} -->"


def parse(text: str) -> dict | None:
    m = re.search(r"<!-- fingerprint: (\{.*?\}) -->", text)
    return json.loads(m.group(1)) if m else None


def describe(fp: dict) -> str:
    return (f"fingerprint `{fp['id']}`: golden `{fp['golden']}` ({fp['n_golden']} questions), index `{fp['index']}` ({fp['n_chunks']} chunks), "
            f"code `{fp['code']}`" + (f", models `{fp['models']}`" if fp.get("models") else ""))
