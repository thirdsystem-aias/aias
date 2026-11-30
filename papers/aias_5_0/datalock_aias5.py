#!/usr/bin/env python3
"""
datalock_aias5.py -- the AIAS 5.0 data lock: release outputs + build facts -> the values file every 5.0 builder reads
(paper, report, charts, site), so all of them print one outcome in the same words.

DRAFT, written Mon 2026-11-30 in the AIAS 5.0 ship-chain rehearsal (branch rehearsal-aias-5.0). There is no 5.0
release pre-registration yet, so:
  - the input schema is the rehearsal scorer's (rehearsal/scripts/rehearse_scorer_aias5.py), not a locked one;
  - the class rule and every sentence in WORDING are STAND-INS, written so the chain can run. The pre-registration
    fixes the class rule and the outcome-contingent wording (as AIAS 3.0 and 4.0 did); copy them here then.
  - a run without --synthetic is refused until PREREG_LOCKED names the lock commit.

Exit codes: 0 written; 3 class C (no headline; drafting pauses, as 4.0); 4 the branch has no wording (e.g. no AIAS
4.0 at all, case N3; STILL_NEEDS D1).

  python3 papers/aias_5_0/datalock_aias5.py --outputs DIR --facts FACTS.json --out VALUES.json [--fig-dir D] --synthetic
  python3 papers/aias_5_0/datalock_aias5.py --facts FACTS2.json --update VALUES.json     # pages, abstract, plain lines
"""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import tokens_aias5 as T  # noqa: E402

PREREG_LOCKED = None          # set to the 5.0 lock commit when the pre-registration is locked
NUM = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five"}
FACT_KEYS = ("PREREG_ID", "PREREG_TAG", "PREREG_DATE", "DATA_LOCK_TAG", "DEVIATIONS_COUNT", "T6_PREREG_ID",
             "T6_PANEL_SENTENCE", "MONTH", "REPORT_CODE", "COVER_IMAGE", "DEPOSIT", "PRED_SNAP_SENTENCE",
             "KEEPA_SENTENCE", "DISC_SENTENCE", "LABELS_SENTENCE")
FACT_FLAGS = ("KEEPA_RUN", "SNAP_RUN", "DISC_RUN")
UPDATE_KEYS = ("PAPER_PAGES", "REPORT_PAGES", "REPORT_FILE", "ABSTRACT_VERBATIM", "PLAIN_FOUND", "PLAIN_SHORT")


def r3(x):
    s = f"{float(x):.3f}"
    return "0.000" if s == "-0.000" else s


def count_values(k):
    """The score count in words (STILL_NEEDS D1), from the number of scored parts: titles, headings and copy read
    these tokens, so a four-score release prints "Four" where a five-score one prints "Five"."""
    if k not in (4, 5):
        raise SystemExit(f"REFUSED: {k} scored parts; 5.0 has four or five")
    later = k - 3
    return {"N_SCORES": NUM[k], "N_SCORES_CAP": NUM[k].capitalize(), "N_OTHERS": NUM[k - 1],
            "N_LATER_PARTS": ("one more part" if later == 1 else f"{NUM[later]} more parts")}


def own_instruments_sentence(part4, part5):
    """Section 3.2's sentence on the parts scored by their own locked instruments: it names only the parts scored,
    so a four-score release (no third part passed) reads "Grounding is scored by its own locked instrument." """
    if part5:
        return f"{part4} and {part5} are scored by their own locked instruments."
    return f"{part4} is scored by its own locked instrument."


def part5_lines(part4, part5, k):
    """The abstract's sentence and the site's short line on what 5.0 adds. With no third part they say so in plain
    words, instead of filling "adds no new part (No third part passed ...)" into wording that assumes one."""
    if part5:
        return {"PART5_ABSTRACT_SENTENCE": (f"This final validated release adds {part5}, the part that passed its own "
                                            "gate third, and tests the measurement as a whole."),
                "PART5_SITE_CLAUSE": (f"It adds {part5} to Presence, Consistency, Coverage and {part4}, and tests "
                                      f"the {NUM[k]} scores together")}
    return {"PART5_ABSTRACT_SENTENCE": ("No third part passed its gate before this final validated release, so it "
                                        f"adds no new score and tests the {NUM[k]} it has as one measurement."),
            "PART5_SITE_CLAUSE": (f"No third part passed its gate in time, so it tests the {NUM[k]} scores it "
                                  f"already has together (Presence, Consistency, Coverage and {part4})")}


def class_of(dis, stab):
    """STAND-IN class rule: A = the new part separate and Presence stable; C = the new part not separate; else B."""
    if dis["verdict"] == "FALSIFIED":
        return "C"
    if dis["verdict"] == "CONFIRMED" and stab["legs"]["P"]["verdict"] == "CONFIRMED":
        return "A"
    return "B"


def wording(meta, cal, dis, stab, pred, cls):
    """STAND-IN sentences (the 5.0 pre-registration fixes the real ones). Plain words, Pablo's voice rules."""
    names = meta["part_names"]
    k = len(names)
    listed = ", ".join(names[:-1]) + " and " + names[-1]
    new = names[-1]
    w = {}
    if meta["part5"]:
        w["PART5_SENTENCE"] = (f"{meta['part5']} passed its own gate third, so it's the part this release adds")
    else:
        w["PART5_SENTENCE"] = ("No third part passed its gate before the release, so it adds no new score and "
                               f"tests the {NUM[k]} it has")
    comp = cal.get("composite")
    if comp and comp["verdict"] == "ADOPTED":
        w["CAL_COMPOSITE_SENTENCE"] = (f"One combined score passed its tests on both the earlier waves and the third, "
                                       f"and it's reported beside the {NUM[k]} scores.")
    else:
        w["CAL_COMPOSITE_SENTENCE"] = (f"No combined score passed, so the {NUM[k]} scores are reported side by side, "
                                       "as in AIAS 2.0 and 3.0.")
    pr = {p["b"] if p["a"] == meta["parts"][-1] else p["a"]: p for p in dis["pairs"]
          if meta["parts"][-1] in (p["a"], p["b"])}
    hi = max(pr.values(), key=lambda p: abs(p["rho_w"]))
    other = dict(zip(meta["parts"], names))[hi["b"] if hi["a"] == meta["parts"][-1] else hi["a"]]
    if dis["verdict"] == "CONFIRMED":
        w["DIS_SENTENCE"] = (f"On the same {dis['n_joint']} brands, {new} kept its own brand order against each of "
                             f"the other scores; its closest pairing was with {other} (ρ = {r3(hi['rho_w'])}).")
    else:
        w["DIS_SENTENCE"] = (f"On the same {dis['n_joint']} brands, {new} came closer to {other} than the pre-set "
                             f"band allows (ρ = {r3(hi['rho_w'])}), so the {NUM[k]} scores are separate only in part.")
    legs = stab["legs"]
    rest = [f"{dict(zip(meta['parts'], names))[p]} {r3(v['rho_t4_t6'])}" for p, v in legs.items() if p not in ("P", "C")]
    w["T6_PARTS_SENTENCE"] = ("Over the same three months the other scores kept their brand order at "
                              + ", ".join(rest) + ".")
    pv = pred["presence"]
    w["PRED_S2_SENTENCE"] = ("Brands with higher November Presence gained more search interest by early March"
                             if pv["verdict"] == "CONFIRMED" else
                             "November Presence didn't point to the later change in search interest") + \
                            f" (ρ = {r3(pv['rho_w'])}, n = {pv['n']})."
    if cls == "A":
        w["HEADLINE"] = (f"AI Availability is measured on {NUM[k]} separate scores, {listed}, and they held their "
                         "brand order over three months on the same models.")
    else:
        w["HEADLINE"] = (f"AI Availability is measured on {NUM[k]} scores, {listed}; some of them overlap or moved "
                         "over three months, and the paper says where.")
    w["REPORT_HEADLINE"] = w["HEADLINE"]
    return w


T6_FROM_V45 = {"T6_PRES_RHO": ("H_Stab_Presence", "rho"), "T6_PRES_N": ("H_Stab_Presence", "n"),
               "T6_PRES_V": ("H_Stab_Presence", "verdict"), "T6_CONS_RHO": ("H_Stab_Consistency", "rho"),
               "T6_CONS_V": ("H_Stab_Consistency", "verdict"), "T6_DRIFT_V": ("H_Stab_Drift", "verdict")}


def t6_values(path):
    """The t6 wave's verdicts in v0.45's schema (v45_verdicts.json written by score_v0_45.py run on a t4 -> t6 pair;
    the t6 pre-registration DRAFT r0 reuses v0.45's tests). Until a t6 scorer exists, its names are v0.45's."""
    v = json.loads(Path(path).read_text())["verdicts"]
    out = {}
    for k, (h, f) in T6_FROM_V45.items():
        x = v[h][f]
        out[k] = r3(x) if f == "rho" else str(x)
    return out


def lock(outputs, facts, fig_dir, synthetic, t6=None):
    rd = lambda n: json.loads((outputs / n).read_text())  # noqa: E731
    meta, cal, dis = rd("aias_5_0_meta.json"), rd("aias_5_0_calibration.json"), rd("aias_5_0_dissociation.json")
    stab, pred = rd("t6_stability_SYNTHETIC.json"), rd("v43_stage2_SYNTHETIC.json")
    if bool(meta.get("SYNTHETIC")) != synthetic:
        raise SystemExit("REFUSED: --synthetic must match the outputs' SYNTHETIC mark")
    if not synthetic and PREREG_LOCKED is None:
        raise SystemExit("REFUSED: no 5.0 pre-registration is locked; only a --synthetic rehearsal runs")
    if meta["aias4_part"] is None:
        print("EXIT 4: no AIAS 4.0 part (case N3). The paper's abstract and Section 3.2 presume one; the wording "
              "for this branch is Pablo's call (STILL_NEEDS D1). No values file written.")
        return None, 4
    cls = class_of(dis, stab)
    vals = {k: facts["values"][k] for k in FACT_KEYS}
    vals["PAPER_STATUS_LEAD"] = f"Built after the release's data lock ({vals['DATA_LOCK_TAG']})."
    vals.update(CLASS=cls, PART4_NAME=meta["aias4_part"], PART5_NAME=meta["part5"] or "no new part")
    vals["OWN_INSTRUMENTS_SENTENCE"] = own_instruments_sentence(meta["aias4_part"], meta["part5"])
    names = dict(zip(meta["parts"], meta["part_names"]))
    vals.update(count_values(len(names)))
    vals.update(part5_lines(meta["aias4_part"], meta["part5"], len(names)))
    P, C = stab["legs"]["P"], stab["legs"]["C"]
    vals.update(T6_PRES_RHO=r3(P["rho_t4_t6"]), T6_PRES_N=str(P["n"]), T6_PRES_V=P["verdict"],
                T6_CONS_RHO=r3(C["rho_t4_t6"]), T6_CONS_V=C["verdict"], T6_DRIFT_V=stab["drift"],
                DIS_VERDICT=dis["verdict"], DIS_N=str(dis["n_joint"]), PRED_S2_PRESENCE_V=pred["presence"]["verdict"])
    if t6:
        vals.update(t6_values(t6))
    if cal.get("composite"):
        vals.update(CAL_RHO_AP=r3(cal["composite"]["rho_A_P"]), CAL_N_CANDIDATES=str(len(cal["candidates"])))
    fd = Path(fig_dir)
    vals.update(
        FIG_CALIBRATION=f"![Rank correlation with Presence of each candidate combined score, discovery (t4) and "
                        f"confirmation (t6), against the AIAS 2.0 line.]({fd / 'fig_01_calibration.pdf'}){{width=100%}}",
        FIG_DISSOCIATION=f"![Within-category rank correlation of every pair of the {NUM[len(names)]} scores on the "
                         f"brands rated on all of them.]({fd / 'fig_02_dissociation.pdf'}){{width=100%}}",
        FIG_STABILITY=f"![Within-category rank correlation of each score from t4 to t5 and from t4 to t6, with the "
                      f"stability bars.]({fd / 'fig_03_stability.pdf'}){{width=100%}}")
    if cls == "C":
        print("EXIT 3: class C. No headline is written; drafting pauses (stand-in for the pre-registration's rule).")
        return None, 3
    vals.update(wording(meta, cal, dis, stab, pred, cls))
    flags = {f: bool(facts["flags"].get(f, False)) for f in FACT_FLAGS}
    flags.update(COMPOSITE_ADOPTED=bool(cal.get("composite") and cal["composite"]["verdict"] == "ADOPTED"),
                 PART5_PRESENT=bool(meta["part5"]), SENTIMENT_IN="Sentiment" in meta["part_names"])
    return {"synthetic": synthetic, "status": ("SYNTHETIC rehearsal values (AIAS 5.0 lane, Mon 2026-11-30); NOT "
                                               "results; STAND-IN rules and wording" if synthetic else "data lock"),
            "case": meta["case"], "parts": meta["part_names"], "values": vals, "flags": flags}, 0


def main(argv=None):
    ap = argparse.ArgumentParser(description="AIAS 5.0 data lock (DRAFT)")
    ap.add_argument("--outputs", type=Path)
    ap.add_argument("--facts", type=Path, required=True)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--update", type=Path)
    ap.add_argument("--fig-dir", type=Path, default=HERE.parents[1] / "reports/figs/aias5")
    ap.add_argument("--synthetic", action="store_true")
    ap.add_argument("--t6", type=Path, default=None, help="t6 verdicts in v0.45's schema (v45_verdicts.json)")
    a = ap.parse_args(argv)
    facts = json.loads(a.facts.read_text())
    if a.update:
        d = json.loads(a.update.read_text())
        d["values"].update({k: facts["values"][k] for k in UPDATE_KEYS if k in facts["values"]})
        a.update.write_text(json.dumps(d, indent=1, ensure_ascii=False))
        print("updated", a.update, sorted(k for k in UPDATE_KEYS if k in facts["values"]))
        return 0
    doc, rc = lock(a.outputs, facts, a.fig_dir, a.synthetic, a.t6)
    if doc is None:
        return rc
    missing = sorted(k for k in T.PENDING if k not in doc["values"] and k not in UPDATE_KEYS)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(doc, indent=1, ensure_ascii=False))
    print(f"wrote {a.out}: class {doc['values']['CLASS']}, {len(doc['values'])} values; still to fill after the "
          f"builds: {sorted(UPDATE_KEYS)}; missing: {missing or 'none'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
