#!/usr/bin/env python3
"""Fills the v1.05 paper from the scorer's files. No figure is typed and nothing is scored again. Written after the result.
  fill_paper_v1_05.py --data DATA --out DIR --released [--final] [--date "4 January 2027"]"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
import kit_v1_05 as K  # noqa: E402
import values_v1_05 as V  # noqa: E402

HERE = Path(__file__).resolve().parent
TAG = "v1.05-prereg-r1"
WORLDS = {"Only fame and luck": "Only fame and luck", "Only money moves the names": "Only money moves the names", "Only the writers differ, a little": "Only the writers differ, a little", "Only the writers differ, a lot": "Only the writers differ, a lot",
          "The writers differ a lot, and special needs are strong": "The writers differ a lot, and needs are strong", "Special needs, middling": "Needs, middling", "Special needs, strong": "Needs, strong",
          "Special needs, strong, and the writers differ a little": "Needs, strong, and the writers differ a little", "Special needs, strong, and money moves the names": "Needs, strong, and money moves the names"}


def worlds():
    """Rows of the table in section 6 of the registration, as printed there"""
    rows = {r[0]: r for r in K.rows(K.section(V.REG.read_text(encoding="utf-8"), 6))}
    return "\n".join(f"| {n} | {rows[k][3]} | {rows[k][4]} | {rows[k][5]} | {rows[k][6].split(' (')[0]} | {rows[k][7]} |" for k, n in WORLDS.items())


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--data", type=Path, required=True), a.add_argument("--out", type=Path, required=True), a.add_argument("--date", default="[to be filled: date]")
    a.add_argument("--released", action="store_true"), a.add_argument("--final", action="store_true")
    a = a.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    res, r = V.Result(a.data, a.released), V.registered()
    line = lambda xs: "| " + " | ".join(map(str, xs)) + " |"      # noqa: E731
    commit = subprocess.run(["git", "log", "-1", "--format=%h", TAG + "^{commit}"], cwd=K.ROOT, capture_output=True, text=True).stdout.strip()[:8] or K.stop("no tag")
    for k, x in {"paper_date": a.date, "lock_commit": commit, "lock_day": r["LOCK"], "WORLDS": worlds(), "COI": r["COI"], "INTERESTS": r["INTERESTS"], "AI": r["AI"], "DO": r["DO"], "DO_REPORT": r["DO:report"], "NO_SAY": r["NO SAY"],
                 "status": f"Working paper, {a.date}" if a.final else "DRAFT.", "KINDS": "\n".join(map(line, res.by_kind())), "AIS": "\n".join(map(line, res.by_ai())), "CATEGORIES": "\n".join(map(line, res.categories()))}.items():
        res.set(k, "text", x, "set at the build")
    t = (HERE / "v1_05_paper_template.md").read_text(encoding="utf-8").replace("\\texttt{ {{lock_commit}} }", "\\texttt{{{lock_commit}}}")
    t, used = K.fill(t, res)
    assert not re.search(K.EMPLOYER, t.split("# Declarations")[0] + t.split("# References")[1]), "the employer is named only in the Declarations"
    if a.final and re.search(r"\[to be", t):
        K.stop("an open [bracket] is left")
    (a.out / "PAPER.md").write_text(t, encoding="utf-8")
    (a.out / "provenance.json").write_text(json.dumps({"made_up": res.madeup, "outcome": res.h, "values": {k: res.prov[k] for k in sorted(used) if res.prov[k]["value"] != "text"}}, indent=1, ensure_ascii=False, default=str) + "\n", encoding="utf-8")
    print("paper:", len(used), "values")


if __name__ == "__main__":
    main()
