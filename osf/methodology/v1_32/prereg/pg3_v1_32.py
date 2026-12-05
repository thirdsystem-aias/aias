"""v1.32 gate PG3 (section 8): the six category question texts per category are identical, byte for byte,
at t1, t2, t3, t4 and t5. Question texts only: no answer, window, judgement or score is read.

Sources: t1 to t3, the `question` column of the F rows of osf/methodology/v1_11/prereg/units_v1_11.csv (one
text per answer that has a window); t4, the same column of v1.15's units_v1_15.csv (branch v1.15); t4 and t5 as
sent, the Phase B `prompt` fields of osf/v42/prereg/probes_v0_42.jsonl (tag v0.42-prereg-r1) and
osf/v45/prereg/probes_v0_45.jsonl (tag v0.45-prereg-r1). Writes osf/methodology/v1_32/anchor/pg3_v1_32.json
(per wave and category: the number of distinct texts and the SHA-256 of each; the comparison; PASS or FAIL).
Run from the repository root: python3 osf/methodology/v1_32/prereg/pg3_v1_32.py
"""
import csv
import hashlib
import io
import json
import subprocess
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / "osf/methodology/v1_32/anchor/pg3_v1_32.json"


def h(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def git_show(spec: str) -> bytes:
    return subprocess.run(["git", "-C", str(ROOT), "show", spec], capture_output=True, check=True).stdout


def from_units(text: str) -> dict:
    csv.field_size_limit(10 ** 9)
    out = defaultdict(lambda: defaultdict(set))
    for r in csv.DictReader(io.StringIO(text)):
        if r["block"] == "F":
            out[r["wave"]][r["category"]].add(r["question"])
    return out


def from_probes(raw: bytes) -> dict:
    out = defaultdict(set)
    for line in raw.decode("utf-8").splitlines():
        if line.strip():
            d = json.loads(line)
            if d.get("phase") == "B":
                out["v0." + d["substrate"][1:]].add(d["prompt"])
    return out


def main() -> dict:
    u11 = (ROOT / "osf/methodology/v1_11/prereg/units_v1_11.csv").read_text(encoding="utf-8")
    u15 = git_show("v1.15:osf/methodology/v1_15/prereg/units_v1_15.csv").decode("utf-8")
    sets = {}
    for w, cats in {**from_units(u11), **from_units(u15)}.items():
        sets[w] = cats
    sets["t4_sent"] = from_probes(git_show("v0.42-prereg-r1:osf/v42/prereg/probes_v0_42.jsonl"))
    sets["t5_sent"] = from_probes(git_show("v0.45-prereg-r1:osf/v45/prereg/probes_v0_45.jsonl"))
    cats = sorted(sets["t5_sent"])
    rec = {"gate": "PG3", "waves": sorted(sets), "categories": cats, "per_category": {}}
    ok = True
    for c in cats:
        ref = sets["t5_sent"][c]
        row = {}
        for w in sorted(sets):
            s = sets[w].get(c, set())
            row[w] = {"n_texts": len(s), "sha256": sorted(h(x) for x in s), "equals_t5_sent": s == ref}
            ok = ok and s == ref
        rec["per_category"][c] = row
    rec["result"] = "PASS" if ok else "FAIL"
    OUT.write_text(json.dumps(rec, indent=2) + "\n", encoding="utf-8")
    return rec


if __name__ == "__main__":
    r = main()
    print(r["result"], {c: {w: (v["n_texts"], v["equals_t5_sent"]) for w, v in row.items()} for c, row in r["per_category"].items()})
