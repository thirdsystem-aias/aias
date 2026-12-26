#!/usr/bin/env python3
"""kept_lines_check_v0_99.py -- does this study's reader find the same names in the lines that v0.80's reader keeps of an answer as in the full answer?
v0.80's answers aren't opened. The answers are the public ones of v0.71, v0.72 and v0.73 to questions that asked for five names or fewer, one per line.
Both programs read them as if they were skincare answers, so nearly every name is one without a known spelling. Prints counts, no names.
Needs the branches v0.71, v0.72, v0.73, v0.75 and v0.80 of origin. Usage: kept_lines_check_v0_99.py"""
import csv
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "osf/v99/scripts"))
import read_v0_99 as RD  # noqa: E402

CATEGORY, bad, total = "skincare", 0, 0


def show(branch, path):
    return subprocess.run(["git", "show", f"origin/{branch}:{path}"], cwd=ROOT, capture_output=True, text=True, check=True).stdout


with tempfile.TemporaryDirectory() as d:
    for b, f in (("v0.80", "osf/v80/scripts/names_v0_80.py"), ("v0.80", "osf/v80/scripts/config_v0_80.py"), ("v0.80", "osf/v80/prereg/names_v0_80.csv"), ("v0.75", "osf/v75/prereg/names_v0_75.csv")):
        p = Path(d) / f
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(show(b, f), encoding="utf-8")
    sys.path.insert(0, str(Path(d) / "osf/v80/scripts"))
    import names_v0_80 as N  # noqa: E402
    RD._CACHE[CATEGORY] = {RD.key(r["name"]): r["brand"] for r in csv.DictReader(show("v0.80", "osf/v80/prereg/names_v0_80.csv").splitlines()) if r["category"] == CATEGORY}
    for b in ("v0.71", "v0.72", "v0.73"):
        n = differ = names = 0
        k = b.replace("0.", "")
        for x in show(b, f"osf/{k}/data/{k}_raw.jsonl").splitlines():
            r = json.loads(x)
            q = (r.get("prompt") or "").lower()
            if r["status"] != "ok" or not (r.get("text") or "").strip() or "one per line" not in q or re.search(r"\b(ten|10)\b", q):
                continue
            full = RD.names(r["text"], CATEGORY)
            kept = RD.names("\n".join(y.replace("|", "/")[:60] for _, y in N.code(r["text"], CATEGORY)) + "\n\n", CATEGORY)
            n, names, differ = n + 1, names + len(full), differ + (set(full) != set(kept))
        print(f"{b}: {n} answers, {names} names, {differ} answers with other names in the kept lines")
        bad, total = bad + differ, total + n
print(f"ALL: {total} answers, {bad} differ")
sys.exit(1 if bad else 0)
