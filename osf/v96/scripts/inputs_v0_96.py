"""inputs_v0_96.py -- the list of tests and the registrations, from public files. Run once, before the coding.

usage: inputs_v0_96.py METHODOLOGY_JSON MANIFEST_JSON
Writes inputs/tests_v0_96.csv (258 tests with their published word) and inputs/registrations_v0_96.csv (tag, file, git blob).
"""
import csv, json, subprocess, sys
from pathlib import Path
S = Path(__file__).resolve().parents[1]

def git(*a):
    r = subprocess.run(["git", *a], cwd=S, capture_output=True)
    if r.returncode:
        raise SystemExit(r.stderr.decode())
    return r.stdout.decode("utf-8", "replace").strip()

m = json.load(open(sys.argv[1]))["ledger"]
with open(S / "inputs/tests_v0_96.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["id", "study", "month", "test", "published"])
    n = 0
    for s in m["studies"]:
        for t in s["tests"]:
            n += 1; w.writerow([f"t{n:03d}", s["id"], s["date"], t["name"], t["verdict"]])
man = json.load(open(sys.argv[2]))
with open(S / "inputs/registrations_v0_96.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["study", "ref", "date", "path", "blob"])
    for k, v in man.items():
        for p in v["files"]:
            if p.endswith((".md", ".py", ".json")):
                w.writerow([k, v["ref"], v["date"], p, git("rev-parse", f"{v['ref']}:{p}")])
print(n, "tests")
