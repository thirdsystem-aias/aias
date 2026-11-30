"""Lane G: split v0.23 Phase A provenance rows into the interrupted run and the full re-run
(by the largest time gap), then count token-limit endings on scored study calls only."""
import csv, sys, collections
from datetime import datetime
rows = list(csv.DictReader(open(sys.argv[1], newline="")))
TR = {"max_tokens", "MAX_TOKENS", "length"}
v23a = sorted([r for r in rows if r["substrate"] == "v23" and r["phase"] == "A"], key=lambda r: r["timestamp"])
ts = [datetime.fromisoformat(r["timestamp"]) for r in v23a]
gaps = [(ts[i + 1] - ts[i]).total_seconds() for i in range(len(ts) - 1)]
i = max(range(len(gaps)), key=gaps.__getitem__)
print("largest gap", gaps[i], "s between", v23a[i]["timestamp"], "and", v23a[i + 1]["timestamp"], "; rows before:", i + 1)
interrupted = {id(r) for r in v23a[: i + 1]}
print("interrupted per model", collections.Counter(r["alias"] for r in v23a[: i + 1]))
study = [r for r in rows if r["phase"] in ("A", "B") and id(r) not in interrupted]
print("study calls", len(study))
per = collections.defaultdict(lambda: [0, 0])
for r in study:
    a = r["alias"].removeprefix("models/"); fr = (r["finish_reason"] or "").strip()
    per[a][0] += 1; per[a][1] += (fr in TR or fr.split(".")[-1] in TR)
for a, (n, t) in sorted(per.items()):
    print(f"study only {a}: {t} of {n} ({100*t/n:.1f}%)")
