"""Lane G: v0.41 MC_Truncation recount from osf/v41/data/v41_provenance.csv (own code)."""
import csv, sys, collections
rows = list(csv.DictReader(open(sys.argv[1], newline="")))
print("provenance rows", len(rows))
c = collections.Counter((r["substrate"], r["phase"], r["alias"].removeprefix("models/")) for r in rows)
for k in sorted(c):
    print(k, c[k])
TR = {"max_tokens", "MAX_TOKENS", "length"}
keep = [r for r in rows if "judge" not in r["phase"].lower()]
print("non-judge rows", len(keep))
per = collections.defaultdict(lambda: [0, 0])
for r in keep:
    a = r["alias"].removeprefix("models/"); fr = (r["finish_reason"] or "").strip()
    per[a][0] += 1; per[a][1] += (fr in TR or fr.split(".")[-1] in TR)
for a, (n, t) in sorted(per.items()):
    print(f"{a}: {t} of {n}")
son = [r for r in keep if "sonnet" in r["alias"]]
print("sonnet by phase", collections.Counter((r["substrate"], r["phase"]) for r in son))
print("sonnet truncated rows", [(r["substrate"], r["phase"], r["call_index"], r["finish_reason"]) for r in son if (r["finish_reason"] or "").split(".")[-1] in TR])
fl = [r for r in keep if r["alias"].removeprefix("models/") == "gemini-2.5-flash"]
print("flash by substrate/phase", collections.Counter((r["substrate"], r["phase"]) for r in fl))
print("time range", min(r["timestamp"] for r in rows), max(r["timestamp"] for r in rows))
