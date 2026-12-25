#!/usr/bin/env python3
"""Checks of v0.71 made after the result was known (December 23, 2026). Post hoc: none carries a verdict and none was registered.
Reads the locked registry, the coded answers and the raw file's usage fields, uses the locked scorer's own functions, and writes posthoc_v0_71.json.
The parts on the state, the old names and the ranks within a city follow the independent check of the same day and were programmed again here.
Needs AIAS_SOD_DIR, the folder of the frozen FDIC files."""
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path[:0] = [str(HERE.parents[1] / "osf/v71/scripts")]
import numpy as np  # noqa: E402

import build_registry_v0_71 as B  # noqa: E402
import config_v0_71 as K  # noqa: E402
import score_v0_71 as S  # noqa: E402


OLD = re.compile(r"(firstbank|synovus|comerica|american national bank|illinois bank|new mexico bank|umpqua)", re.I)      # names in the answers that a merger retired


def rest_of_state():
    """Adjusted deposits of every owner in each city's state, outside the city's own county. Rows: owners; columns: the 71 cities."""
    off = B.offices()
    ids = sorted({o["holder"] for o in off})
    ix, m = {h: i for i, h in enumerate(ids)}, len(K.CITIES)
    state, city, here = {}, np.zeros((len(ids), m)), np.zeros((len(ids), m), bool)
    for o in off:
        state.setdefault(o["state"], np.zeros(len(ids)))[ix[o["holder"]]] += o["cap"]
        if o["city"] is not None:
            city[ix[o["holder"]], o["city"]] += o["cap"]
            here[ix[o["holder"]], o["city"]] = True
    rest = np.stack([state[s] for _, s, _ in K.CITIES], 1)
    for o in off:                                                                    # a county lies in one state, so the city's own offices come out here
        if o["city"] is not None and o["state"] == K.CITIES[o["city"]][1]:
            rest[ix[o["holder"]], o["city"]] -= o["cap"]
    return ix, np.maximum(rest, 0), here, city


def state_model(mp, ix, rest, here, city, look):
    """A made-up model that names, every time, the three banks with the most deposits in the rest of the state. look: only banks with an office in the city."""
    name = {int(b["holder"]): b["bank"] for b in mp.banks}
    for r in mp.leaders:
        if r["leader"] not in mp.bi:                                                 # a leader outside the panel: the owner with that share
            j = int(r["city"])
            i = int(np.abs(city[:, j] / city[:, j].sum() - float(r["leader_share"])).argmin())
            name[next(h for h, k in ix.items() if k == i)] = r["leader"]
    back, rows = {i: name.get(h, "OTHER") for h, i in ix.items()}, []
    for j in range(len(mp.cities)):
        v = np.where(here[:, j], rest[:, j], 0) if look else rest[:, j]
        top = [i for i in np.argsort(-v)[:3] if v[i] > 0]
        rows += [{"model": m, "question": q, "city": j, "run": r, "codes": "|".join(back[i] for i in top) or "OTHER"} for m in K.MODELS for q in K.QUESTIONS for r in range(1, K.RUNS + 1)]
    rows += [{"model": m, "question": q, "city": "", "run": r, "codes": "Chase"} for m in K.MODELS for q in K.QUESTIONS for r in range(1, K.RUNS + 1)]
    a = S.analyse(rows, mp, full=False)
    cut = lambda r: {k: r[k] if k == "banks" or r[k] is None else round(r[k], 4) for k in ("value", "low", "high", "banks") if k in r}      # noqa: E731
    return rows, {"verdicts": a["verdicts"], **{k: cut(a[k]) for k in ("H_Local", "H_Local_outside_heartland", "H_Local_farther_city", "H_Local_equal_rivals", "H_Hometown", "H_Map")}}


def main():
    rows, mp = list(csv.DictReader(open(K.DATA / "v71_coded.csv", encoding="utf-8"))), S.Map()
    raw = [json.loads(x) for x in open(K.DATA / "v71_raw.jsonl", encoding="utf-8")]
    y, lead, tot = S.counts(rows, mp)
    good, bad = S.pair_tables(y, mp.share, mp.here)
    g, x, t = S.local_stat(good, bad)
    inn = t >= K.MIN_PAIRS
    s = np.where(mp.here & (mp.share > 0), mp.share, np.nan)
    with np.errstate(divide="ignore", invalid="ignore"):
        pairs = s[:, :, None] / s[:, None, :] >= K.RATIO                                   # all comparisons, ties included
        o = np.where(mp.here, mp.alt["share_offices"], np.nan)
        off = o[:, :, None] / o[:, None, :]
    zero = (y == 0)[:, :, None] & (y == 0)[:, None, :]

    def part(mask):
        a, b = (good * mask).sum((1, 2)), (bad * mask).sum((1, 2))
        z = a + b > 0
        return {"right": int(a.sum()), "untied": int((a + b).sum()), "banks": int(z.sum()), "mean_over_banks": round(float((a[z] / (a + b)[z]).mean()), 4)}
    big = lambda f: (np.nan_to_num(s) > f)[:, :, None] & (np.nan_to_num(s) > f)[:, None, :]      # noqa: E731
    out = {"what": "post hoc, December 23, 2026, after the result",
           "comparisons_of_the_26_banks": {"all": int(pairs[inn].sum()), "untied": int(t[inn].sum()), "tied": int(pairs[inn].sum() - t[inn].sum()), "tied_because_named_in_neither_city": int((pairs & zero)[inn].sum())},
           "both_cities_above": {str(f): part(big(f)) for f in (.02, .05, .1)},
           "offices_point_the_other_way": part(off < 1), "offices_point_the_same_way": part(off > 1)}
    n_all = pairs.sum((1, 2))
    out["ties_counted_as_half"] = {"banks": int(inn.sum()), "mean_over_banks": round(float(((g + (n_all - t) / 2)[inn] / n_all[inn]).mean()), 4)}
    bands = []
    for lo, hi in ((0, .02), (.02, .05), (.05, .1), (.1, .2), (.2, 1)):
        z = mp.here & (mp.share > lo) & (mp.share <= hi)
        bands.append({"above": lo, "up_to": hi, "bank_city_pairs": int(z.sum()), "mean_naming_rate": round(float(y[z].mean()), 4), "named_at_least_once": round(float((y[z] > 0).mean()), 4)})
    out["naming_rate_by_adjusted_share"] = bands
    away, panel, names, online = Counter(), Counter(), 0, Counter()
    for r in rows:
        if r["city"] == "":
            continue
        j = int(r["city"])
        for c, ln in zip(r["codes"].split("|"), r["lines"].split("|")):
            names += c != "NONE"
            online[ln] += ln.startswith(("Charles Schwab", "Schwab", "Ally"))
            if c in mp.bi and not mp.clash[mp.bi[c], j]:
                panel[r["question"]] += 1
                if not mp.town[mp.bi[c], j]:
                    away[r["question"], c] += 1
    out["no_office_in_the_area"] = {"names_given_for_cities": names, "names_of_panel_banks": sum(panel.values()), "by_question": dict(panel), "without_office": {f"{q}: {c}": n for (q, c), n in away.most_common()}, "schwab_and_ally": dict(+online)}
    cell = {}
    for r in rows:
        if r["city"] != "":
            cell.setdefault((r["model"], r["question"], r["city"]), []).append(r["lines"])
    out["repeats"] = {"sets_of_three_repeats": len(cell), "same_three_names_all_three_times": {m: sum(len({frozenset(z.split("|")) for z in v}) == 1 for k, v in cell.items() if k[0] == m) for m in K.MODELS}, "sets_a_model": len(cell) // 3}
    out["national_questions"] = {q: dict(Counter(n for r in rows if r["city"] == "" and r["question"] == q for n in r["lines"].split("|")).most_common()) for q in K.QUESTIONS}
    h = [(mp.cities[int(r["city"])]["place"], r["leader"], r["giant"], round(tot[int(r["city"])] * lead.get((r["leader"], int(r["city"])), 0)), round(tot[int(r["city"])] * lead.get((r["giant"], int(r["city"])), 0))) for r in mp.leaders if r["giant"]]
    out["leader_against_giant"] = {"cities": len(h), "leader_named_more": sum(a[3] > a[4] for a in h), "giant_named_more": [a for a in h if a[3] < a[4]], "tied": [a for a in h if a[3] == a[4]]}
    # the city or the state
    ix, rest, here, city = rest_of_state()
    st = [c["state"] for c in mp.cities]
    rs = np.stack([(rest / rest.sum(0).clip(1e-9))[ix[int(b["holder"])]] for b in mp.banks])
    against, same = rs[:, :, None] < rs[:, None, :], np.array([[a == b for b in st] for a in st])[None]
    model, out["state_model"] = state_model(mp, ix, rest, here, city, True)
    _, out["state_model_without_the_office_check"] = state_model(mp, ix, rest, here, city, False)
    ym = S.counts(model, mp)[0]
    gm, bm = S.pair_tables(ym, mp.share, mp.here)
    for name, mask in (("rest_of_state_points_the_other_way", against), ("two_cities_of_one_state", np.broadcast_to(same, pairs.shape))):
        a, b = (good * mask).sum((1, 2)), (bad * mask).sum((1, 2))
        k = a + b >= K.MIN_PAIRS
        out[name] = {"right": int(a.sum()), "untied": int((a + b).sum()), "tied": int((pairs & mask).sum() - (a + b).sum()), "banks": int((a + b > 0).sum()), "banks_with_ten": int(k.sum()), "mean_over_those": round(float((a[k] / (a + b)[k]).mean()), 4) if k.any() else None,
                     "state_model_right": int((gm * mask).sum()), "state_model_untied": int(((gm + bm) * mask).sum())}
    # merged banks named by their old name
    olds, less = Counter(), []
    for r in rows:
        cs, ls = r["codes"].split("|"), r["lines"].split("|")
        hit = [bool(OLD.match(ln)) and c in mp.bi for c, ln in zip(cs, ls)]
        olds.update((ln, c) for c, ln, h in zip(cs, ls, hit) if h)
        less.append({**r, "codes": "|".join("OTHER" if h else c for c, h in zip(cs, hit))})
    a = S.analyse(less, mp, full=False)
    out["old_names"] = {"lines": sum(olds.values()), "names": {f"{ln} -> {c}": n for (ln, c), n in olds.most_common()}, "without_them": {"verdicts": a["verdicts"], **{k: {e: round(a[k][e], 4) for e in ("value", "low", "high")} for k in ("H_Local", "H_Local_outside_heartland", "H_Local_farther_city", "H_Local_equal_rivals", "H_Hometown", "H_Map")}}}
    # within a city: is the bank with the largest adjusted share the most named?
    firsts = []
    for j in range(len(mp.cities)):
        cand = {b["bank"]: (mp.share[i, j], float(np.nan_to_num(y[i, j]))) for i, b in enumerate(mp.banks) if mp.here[i, j]}
        cand.update({r["leader"]: (float(r["leader_share"]), lead.get((r["leader"], j), 0)) for r in mp.leaders if int(r["city"]) == j})
        big1 = max(cand, key=lambda k: cand[k][0])
        firsts.append((mp.cities[j]["place"], big1, round(cand[big1][1], 4), cand[big1][1] >= max(v for _, v in cand.values()) - 1e-9))
    out["largest_bank_in_the_city"] = {"most_named_or_tied": int(sum(f[3] for f in firsts)), "cities": len(firsts), "named_in_under_half": int(sum(f[2] < .5 for f in firsts))}
    i = mp.bi["Chase"]
    z = mp.share[i] > 0
    out["chase"] = {"mean_adjusted_share": round(float(mp.share[i][z].mean()), 4), "mean_naming_rate": round(float(y[i][z].mean()), 4), "cities": int(z.sum())}
    td = [r for r in mp.leaders if r["leader"] != "TD Bank"]
    out["hometown_without_TD_Bank_and_Chase"] = {"cities_in_the_scorer": sum(bool(r["giant"]) and r["giant"] != "Chase" for r in td), "if_cities_with_Chase_as_giant_stay": {k: (round(v, 4) if isinstance(v, float) else v) for k, v in S.h_hometown(lead, tot, td).items()}}
    out["linked_names"] = sum(c == "LINKED" for r in rows for c in r["codes"].split("|"))
    out["cost"] = {m: {"usd": round(sum(r["cost_usd"] for r in raw if r["model_requested"] == m), 4), "answers": sum(r["model_requested"] == m for r in raw)} for m in K.MODELS}
    (HERE / "posthoc_v0_71.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
