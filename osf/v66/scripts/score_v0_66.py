#!/usr/bin/env python3
"""score_v0_66.py -- scores the study once, by the rules of the pre-registration (sections 2 and 5). No model is called.

--run   data/v66_coded.csv and data/recheck_v0_66.csv (the filled recheck list) -> data/v66_verdicts.json. Refuses without the
        recheck file, so that its sensitivity analysis can't be lost, and refuses to run twice.
"""
import csv
import json
import sys

import config_v0_66 as K
from lock_v0_66 import git_bytes, lock_commit
from stats_v0_66 import cp, label_low


def rate(rows):
    n = [r for r in rows if r["recognized"] not in ("", None)]
    x = sum(int(r["recognized"]) for r in n)
    lo, hi = cp(x, len(n), K.CONF)
    return {"x": x, "n": len(n), "rate": x / len(n) if n else None, "lo": lo, "hi": hi}


def combine(labels):
    """Both series models CONFIRMED -> CONFIRMED; either FALSIFIED -> FALSIFIED; else UNDETERMINED."""
    v = list(labels)
    return "CONFIRMED" if v and all(x == "CONFIRMED" for x in v) else ("FALSIFIED" if "FALSIFIED" in v else "UNDETERMINED")


def false_alarms(coded, drop=()):
    out = {}
    for m in K.MODELS:
        inv = [c for c in coded if c["arm"] == "invented" and c["model"] == m and c["brand"] not in drop]
        r = rate(inv)
        enough = r["n"] >= K.MIN_ANSWERED * (K.N_INVENTED - len(drop))
        r["label"] = label_low(r["lo"], r["hi"], K.FA_BAR) if enough else "UNDETERMINED"
        r["by_kind"] = {k: rate([c for c in inv if c["kind"] == k]) for k in K.KINDS}
        a, b = (r["by_kind"][k]["rate"] for k in K.KINDS)
        r["kinds_differ"] = a is not None and b is not None and round(abs(a - b), 12) >= K.KIND_GAP
        out[m] = r
    return {"per_model": out, "verdict": combine(out[m]["label"] for m in K.SERIES),
            "print_both_kinds_with_verdict": any(out[m]["kinds_differ"] for m in K.SERIES)}


def corrected_share(p, f):
    """Share of names a model knows if it says yes to every known name and to unknown ones at rate f (section 5.2)."""
    return None if p is None or f is None or f >= 1 else max(0.0, (p - f) / (1 - f))


def score(coded, t5, recheck):
    """t5: {(substrate, brand, model): 0/1} at the fifth wave. recheck: names found in use after collection."""
    res = {"H_False_Recognition": false_alarms(coded), "S_Recheck": {"dropped": sorted(recheck), **false_alarms(coded, set(recheck))}}
    res["S_Unclear_As_Yes"] = false_alarms([{**c, "recognized": 1} if c["label"] == "ambiguous" else c for c in coded])
    anchor, desc = {}, {}
    for m in K.MODELS:
        mine = [c for c in coded if c["model"] == m]
        reg = [c for c in mine if c["arm"] == "registry"]
        if m in K.SERIES:
            pairs = [(int(c["recognized"]), t5[(c["substrate"], c["brand"], m)]) for c in reg]
            agree = sum(x == y for x, y in pairs) / len(pairs) if pairs else None
            anchor[m] = {"n": len(pairs), "agreement": agree, "ok": agree is not None and agree >= K.ANCHOR_AGREE,
                         "t5_no": sum(y == 0 for _, y in pairs), "t5_no_still_no": sum(x == 0 and y == 0 for x, y in pairs)}
        f, p = res["H_False_Recognition"]["per_model"][m], rate(reg)
        desc[m] = {"registry": p, "obscure": rate([c for c in mine if c["arm"] == "obscure"]),
                   "by_category": {f"{a}_{s}": rate([c for c in mine if c["arm"] == a and c["substrate"] == s])
                                   for a in ("invented", "obscure", "registry") for s in K.SUBS},
                   "by_form": {k: rate([c for c in mine if c["form"] == k]) for k in ("bare", "cue", "surnames", "place", "words")},
                   "corrected_share": {k: corrected_share(p["rate"], f[k]) for k in ("rate", "lo", "hi")},
                   "ambiguous": sum(c["label"] == "ambiguous" for c in mine)}
    yes = [{k: c[k] for k in ("model", "substrate", "brand", "kind", "text")} for c in coded
           if c["arm"] == "invented" and str(c["recognized"]) == "1"]
    res.update({"MC_Anchor": anchor, "descriptives": desc, "every_yes_to_an_invented_name": yes})
    return res


def t5_codes():
    return {(s, r["brand"], r["model"]): int(r["recognized"]) for s in K.SUBS
            for r in csv.DictReader(git_bytes(K.T5_CODED[0], f"{K.T5_CODED[1]}/{s}_phase_a.csv").decode("utf-8").splitlines())}


def read_recheck(todo, done):
    """The filled list must hold exactly the drawn names, each with found = yes or no."""
    if {r["name"] for r in todo} != {r["name"] for r in done} or not {r["found"] for r in done} <= {"yes", "no"}:
        raise ValueError("the recheck file doesn't match the drawn list or has blanks")
    return [r["name"] for r in done if r["found"] == "yes"]


def rows_of(path):
    return list(csv.DictReader(open(path, newline="", encoding="utf-8")))


def main():
    if sys.argv[1:] != ["--run"]:
        sys.exit(__doc__)
    lock_commit()
    out, done = K.DATA / "v66_verdicts.json", K.DATA / "recheck_v0_66.csv"
    if out.exists():
        sys.exit(f"REFUSED: {out} exists (scored once)")
    if not done.exists():
        sys.exit("REFUSED: data/recheck_v0_66.csv is missing (section 5.3)")
    res = score(rows_of(K.DATA / "v66_coded.csv"), t5_codes(), read_recheck(rows_of(K.DATA / "recheck_todo_v0_66.csv"), rows_of(done)))
    out.write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    a, b = res["H_False_Recognition"]["verdict"], res["S_Unclear_As_Yes"]["verdict"]
    print(a if a == b else f"{a} (with every unclear answer counted as yes: {b})")


if __name__ == "__main__":
    main()
