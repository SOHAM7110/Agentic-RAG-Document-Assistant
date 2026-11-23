"""python scripts/check_consistency.py
Fails (exit 1) if the numbers an interviewer would see disagree with each other or with the current repo:
  * results.json, results.md, retrieval_only.md and the README table must carry the same run fingerprint components;
  * the golden set must match eval/golden_set.lock (frozen);
  * results must not be STALE: golden set, index or code changed since they were produced (e.g. a chunking fix after the run)."""
import json, sys
sys.path.insert(0, ".")
from config import ROOT, RESULTS_DIR, GOLDEN_PATH
from eval import fingerprint as F

problems, notes = [], []
res_json = RESULTS_DIR / "results.json"
now = F.compute()
if not res_json.exists():
    problems.append("results/results.json missing - run the evaluation with --publish first")
    run_fp = None
else:
    run_fp = json.loads(res_json.read_text()).get("fingerprint")
    if not run_fp: problems.append("results.json has no fingerprint (produced by an older version) - regenerate it")

if run_fp:
    for comp, label in [("golden", "golden set"), ("index", "index (chunking/corpus)"), ("code", "pipeline code")]:
        if run_fp.get(comp) != now[comp]:
            problems.append(f"STALE: the {label} changed since the results were produced (run {run_fp.get(comp)} vs now {now[comp]}) - re-run before quoting them")
    md = RESULTS_DIR / "results.md"
    if not md.exists(): problems.append("results/results.md missing")
    else:
        fp_md = F.parse(md.read_text(encoding="utf-8"))
        if not fp_md or fp_md.get("id") != run_fp.get("id"): problems.append("results.md comes from a different run than results.json")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    block = readme.split("<!-- RESULTS:START -->")[-1].split("<!-- RESULTS:END -->")[0]
    fp_rd = F.parse(block)
    if not fp_rd: problems.append("README results block has no fingerprint (placeholder or old table) - run with --publish")
    elif fp_rd.get("id") != run_fp.get("id"): problems.append("README table comes from a different run than results.json")
    ro = RESULTS_DIR / "retrieval_only.md"
    if ro.exists():
        fp_ro = F.parse(ro.read_text(encoding="utf-8")) or {}
        for comp in ("golden", "index", "code"):
            if fp_ro.get(comp) != run_fp.get(comp):
                problems.append(f"retrieval_only.md differs from results.json in {comp} (different index/golden/code) - delete it or regenerate both"); break

lock = ROOT / "eval" / "golden_set.lock"
if lock.exists() and GOLDEN_PATH.resolve() == (ROOT / "eval" / "golden_set.jsonl").resolve():
    want = json.loads(lock.read_text())["sha256"]
    import hashlib
    got = hashlib.sha256(GOLDEN_PATH.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    if got != want: problems.append("golden_set.jsonl differs from golden_set.lock - the golden set must stay frozen once results exist (python -m eval.merge_golden --freeze to re-freeze deliberately)")
elif not lock.exists():
    notes.append("golden set is not frozen (eval/golden_set.lock missing)")

for n in notes: print("note:", n)
for p in problems: print("PROBLEM:", p)
print("consistent: all result files come from one run and match the current repo." if not problems else f"{len(problems)} problem(s).")
sys.exit(1 if problems else 0)
