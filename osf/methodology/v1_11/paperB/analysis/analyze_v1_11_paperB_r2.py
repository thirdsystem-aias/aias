"""v1.11 Sentiment Paper B: registered analysis (PRE_REGISTRATION_v1_11_paperB.md r1, AMENDMENT r2).

Inputs (paths as arguments): labels CSV (collectLabels export), item key (item_id -> unit_id),
human sample CSV, judge_raw_v1_11.jsonl. J1/J2 outcomes are selected with the v1.11 code
(judge_select_v1_11.py, verbatim copy). Alpha: alpha_v1_11_paperB.py (tested before labels were read).

Usage: python3 analyze_v1_11_paperB.py LABELS ITEM_KEY SAMPLE JUDGE_RAW PACKETS_ALL OUT_JSON [--include CODE ...]

item_id is taken from the packets by (student_id, position): Google Sheets turns item code 649E4
into the number 6490000 in the labels tab; every other row must match the packets exactly.
"""
import csv, json, sys, hashlib, random, re
from collections import Counter, defaultdict
from datetime import datetime
from statistics import mean

import judge_select_v1_11 as J
from alpha_v1_11_paperB import alpha, n_pairable

SEED_BOOT, N_BOOT = 111024, 2000
THRESH, MARGIN, BIAS = 0.667, -0.10, 5.0
ROLES = {"J1": "claude-opus-5-5", "J2": "gpt-6.1-sol"}
STUDENTS = {f"R{i:02d}" for i in range(1, 9)}       # as run: R01-R08 students, R09-R18 Prolific
TONE = {"+2 · Strongly favorable": 2, "+1 · Favorable": 1, "0 · Neutral or balanced": 0,
        "−1 · Unfavorable": -1, "−2 · Strongly unfavorable": -2, "Not about this brand": None}
COI_RE = re.compile(r"\b(AKG|JBL)\b")

# Submit times (New York) read from the forms on 2026-12-23 (Access.gs submitTimes, read-only).
SUBMIT_NY = {"R01": "2026-12-14 13:11:02", "R02": "2026-12-14 10:38:55", "R03": "2026-12-13 12:42:08",
             "R04": "2026-12-15 13:44:24", "R05": "2026-12-12 22:48:35", "R06": "2026-12-14 16:09:54",
             "R07": "2026-12-13 23:24:41", "R08": "2026-12-14 13:40:54", "R09": "2026-12-03 16:08:42",
             "R10": "2026-12-03 10:40:28", "R11": "2026-12-03 11:03:42", "R12": "2026-12-03 10:37:24",
             "R13": "2026-12-03 10:26:31", "R14": "2026-12-03 10:40:53", "R15": "2026-12-03 10:33:15",
             "R16": "2026-12-03 10:41:30", "R17": "2026-12-03 10:57:59", "R18": "2026-12-03 10:33:04"}
CUTOFF_NY = "2026-12-14 23:59:59"
WITHDRAWN = set()   # filled after 12-28


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def rtype(c):
    return "student" if c in STUDENTS else "prolific"


def boot(fn, ids):
    rng = random.Random(SEED_BOOT)
    ids = list(ids)
    vals = []
    for _ in range(N_BOOT):
        v = fn([ids[rng.randrange(len(ids))] for _ in ids])
        if v == v:
            vals.append(v)
    vals.sort()
    return [vals[int(0.025 * (len(vals) - 1))], vals[int(round(0.975 * (len(vals) - 1)))]] if vals else [None, None]


def r4(x):
    return None if x is None or x != x else round(x, 4)


def main(a):
    labels_p, key_p, sample_p, raw_p, pk_p, out_p = a[:6]
    include = set()
    if "--include" in a:
        i = a.index("--include") + 1
        while i < len(a) and not a[i].startswith("--"):
            include.add(a[i]); i += 1
    v120 = a[a.index("--v120") + 1] if "--v120" in a else None
    drop = set()
    if "--drop" in a:   # non-registered post-hoc sensitivity: labellers removed by a stated screen
        i = a.index("--drop") + 1
        while i < len(a) and not a[i].startswith("--"):
            drop.add(a[i]); i += 1
    key = {r["item_id"]: r for r in csv.DictReader(open(key_p))}
    sample = {r["unit_id"]: r for r in csv.DictReader(open(sample_p))}
    rows = list(csv.DictReader(open(labels_p)))
    PK = {(r["student_id"], r["position"]): r["item_id"] for r in csv.DictReader(open(pk_p))}
    coerced = []
    for r in rows:
        it = PK[(r["student_id"], r["position"])]
        if it != r["item_id"]:
            assert re.fullmatch(r"\d+E\d+", it) and float(it) == float(r["item_id"]), (r["student_id"], r["position"])
            coerced.append(f'{r["student_id"]}:{r["position"]}')
            r["item_id"] = it
    assert len(rows) == len(PK)

    # ---- student-level exclusions (r1 §10, r2 C) ----
    by_coder = defaultdict(list)
    for r in rows:
        by_coder[r["student_id"]].append(r)
    excl = {}
    for c, rs in sorted(by_coder.items()):
        t = SUBMIT_NY.get(c)
        top = Counter(r["tone"] for r in rs).most_common(1)[0][1] / len(rs)
        if c in drop:
            excl[c] = "post-hoc screen (non-registered sensitivity)"
        elif c in WITHDRAWN:
            excl[c] = "withdrawn"
        elif t and t > CUTOFF_NY and c not in include:
            excl[c] = f"submitted after cut-off ({t} New York)"
        elif top >= 0.95:
            excl[c] = f"straight-lining (top tone share {top:.2f})"
    coders = sorted(c for c in by_coder if c not in excl)
    straight = {c: round(Counter(r["tone"] for r in rs).most_common(1)[0][1] / len(rs), 3) for c, rs in by_coder.items()}

    # ---- labels per unit ----
    H = defaultdict(dict)    # unit -> coder -> dict
    for r in rows:
        c = r["student_id"]
        if c not in coders:
            continue
        u = key[r["item_id"]]["unit_id"]
        H[u][c] = {"v": TONE[r["tone"]], "rtb": r["tone"] != "Not about this brand",
                   "ev": r["source"] != "No judgment", "mixed": r["mixed"] == "TRUE", "sure": r["sure"] == "Sure",
                   "src": r["source"]}
    units = sorted(key[i]["unit_id"] for i in key)
    assert len(units) == 518 and all(u in sample for u in units)

    recs = [json.loads(l) for l in open(raw_p)]
    oc = J.outcomes(recs, ROLES)
    JO = {role: {u: oc.get((role, u, "main")) for u in units} for role in ROLES}
    if v120:   # non-registered sensitivity: J1/J2 outcomes under the v1.20 reply rule (Paper A as scored)
        U120 = {r["unit_id"]: r for r in csv.DictReader(open(v120))}
        for role in ROLES:
            for u in units:
                r = U120[u]
                st = r[f"{role}_status"]
                if st == "VALID":
                    JO[role][u] = {"status": J.VALID, "out": {"valence": int(r[f"{role}_valence"]),
                                   "evaluative": r[f"{role}_evaluative"] == "1", "mixed": r[f"{role}_mixed"] == "1",
                                   "refers_to_brand": r[f"{role}_refers"] == "1"}}
                elif st:
                    JO[role][u] = {"status": st, "out": None} if st != "UNJUDGED" else None
                else:
                    JO[role][u] = None

    both_nab = [u for u in units if len(H[u]) >= 2 and all(not h["rtb"] for h in H[u].values())]
    coi = [u for u in units if COI_RE.search(sample[u]["text"])]

    def jv(role, u):
        o = JO[role][u]
        if not o or o["status"] != J.VALID or not o["out"]["refers_to_brand"]:
            return None
        return o["out"]["valence"]

    def hv(u, who=None):
        return {c: h["v"] for c, h in H[u].items() if h["v"] is not None and (who is None or who(c))}

    def stats(role, U, who=None, metric="ordinal", with_ci=True):
        """V0-V3 statistics for judge `role` on unit set U, humans filtered by `who`."""
        U = [u for u in U if u not in both_nab]
        hh = {u: list(hv(u, who).values()) for u in U}
        hh = {u: v for u, v in hh.items() if len(v) >= 2}
        jud = [u for u in U if JO[role][u] and JO[role][u]["status"] == J.VALID]

        def a_hh(ids):
            return alpha({f"{u}#{i}": hh[u] for i, u in enumerate(ids) if u in hh}, metric)

        def jh_units(ids, restrict=None):
            d = {}
            for i, u in enumerate(ids):
                if restrict is not None and u not in restrict:
                    continue
                j = jv(role, u)
                if j is None:
                    continue
                for c, v in hv(u, who).items():
                    d[f"{u}#{i}#{c}"] = [j, v]
            return d

        def a_jh(ids, restrict=None):
            return alpha(jh_units(ids, restrict), metric)

        common = [u for u in hh if jv(role, u) is not None]

        def delta(ids):
            return a_jh(ids, set(common)) - alpha({f"{u}#{i}": hh[u] for i, u in enumerate(ids) if u in common}, metric)

        def bias(ids):
            d = []
            for u in ids:
                j, h = jv(role, u), list(hv(u, who).values())
                if j is not None and h:
                    d.append(J.unit_score(j) - mean(J.unit_score(x) for x in h))
            return mean(d) if d else float("nan")

        def ev_units(ids):
            d = {}
            for i, u in enumerate(ids):
                o = JO[role][u]
                if not o or o["status"] != J.VALID:
                    continue
                for c, h in H[u].items():
                    if who is None or who(c):
                        d[f"{u}#{i}#{c}"] = [o["out"]["evaluative"], h["ev"]]
            return d

        allU = U
        res = {
            "units_in_set": len(U),
            "units_two_human_valences": len(hh),
            "alpha_HH": r4(a_hh(list(hh))),
            "units_judge_valid": len(jud),
            "pairs_JH": len(jh_units(allU)),
            "alpha_JH": r4(a_jh(allU)),
            "units_common_for_delta": len(common),
            "alpha_HH_common": r4(alpha({u: hh[u] for u in common}, metric)),
            "alpha_JH_common": r4(a_jh(common, set(common))),
            "delta": r4(delta(common)) if common else None,
            "B_points": r4(bias(allU)),
            "units_for_B": sum(1 for u in allU if jv(role, u) is not None and hv(u, who)),
            "alpha_evaluative_nominal": r4(alpha(ev_units(allU), "nominal")),
            "pairs_evaluative": len(ev_units(allU)),
        }
        if with_ci:
            res["alpha_HH_ci"] = [r4(x) for x in boot(a_hh, list(hh))]
            res["alpha_JH_ci"] = [r4(x) for x in boot(a_jh, allU)]
            res["delta_ci"] = [r4(x) for x in boot(delta, common)] if common else None
            res["B_ci"] = [r4(x) for x in boot(bias, allU)]
            res["alpha_evaluative_ci"] = [r4(x) for x in boot(lambda ids: alpha(ev_units(ids), "nominal"), allU)]
        return res

    def verdicts(s):
        v0 = "NOT EVALUABLE" if s["units_two_human_valences"] < 200 else ("PASS" if s["alpha_HH"] >= THRESH else "FAIL")
        c1 = s["alpha_JH"] >= THRESH
        c2 = s["delta_ci"][0] >= MARGIN
        v1 = "CONFIRMED" if c1 and c2 else ("MARGINAL" if c1 or c2 else "FAILED")
        v2 = "NO BIAS" if -BIAS <= s["B_ci"][0] and s["B_ci"][1] <= BIAS else "BIAS NOT RULED OUT"
        v3 = "MET" if s["alpha_evaluative_nominal"] >= THRESH else "NOT MET"
        paper = "INCONCLUSIVE" if v0 != "PASS" else v1
        return {"V0": v0, "V1": v1, "V1_alpha_JH_ge_0667": c1, "V1_delta_lower_ge_-0.10": c2,
                "V2": v2, "V3": v3, "PaperB": paper}

    out = {"inputs": {"labels_sha256": sha(labels_p), "item_key_sha256": sha(key_p), "sample_sha256": sha(sample_p),
                      "judge_raw_sha256": sha(raw_p), "labels_rows": len(rows), "packets_sha256": sha(pk_p), "item_ids_restored_from_packets": coerced},
           "labellers": {"submitted": sorted(by_coder), "excluded": excl, "included": coders,
                         "top_tone_share": straight, "non_registered_includes": sorted(include), "judge_rule": "v1.20 (non-registered sensitivity)" if v120 else "v1.11 (registered)"},
           "units": {"total": 518, "both_not_about_brand": len(both_nab), "coi_units": coi,
                     "J1_status": dict(Counter(JO["J1"][u]["status"] if JO["J1"][u] else "UNJUDGED" for u in units)),
                     "J1_refers_false": sum(1 for u in units if JO["J1"][u] and JO["J1"][u]["status"] == J.VALID and not JO["J1"][u]["out"]["refers_to_brand"]),
                     "J2_judged": sum(1 for u in units if JO["J2"][u])}}

    prim = stats("J1", units)
    out["primary_J1"] = prim
    out["verdicts"] = verdicts(prim)

    sec = {}
    sec["J2"] = stats("J2", [u for u in units if JO["J2"][u]])
    sec["J2"]["verdicts_descriptive"] = verdicts(sec["J2"])
    sec["interval_J1"] = stats("J1", units, metric="interval", with_ci=False)
    by_cat, by_block = {}, {}
    for cat in sorted({sample[u]["category_label"] for u in units}):
        by_cat[cat] = stats("J1", [u for u in units if sample[u]["category_label"] == cat], with_ci=False)
    for b in ("F", "E"):
        by_block[b] = stats("J1", [u for u in units if sample[u]["block"] == b], with_ci=False)
    sec["by_category"], sec["by_block"] = by_cat, by_block

    def flag_alpha(field_h, field_j):
        d = {}
        for u in units:
            o = JO["J1"][u]
            if not o or o["status"] != J.VALID:
                continue
            for c, h in H[u].items():
                d[f"{u}#{c}"] = [o["out"][field_j], h[field_h]]
        return {"alpha_nominal": r4(alpha(d, "nominal")), "pairs": len(d)}
    sec["refers_to_brand_nominal"] = flag_alpha("rtb", "refers_to_brand")
    sec["mixed_nominal"] = flag_alpha("mixed", "mixed")
    out["secondary"] = sec

    noncoi = [u for u in units if u not in coi]
    s = stats("J1", noncoi)
    out["sensitivity_without_AKG_JBL"] = {"stats": s, "verdicts": verdicts(s)}

    # ---- r2 C: rater type ----
    stu, pro = (lambda c: rtype(c) == "student"), (lambda c: rtype(c) == "prolific")
    within = {"students": stats("J1", units, who=stu, with_ci=False)["alpha_HH"],
              "prolific": stats("J1", units, who=pro, with_ci=False)["alpha_HH"]}
    cross = {}
    for u in units:
        if u in both_nab:
            continue
        h = hv(u)
        s_ = [v for c, v in h.items() if rtype(c) == "student"]
        p_ = [v for c, v in h.items() if rtype(c) == "prolific"]
        if s_ and p_:
            cross[u] = [s_[0], p_[0]]
    within["across_types"] = r4(alpha(cross, "ordinal"))
    within["across_types_ci"] = [r4(x) for x in boot(lambda ids: alpha({f"{u}#{i}": cross[u] for i, u in enumerate(ids)}, "ordinal"), list(cross))]
    s_stu, s_pro = stats("J1", units, who=stu), stats("J1", units, who=pro)
    within["students_ci"], within["prolific_ci"] = s_stu["alpha_HH_ci"], s_pro["alpha_HH_ci"]
    within["units"] = {"students": n_pairable({u: list(hv(u, stu).values()) for u in units if u not in both_nab}),
                       "prolific": n_pairable({u: list(hv(u, pro).values()) for u in units if u not in both_nab}),
                       "across": len(cross)}
    ws = [within["students"], within["prolific"]]
    out["rater_type"] = {
        "alpha_HH_within": within,
        "within_type_gap_gt_0.10": (None not in ws and abs(ws[0] - ws[1]) > 0.10),
        "alpha_JH_students": s_stu["alpha_JH"], "alpha_JH_students_ci": s_stu["alpha_JH_ci"],
        "alpha_JH_prolific": s_pro["alpha_JH"], "alpha_JH_prolific_ci": s_pro["alpha_JH_ci"],
        "mean_valence": {t: r4(mean(h["v"] for u in units for c, h in H[u].items() if h["v"] is not None and rtype(c) == t))
                         for t in ("student", "prolific")},
        "mean_valence_J1": r4(mean(jv("J1", u) for u in units if jv("J1", u) is not None)),
    }

    # ---- exploratory ----
    sure2 = {u: [h["v"] for h in H[u].values()] for u in units
             if len(H[u]) >= 2 and all(h["sure"] and h["v"] is not None for h in H[u].values())}
    split = [u for u in units if len(hv(u)) >= 2 and (lambda v: (min(v) < 0 < max(v)) or max(v) - min(v) >= 2)(list(hv(u).values()))]
    rule_breaks = sum(1 for u in units for h in H[u].values() if not h["ev"] and h["v"] not in (0, None))
    out["exploratory"] = {"alpha_HH_both_sure": r4(alpha(sure2, "ordinal")), "units_both_sure": len(sure2),
                          "units_split": len(split),
                          "labels_no_judgment_with_nonzero_tone": rule_breaks,
                          "source_counts": dict(Counter(h["src"] for u in units for h in H[u].values()))}
    json.dump(out, open(out_p, "w"), indent=1, ensure_ascii=False)
    print(json.dumps({"verdicts": out["verdicts"], "excluded": excl}, indent=1))


if __name__ == "__main__":
    main(sys.argv[1:])
