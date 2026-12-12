#!/usr/bin/env python3
"""L3 of the v1.34 Grounding redesign pre-registration (r1): counts and legs of G*_cite on the archived t4 and t5
waves, from the locked functions of v1.13 and v1.22. No network, no model call, no cost. Archived data only.

Two-provider set: only the Anthropic and OpenAI answers of each wave are selected. Google records are filtered out
before any source field is read, parsed or scored. The comparators P and C* are read from each wave's own brand
table as v1.22 read them (N3 columns; Google's search-off answers are not grounded results).

Seeds are those of the v1.34 pre-registration (section 3.7). Nothing here is a verdict of the study: every value is
declared "seen" in the pre-registration and changes nothing in its sections 2 to 6.

Usage:
  python3 l3_archived_counts_v1_34.py --v42 DIR --v45 DIR --v112 DIR [--out FILE]
    --v42   the v0.42 phase folder (data/t4_raw.jsonl, data/coded, v42_brand_table.csv)
    --v45   the v0.45 phase folder (data/t5_raw.jsonl, data/coded)
    --v112  a folder with v1.12's v112_unit_table.csv and v112_verdicts.json (commit 711d2007)
"""
import argparse
import collections
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
REPO = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(REPO / "osf/methodology/v1_22/scripts"))
import score_v1_22 as S  # noqa: E402  (v1.22's locked scorer; imports v1.13's locked scorer as A)

A = S.A
V112_COMMIT_TAG = "49efc473a63f415b9ae3eaa86811ca62fd81b91a"      # v1.12-prereg-r1 (the scorer is read at this commit)
SEEDS = {"HG1": 134001, "HG2": 134002, "HG3": 134003, "HG4": 134004, "HG3b": 134005}
NP = 10000
TWO = (A.FABLE, A.GPT6)
S._GUARD["passed"] = True        # t5 was read by v1.22 Stage 1 already; archived data only, no network

units, classes = A.load_brand_domains(), A.load_classes()


def load_two(label, raw, coded_dir, bt_path):
    records = A.read_jsonl(raw)
    recs = A.dedupe_calls(records)
    coded_a, coded_b = S.read_coded(coded_dir)
    named = A.named_index(coded_b, units)
    two_recs = [r for r in recs if r.get("model_requested") in TWO]       # Google records leave here
    cat = A.select_calls(two_recs, TWO, "S1", "B")
    for r in [r for r in two_recs if r.get("condition") == "S1" and A.is_answered(r)]:
        A.answer_sources(r, classes, set(), A.PRIMARY_FIELD)
        A.answer_sources(r, classes, set(), A.CITED_FIELD)
    answered = {m: sum(r["model_requested"] == m for r in cat) for m in TWO}
    dropped = [m for m in TWO if answered[m] < S.ANSWERED_MIN * S.S1_CALLS_PER_MODEL]
    src = A.build_answers(cat, named, units, classes)
    cit = A.build_answers(cat, named, units, classes, A.CITED_FIELD)
    mq2, mqc = A.mq2_search_use(src, TWO), A.mq2_search_use(cit, TWO)
    dropped += [m for m in TWO if mq2[m]["dropped_from_g_star"] and m not in dropped]
    kept = [m for m in TWO if m not in dropped]
    src = [a for a in src if a["model"] in kept]
    cit = [a for a in cit if a["model"] in kept]
    btab = A.read_csv(bt_path)
    excluded = A.t4_excluded(records)
    P = {c: A.p_t4(btab, coded_a, units, c, A.PANELS["N3"], excluded) for c in ("S0", "S1")}
    C = {c: A.c_star_t4(btab, coded_b, units, c, A.PANELS["N3"], excluded) for c in ("S0", "S1")}
    return dict(src=src, cit=cit, kept=kept, dropped=dropped, answered=answered, mq2=mq2, mqc=mqc, P=P, C=C,
                raw_sha=S.sha256_file(raw), bt_sha=S.sha256_file(bt_path))


def brief(t):
    def r4(v):
        return round(v, 4) if isinstance(v, float) else v
    return {"verdict": t["verdict"],
            "legs": [{"condition": x.get("condition"), "n": x["n"], "rho_w": r4(x["rho_w"]), "p": r4(x["p"]),
                      "ci90": None if not x.get("ci90") else [r4(x["ci90"]["lo"]), r4(x["ci90"]["hi"])],
                      "below_n_floor": x["below_n_floor"]} for x in t["legs"]]}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--v42", required=True)
    ap.add_argument("--v45", required=True)
    ap.add_argument("--v112", required=True)
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    v42, v45 = Path(a.v42), Path(a.v45)
    paths = {"t4": (v42 / "data/t4_raw.jsonl", v42 / "data/coded", v42 / "v42_brand_table.csv"),
             "t5": (v45 / "data/t5_raw.jsonl", v45 / "data/coded",
                    REPO / "osf/methodology/v1_22/data/t5_brand_table_v1_22.csv")}
    W = {l: load_two(l, *p) for l, p in paths.items()}
    out = {"scorer_sha256": S.sha256_file(S.__file__), "v113_scorer_sha256": S.sha256_file(A.__file__),
           "seeds": SEEDS, "draws": NP}
    g = {}
    for l, w in W.items():
        gc, stc = S.gstar(w["cit"], units)
        gs_, sts = S.gstar(w["src"], units)
        g[l] = {"cite": gc, "src": gs_}
        rc = [k for k, v in gc.items() if v is not None]
        rs = [k for k, v in gs_.items() if v is not None]
        cmp_ = [(stc[k]["g"], sts[k]["g"]) for k in units if stc[k]["m"] > 0]
        out[l] = {
            "raw_sha256": w["raw_sha"], "brand_table_sha256": w["bt_sha"], "panel_kept": w["kept"],
            "dropped": w["dropped"], "answered": w["answered"], "answers_kept": len(w["cit"]),
            "MQ2_on_sources": {m: {k: w["mq2"][m][k] for k in ("answers", "with_source", "share")} for m in TWO},
            "MQ_C_on_citations": {m: {k: w["mqc"][m][k] for k in ("answers", "with_source", "share")} for m in TWO},
            "rated_G_star_cite": len(rc), "rated_G_star_sources_same_two_models": len(rs),
            "rated_cite_by_category": dict(collections.Counter(k[0] for k in rc)),
            "MQ5_cite": A.mq5_degenerate(gc), "MQ5_sources": A.mq5_degenerate(gs_),
            "units_with_named_answers": len(cmp_),
            "c_b_equals_g_b": sum(1 for x, y in cmp_ if x == y),
            "c_b_differs_from_g_b": sum(1 for x, y in cmp_ if x != y),
        }
        mq5 = A.mq5_degenerate(gc)
        out[l]["HG1_like"] = brief(S.sep_test(gc, w["P"], SEEDS["HG1"], NP, A.N_BOOT, True, (), mq5["failed"]))
        out[l]["HG2_like"] = brief(S.sep_test(gc, w["C"], SEEDS["HG2"], NP, A.N_BOOT, True, (), mq5["failed"]))
        out[l]["HG1_like_on_sources_same_two_models"] = brief(
            S.sep_test(gs_, w["P"], SEEDS["HG1"], NP, A.N_BOOT, True, (), A.mq5_degenerate(gs_)["failed"]))
        runs = A.per_run_maps(w["cit"], units, (1, 2, 3), A.FLOOR_G_RUN)
        t = A.reliability_test(runs, SEEDS["HG3b"], NP, True, ())
        out[l]["per_run"] = {
            "rated_by_run": {str(r): sum(1 for v in m.values() if v is not None) for r, m in runs.items()},
            "pairs": [{"pair": list(p["pair"]), "n": p["n"], "rho_w": None if p["rho_w"] is None else round(p["rho_w"], 4),
                       "qualifies": p["qualifies"]} for p in t["pairs"]],
            "n_qualifying_pairs": t["n_qualifying_pairs"], "verdict": A.reliability_verdict(t)}
        out[l]["answers_with_citation"] = {m: sum(1 for x in w["cit"] if x["model"] == m and x["sources"]) for m in TWO}
        out[l]["answers_with_source"] = {m: sum(1 for x in w["src"] if x["model"] == m and x["sources"]) for m in TWO}
    both = [k for k in units if g["t4"]["cite"].get(k) is not None and g["t5"]["cite"].get(k) is not None]
    out["rated_both_t4_t5"] = {"n": len(both), "by_category": dict(collections.Counter(k[0] for k in both))}
    rt = S.retest_leg(g["t4"]["cite"], g["t5"]["cite"], units, SEEDS["HG3"], NP, 2000)
    out["HG3_like_t4_t5"] = {k: (round(v, 4) if isinstance(v, float) else v) for k, v in rt.items()}
    # HG4: v1.12's Cov* (column cov_star_N3), read as v1.13's H6 reader reads it
    v112 = Path(a.v112)
    scorer = A.v112_scorer_sha256(V112_COMMIT_TAG)
    src = A.read_v112_cov(str(v112 / "v112_unit_table.csv"), scorer, V112_COMMIT_TAG)
    cov = A.ranking_map(src, units)
    out["HG4_input"] = {k: src[k] for k in ("sha256", "verdicts_sha256", "prereg_tag", "v1_12_commit", "scorer_sha256",
                                              "column", "panel", "condition", "units_in_table", "rated_units")}
    for l in ("t4", "t5"):
        leg = A.sep_leg(g[l]["cite"], cov, SEEDS["HG4"], NP, A.N_BOOT)
        out[l]["HG4_like"] = brief({"verdict": A.sep_verdict([leg]), "legs": [dict(leg, condition="Cov*")]})
    txt = json.dumps(out, indent=1, default=str)
    if a.out:
        Path(a.out).write_text(txt + "\n", encoding="utf-8")
    print(txt)
    return 0


if __name__ == "__main__":
    sys.exit(main())
