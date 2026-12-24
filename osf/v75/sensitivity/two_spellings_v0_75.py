#!/usr/bin/env python3
"""two_spellings_v0_75.py -- the locked reader takes NARS and Rhode only with their usual capitals, so an answer that writes "Nars" or "rhode" counts as not naming them.
This counts those answers and shows the three tests with them counted. The registered codes, table and labels stay as they are. No model is called.

--count    after score_v0_75.py --code: how many answers are affected (needs the raw file and the codes)
--compare  after score_v0_75.py --run: the three tests again with these answers counted, beside the registered ones
Both write two_spellings_v0_75.json beside this file. The answers to the 28 questions by other authors were searched for both spellings: none has them."""
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent / "scripts"))
import config_v0_75 as K  # noqa: E402
import score_v0_75 as S  # noqa: E402

TWO = {("v0.21", "NARS"): S.pattern("NARS", "ci"), ("v0.20", "Rhode"): S.pattern("Rhode", "ci")}      # the second still leaves out "Rhode Island"
OUT = HERE / "two_spellings_v0_75.json"


def main(mode):
    J = lambda p: [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]      # noqa: E731
    probes, rows = J(K.PREREG / "probes_v0_75.jsonl"), S.read(K.DATA / "v75_coded.csv")
    text = {r["call_id"]: r["text"] for r in J(K.DATA / "v75_raw.jsonl") if r.get("status") == "ok" and (r.get("text") or "").strip() and not r.get("error")}
    pats, n, new = S.patterns(), Counter(), []
    for r in rows:
        got = set(filter(None, r["named"].split("|")))
        if got != set(S.named(text[r["call_id"]], r["category"], pats)):
            sys.exit("STOP: the codes don't come out again from the raw file")
        add = {u for (c, u), rx in TWO.items() if c == r["category"] and u not in got and rx.search(S.bare(text[r["call_id"]]))}
        n.update((u, r["model"]) for u in add)
        new.append({**r, "named": "|".join(sorted(got | add))})
    changed = sum(a["named"] != b["named"] for a, b in zip(rows, new))
    out = {"note": "No verdict. The registered codes and labels stay.", "answers_read": len(rows), "answers_affected": changed,
           "by_brand": {u: sum(k for (x, _), k in n.items() if x == u) for _, u in TWO}, "by_brand_and_model": {f"{u}, {m}": k for (u, m), k in sorted(n.items())}}
    if mode == "--compare":
        first, brands = json.loads((K.DATA / "v75_verdicts.json").read_text(encoding="utf-8")), S.read(K.PREREG / "brands_v0_75.csv")
        res, _ = S.score(new, brands, probes, S.other_questions(), full=False)
        pick = lambda v: {"held": v["H_Transfer"].get("held"), "loss": v["H_Typical"].get("loss"), "p": v["H_Typical"].get("p"), "reliability_6": v["H_Six"].get("value"), "style": v["H_Transfer"].get("style"),      # noqa: E731
                          "labels": {h: v[h]["verdict"] for h in S.HYPOTHESES}}
        out.update(registered=pick(first), with_the_two_spellings=pick(res), same_labels=pick(first)["labels"] == pick(res)["labels"])
    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=1, ensure_ascii=False))
    print(changed, "answers affected" + ("" if mode == "--count" else "; the labels are " + ("THE SAME" if out["same_labels"] else "DIFFERENT: the texts have to say so")))


if __name__ == "__main__":
    if sys.argv[1:] not in (["--count"], ["--compare"]):
        sys.exit(__doc__)
    main(sys.argv[1])
