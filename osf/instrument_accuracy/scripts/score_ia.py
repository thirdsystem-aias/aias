#!/usr/bin/env python3
"""score_ia.py -- scores Part A and Part B once, by the rules of the pre-registration (sections 2 and 5). No model is called.

--part-a   data/ia_coded.csv                                     -> data/ia_verdicts_part_a.json
--part-b   key + coder CSVs (coded/names_coder1.csv, names_coder2.csv, names_adjudicator.csv, recognition_coder1.csv)
                                                                 -> data/ia_verdicts_part_b.json
"""
import csv
import json
import sys
from collections import defaultdict

import config_ia as K
from stats_ia import cp, label_high, label_low, ratio_with_design

CODED = K.DATA / "coded"


def rows_of(path):
    return list(csv.DictReader(open(path, newline="", encoding="utf-8")))


def once(path, obj):
    if path.exists():
        sys.exit(f"REFUSED: {path} exists (scored once)")
    path.write_text(json.dumps(obj, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


# ----------------------------------------------------------------------------- Part A
def rate(rows):
    n = [r for r in rows if r["recognized"] not in ("", None)]
    x = sum(int(r["recognized"]) for r in n)
    lo, hi = cp(x, len(n), K.CONF)
    return {"x": x, "n": len(n), "rate": x / len(n) if n else None, "lo": lo, "hi": hi}


def combine(labels):
    """Over the models of the claim: all CONFIRMED -> CONFIRMED; any FALSIFIED -> FALSIFIED; else UNDETERMINED."""
    v = list(labels)
    return "CONFIRMED" if v and all(x == "CONFIRMED" for x in v) else ("FALSIFIED" if "FALSIFIED" in v else "UNDETERMINED")


def false_alarms(coded, phase, expected, drop=()):
    out = {}
    for m in K.MODELS:
        r = rate([c for c in coded if c["phase"] == phase and c["arm"] == "invented" and c["model"] == m
                  and c["brand"] not in drop])
        enough = r["n"] >= K.MIN_ANSWERED * (expected - len(drop))
        r["label"] = label_low(r["lo"], r["hi"], K.FA_BAR) if enough else "UNDETERMINED"
        out[m] = r
    return {"per_model": out, "verdict": combine(out[m]["label"] for m in K.SERIES)}


def corrected_share(p, f):
    """Share of names a model knows if it says yes to every known name and to unknown ones at rate f (section 5.2)."""
    return None if p is None or f is None or f >= 1 else max(0.0, (p - f) / (1 - f))


def score_a(coded, t5_codes, recheck=()):
    """t5_codes: {(substrate, brand, model): 0/1} for the closed categories at the fifth wave. recheck: (name, phase)."""
    ny = sum(K.N_INVENTED[s] for s in K.YN_SUBS)
    res = {"H_FA_Closed": false_alarms(coded, "AY", ny), "H_FA_Open": false_alarms(coded, "AO", K.N_INVENTED["v23"])}
    anchor, desc = {}, {}
    for m in K.MODELS:
        mine = [c for c in coded if c["model"] == m]
        reg = [c for c in mine if c["arm"] == "registry" and c["phase"] == "AY"]
        if m in K.SERIES:
            pairs = [(int(c["recognized"]), t5_codes[(c["substrate"], c["brand"], m)]) for c in reg]
            a = sum(x == y for x, y in pairs) / len(pairs) if pairs else None
            anchor[m] = {"n": len(pairs), "agreement": a, "ok": a is not None and a >= K.ANCHOR_AGREE}
        d = {"registry_closed": rate(reg)}
        for arm in ("invented", "obscure", "registry"):
            for s in K.SUBS:
                d[f"{arm}_{s}"] = rate([c for c in mine if c["arm"] == arm and c["substrate"] == s])
        for form in ("bare", "cue"):
            for ph in ("AY", "AO"):
                d[f"invented_{ph}_{form}"] = rate([c for c in mine if c["arm"] == "invented" and c["form"] == form
                                                   and c["phase"] == ph])
        f, p = res["H_FA_Closed"]["per_model"][m], d["registry_closed"]["rate"]
        d["corrected_share_closed"] = {k: corrected_share(p, f[k]) for k in ("rate", "lo", "hi")}
        d["ambiguous_closed"] = sum(c["label"] == "ambiguous" for c in mine if c["phase"] == "AY")
        d["judge_errors"] = sum(c["label"] == "R_ERR" for c in mine)
        desc[m] = d
    res.update({"MC_Anchor": anchor, "descriptives": desc})
    if recheck:
        dy = {b for b, ph in recheck if ph == "AY"}
        do = {b for b, ph in recheck if ph == "AO"}
        res["S_Recheck"] = {"dropped": sorted(dy | do), "H_FA_Closed": false_alarms(coded, "AY", ny, dy),
                            "H_FA_Open": false_alarms(coded, "AO", K.N_INVENTED["v23"], do)}
    return res


# ----------------------------------------------------------------------------- Part B
def forms(rows):
    out = {}
    for r in rows:
        k = (r["sample_id"], r["brand"])
        if k in out:
            raise ValueError(f"coded twice: {k}")
        if r["form"] not in ("F", "S", "0"):
            raise ValueError(f"bad code: {r}")
        out[k] = r["form"]
    return out


def accuracy(key, ref, machine="machine", human=("F", "S"), where=lambda k: True):
    """Precision and recall of the machine code against the reference codes, clustered by answer within strata."""
    pre, rec, by = defaultdict(list), defaultdict(list), defaultdict(list)
    for k in key:
        if where(k):
            by[(k["wave"], k["substrate"], k["model"], k["condition"], k["sample_id"])].append(k)
    for g, ks in by.items():
        t = [(int(k[machine]), ref[(k["sample_id"], k["brand"])]) for k in ks]
        pre[g[:4]].append((sum(m and h != "0" for m, h in t), sum(m for m, _ in t)))
        rec[g[:4]].append((sum(m and h in human for m, h in t), sum(h in human for _, h in t)))
    return {"precision": ratio_with_design(pre, K.DEFF_FLOOR, K.CONF), "recall": ratio_with_design(rec, K.DEFF_FLOOR, K.CONF)}


def kappa(a, b):
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return None if pe == 1 else (po - pe) / (1 - pe)


def score_b(key, c1, c2, adj, rec_key=None, rec1=None):
    f1, f2, fa = forms(c1), forms(c2), forms(adj)
    cells = {(k["sample_id"], k["brand"]) for k in key}
    if set(f1) != cells:
        raise ValueError(f"coder 1 file does not cover the sample exactly ({len(set(f1) ^ cells)} cells differ)")
    if not set(f2) <= cells or not set(fa) <= cells:
        raise ValueError("coder 2 or adjudicator file holds cells outside the sample")
    diff = {(k["sample_id"], k["brand"]) for k in key if int(k["machine"]) != int(f1[(k["sample_id"], k["brand"])] != "0")}
    if not diff <= set(fa):
        raise ValueError(f"{len(diff - set(fa))} differences were not adjudicated")
    ref = {**f1, **{k: fa[k] for k in diff}}                      # the adjudicator decides differences only
    res = {}
    for h, r in (("H_Match_Precision", accuracy(key, ref)["precision"]), ("H_Match_Recall", accuracy(key, ref)["recall"])):
        res[h] = {**r, "verdict": label_high(r["lo"], r["hi"], K.ACC_BAR)}
    res["alongside"] = {"recall_registry_form_only": accuracy(key, ref, human=("F",))["recall"],
                        "coder1_unadjudicated": accuracy(key, f1),
                        "original_coding": accuracy(key, ref, machine="machine_original")}
    named = lambda f: int(f != "0")   # noqa: E731
    decoys = [k for k in fa if k not in diff]
    ab = sorted(f2)
    kp = kappa([named(f1[k]) for k in ab], [named(f2[k]) for k in ab]) if ab else None
    res["checks"] = {"cells": len(cells), "answers": len({k[0] for k in cells}), "differences": len(diff),
                     "differences_decided_for_machine": sum(named(fa[k]) != named(f1[k]) for k in diff),
                     "decoys": len(decoys), "decoys_overturned": sum(named(fa[k]) != named(f1[k]) for k in decoys),
                     "coder_kappa": kp, "coder_overlap_cells": len(ab), "coder_kappa_flag": kp is None or kp < K.KAPPA_FLAG}
    res["by"] = {f"{c}={v}": accuracy(key, ref, where=lambda k, c=c, v=v: k[c] == v)
                 for c in ("wave", "substrate", "model", "condition") for v in sorted({k[c] for k in key})}
    miss, extra = defaultdict(int), defaultdict(int)
    for k in key:
        h, m = named(ref[(k["sample_id"], k["brand"])]), int(k["machine"])
        if h and not m:
            miss[f"{k['substrate']} {k['brand']}"] += 1
        if m and not h:
            extra[f"{k['substrate']} {k['brand']}"] += 1
    rank = lambda d: dict(sorted(d.items(), key=lambda t: (-t[1], t[0])))   # noqa: E731
    res["errors_by_brand"] = {"missed": rank(miss), "added": rank(extra)}
    if rec_key is not None:
        r1 = {r["sample_id"]: r["form"] for r in rec1}
        if set(r1) != {r["sample_id"] for r in rec_key} or not set(r1.values()) <= {"Y", "0"}:
            raise ValueError("recognition sheet incomplete or badly coded")
        t = [(int(r["recognized"]), int(r1[r["sample_id"]] == "Y")) for r in rec_key]
        x = sum(a == b for a, b in t)
        lo, hi = cp(x, len(t), K.CONF)
        res["H_Judge_Accuracy"] = {"x": x, "n": len(t), "agreement": x / len(t), "lo": lo, "hi": hi,
                                   "verdict": label_high(lo, hi, K.JUDGE_BAR),
                                   "judge_yes_human_no": sum(a and not b for a, b in t),
                                   "judge_no_human_yes": sum(b and not a for a, b in t)}
    return res


def t5_codes():
    from sample_ia import git_bytes
    ref, folder = K.CODED[("t5", "original")]
    return {(s, r["brand"], r["model"]): int(r["recognized"]) for s in K.YN_SUBS
            for r in csv.DictReader(git_bytes(ref, f"{folder}/{s}_phase_a.csv").decode("utf-8").splitlines())}


def main():
    from sample_ia import KEYDIR, lock_commit
    if sys.argv[1:] not in (["--part-a"], ["--part-b"]):
        sys.exit(__doc__)
    lock_commit()
    if sys.argv[1] == "--part-a":
        rc = K.DATA / "recheck_ia.csv"
        coded = rows_of(K.DATA / "ia_coded.csv")
        phase = {c["brand"]: c["phase"] for c in coded if c["arm"] == "invented"}
        drop = [(r["name"], phase[r["name"]]) for r in rows_of(rc) if r["found"] == "yes"] if rc.exists() else []
        once(K.DATA / "ia_verdicts_part_a.json", score_a(coded, t5_codes(), drop))
    else:
        once(K.DATA / "ia_verdicts_part_b.json",
             score_b(rows_of(KEYDIR / "names_key.csv"), rows_of(CODED / "names_coder1.csv"),
                     rows_of(CODED / "names_coder2.csv"), rows_of(CODED / "names_adjudicator.csv"),
                     rows_of(KEYDIR / "recognition_key.csv"), rows_of(CODED / "recognition_coder1.csv")))


if __name__ == "__main__":
    main()
