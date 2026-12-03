#!/usr/bin/env python3
"""
datalock_aias4.py -- the AIAS 4.0 release data lock (pre-registration sections 6 and 11.4): read the release scorer's
three outputs, v1.22's Stage 1 output, AIAS 3.0's values file and the lock record, and write the values file that the
final paper, report and site builds read (papers/aias_4_0/tokens_aias4.py: PENDING). No statistic is computed here:
every number is read from an output file and every sentence is a locked sentence of section 6 (W1, W4, W5, W6, W10,
W11 and the class rows of 6.2) with its slots filled from those files.

  Real day (after --calibration, --dissociation and --class ran once each and their outputs are committed):
    python3 papers/aias_4_0/datalock_aias4.py                  # -> osf/aias_4_0/outputs/aias_4_0_values.json
  Rehearsal (outputs of a scratch repository with SYNTHETIC inputs; values file outside the repository):
    python3 papers/aias_4_0/datalock_aias4.py --root SCRATCH --synthetic --out DIR/aias_4_0_values_SYNTHETIC.json
  Second pass, after the final builds (build facts):
    python3 papers/aias_4_0/datalock_aias4.py --facts FACTS.json [--synthetic --out F] --update F

Class C: the values file is written with CLASS = C and no headline; the builds refuse it (drafting pauses, 6.2);
exit code 3. Class U: the locked "[cause]" slot is filled from the scorer's class record (class.fill.cause).
Class B: the locked slot "[Coverage (rho = ...) / the three together (R_adj = ...)]" is filled from class.fill.overlap
(the scorer's headline_fill); which of the two the sentence names follows G2 / G3 mechanically.
"""
import argparse
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import tokens_aias4 as T  # noqa: E402

PART = "grounding"
DATA_LOCK_TAG = "aias-4-0-data-locked"
PREREG_TAG = "aias-4-0-prereg-r1"
OUT_REL = "osf/aias_4_0/outputs"
NAMES = {"calibration": "aias_4_0_calibration.json", "dissociation": "aias_4_0_dissociation.json",
         "class": "aias_4_0_class.json"}
V122 = {"ref": "v1.22-stage1-scored", "stage1": "osf/methodology/v1_22/outputs/stage1/v122_stage1.json"}
V30 = {"ref": "aias-3-0-data-locked", "values": "osf/aias_3_0/outputs/aias_3_0_values.json"}
AMENDMENT = "osf/aias_4_0/prereg/AMENDMENT_v0_43_grounding.md"
DEVIATIONS = "osf/aias_4_0/anchor/DEVIATIONS.md"
PRE = "osf/aias_4_0/prereg/PRE_REGISTRATION_aias_4_0.md"
OUT_REAL = ROOT / OUT_REL / "aias_4_0_values.json"
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December"]
PAIR_WORDS = {"P": "Presence", "C": "Consistency", "Cov": "Coverage", "R": "Ranking", "S": "Sentiment"}


def git(root, *a):
    r = subprocess.run(["git", "-C", str(root), *a], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else None


def show_json(root, ref, path):
    t = git(root, "show", f"{ref}:{path}")
    if t is None:
        raise SystemExit(f"REFUSED: {ref}:{path} does not exist in {root}")
    return json.loads(t)


def r3(x):
    if x is None:
        return None
    s = f"{float(x):.3f}"
    return "0.000" if s in ("-0.000",) else s.replace("-", "−")


def r2(x):
    return f"{float(x):.2f}".replace("-", "−")


def day(iso):
    d = datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(timezone.utc)
    return f"{d.day} {MONTHS[d.month - 1]} {d.year}"


def locked_row(cls):
    """HEADLINE and REPORT_HEADLINE of class `cls` from section 6.2 of the locked text (at the tag, in ROOT)."""
    text = git(ROOT, "show", f"{PREREG_TAG}:{PRE}")
    if text is None:
        raise SystemExit(f"REFUSED: {PREREG_TAG}:{PRE} not readable")
    m = re.search(r"\n\| \*\*" + re.escape(cls) + r"\*\* \| [^|]+\| \"([^\"]+)\" \| \"([^\"]+)\" \|", text)
    if not m:
        raise SystemExit(f"REFUSED: no class {cls} row with two quoted sentences in section 6.2")
    return m.group(1), m.group(2)


def locked_w(key):
    text = git(ROOT, "show", f"{PREREG_TAG}:{PRE}")
    m = re.search(r"- \*\*" + re.escape(key) + r"[^*]*\.\*\*(.*)", text)
    return m.group(1) if m else None


def fill_headline(cls, h, fill):
    if cls == "U":
        if "[cause]" not in h or not fill.get("cause"):
            raise SystemExit("REFUSED: class U without a [cause] slot or without class.fill.cause")
        return h.replace("[cause]", fill["cause"])
    if cls == "B":
        slot = "[Coverage (ρ = …) / the three together (R_adj = …)]"
        if slot not in h or not fill.get("overlap"):
            raise SystemExit("REFUSED: class B without its slot or without class.fill.overlap")
        return h.replace(slot, fill["overlap"])
    if "[" in h or "…" in h:
        raise SystemExit(f"REFUSED: class {cls} headline has an unfilled slot: {h}")
    return h


def preview_sentence(g4):
    if not g4.get("issued"):
        return ("The AIAS 6.0 Preview's rows for Grounding had not been issued at the release's data lock; they are "
                "added by dated addendum before the paper lock (pre-registration section 11.4).")
    rows = g4.get("rows") or []
    if g4.get("G_in_K"):
        st = g4.get("status_G")
        return (f"The AIAS 6.0 Preview's record put Grounding among its included parts; its component status for "
                f"Grounding is {st}, read as issued (section 5.4).")
    order = {"P": 0, "C": 1, "Cov": 2}
    parts = [f"{PAIR_WORDS.get(r['partner'], r['partner'])} ρ = {r3(r['rho'])} (n = {r['n']})"
             for r in sorted(rows, key=lambda r: order.get(r["partner"], 9))]
    return ("The AIAS 6.0 Preview prints Grounding's rows as descriptive, outside its verdicts: "
            + "; ".join(parts) + " (descriptive in the Preview).")


def lock(root, out_dir, synthetic, fig_dir=None):
    docs = {k: json.loads((out_dir / n).read_text(encoding="utf-8")) for k, n in NAMES.items()}
    cal, dis, cl = docs["calibration"], docs["dissociation"], docs["class"]
    for k, d in docs.items():
        if d.get("prereg_tag") != PREREG_TAG:
            raise SystemExit(f"REFUSED: {NAMES[k]} names prereg_tag {d.get('prereg_tag')!r}")
        if d.get("label"):
            print(f"NOTE: {NAMES[k]} carries the label {d['label']!r} (MQ_Blind / MQ_PreT5): it is printed as is")
    if cl["class"]["class"] != dis["class"]["class"]:
        raise SystemExit("REFUSED: the --class output and the --dissociation output give different classes")
    cls_doc = cl["class"]
    cls = cls_doc["class"]
    stage1 = show_json(root, V122["ref"], V122["stage1"])
    v30 = show_json(root, V30["ref"], V30["values"])
    lockc = cl["checks"]["MQ_Lock"]["commit"]
    tag_date = cl["checks"]["MQ_Blind"]["tag_date"]
    v, prov = {}, {}

    def put(k, x, src):
        v[k] = x
        prov[k] = src

    src = lambda mode, where: {"file": f"{OUT_REL}/{NAMES[mode]}", "where": where}  # noqa: E731
    put("PREREG_TAG", PREREG_TAG, {"rule": "section 0"})
    put("PREREG_COMMIT", lockc[:10], src("class", "checks.MQ_Lock.commit"))
    put("PREREG_DATE", day(tag_date), src("class", "checks.MQ_Blind.tag_date (UTC date)"))
    put("DATA_LOCK_TAG", DATA_LOCK_TAG, {"rule": "section 11.4"})
    put("PAPER_STATUS_LEAD", f"Built after the release's data lock ({DATA_LOCK_TAG}).", {"rule": "build stage"})
    dev = git(root, "show", f"HEAD:{DEVIATIONS}") or ""
    put("DEVIATIONS_COUNT", str(len(re.findall(r"(?m)^(?:## )?Entry \d+", dev))), {"file": DEVIATIONS, "at": "HEAD"})
    put("CLASS", cls, src("class", "class.class (section 6.2, computed by the scorer)"))
    gb = (stage1.get("verdicts") or {}).get("GB")
    if gb != "PASS":
        raise SystemExit(f"REFUSED: GB = {gb!r} in {V122['ref']}:{V122['stage1']}; AIAS 4.0 runs only on PASS")
    put("PART_GATE", f"{gb}, by Grounding Paper B's completion rule GB", {"file": V122["stage1"], "ref": V122["ref"]})
    st1 = dis["checks"]["MQ_PreT5"]["v1_22_stage1_commit_time"]
    put("PART_GATE_DATE", day(st1), src("dissociation", "checks.MQ_PreT5.v1_22_stage1_commit_time"))
    vv, res = stage1["verdicts"], stage1.get("results") or {}
    legs = {lg["condition"]: lg for lg in (res.get("HB1") or {}).get("legs", [])}
    legs4 = {lg["condition"]: lg for lg in (res.get("HB4") or {}).get("legs", [])}
    w10 = cl["W10_label"]
    put("PART_B_SENTENCE",
        (f"On the second wave its completion rule returned {gb}: Grounding against Presence was {vv.get('HB1')} "
         f"(ρ = {r3(legs.get('S1', {}).get('rho_w'))} and {r3(legs.get('S0', {}).get('rho_w'))} with search on and "
         f"off, n = {legs.get('S1', {}).get('n')}) and against Consistency {vv.get('HB4')} (ρ = "
         f"{r3(legs4.get('S1', {}).get('rho_w'))} and {r3(legs4.get('S0', {}).get('rho_w'))}). {w10}."),
        {"file": V122["stage1"], "ref": V122["ref"], "where": "verdicts, results.HB1/HB4 legs; W10"})
    w6 = dis["W6_part_retest"]
    put("PART_RETEST_SENTENCE",
        (f"Over the three weeks from the fourth to the fifth wave, Grounding kept its brand order: {w6['HB2']} "
         f"(ρ = {r3(w6['rho'])}, n = {w6['n']}), with run-to-run reliability {w6['HB3']}; stability over months "
         f"is tested when t6 exists (Paper B, Stage 2)."),
        src("dissociation", "W6_part_retest (section 6.3 W6)"))
    v3 = v30["values"]
    put("COV_CLASS_SENTENCE", f"AIAS 3.0 released Coverage in wording class {v3['CLASS']}: \"{v3['HEADLINE']}\"",
        {"file": V30["values"], "ref": V30["ref"], "rule": "section 6.3 W11"})
    sr = cal["selected_rule"]
    rule = sr["CAL_RULE"].replace(">=", "≥").replace("g_b", "$g_b$").replace("D_b", "$D_b$")
    put("CAL_RULE", (f"Under the release's rule G\\* keeps Paper A's definition, scale and floor ({rule}), "
                     f"rating {round(sr['share_rated_112'] * 112)} of the 112 brands."),
        src("calibration", "selected_rule"))
    put("CAL_SHARE_RATED", f"{sr['share_rated_112']:.3f}", src("calibration", "selected_rule.share_rated_112"))
    put("CAL_N_CANDIDATES", str(cal["n_candidates"]), src("calibration", "n_candidates"))
    w1 = cal["W1_composite_sentence"]
    if not w1:
        raise SystemExit("REFUSED: the calibration output has no W1 sentence (composite.selected is null); "
                         "section 4.5 open question Q3, Pablo's call")
    put("CAL_COMPOSITE_SENTENCE",
        f"{w1} AIAS 3.0's own calibration, beside it: \"{cal['W1_AIAS_3_0']['sentence']}\"",
        src("calibration", "W1_composite_sentence, W1_AIAS_3_0.sentence (section 6.3 W1)"))
    ap = cal["CAL_RHO_AP"]
    put("CAL_RHO_AP", f"{r3(ap['value'])} ({ap['candidate']}, {ap['basis']})", src("calibration", "CAL_RHO_AP"))
    put("CAL_RHO_AP_VALUE", r3(ap["value"]), src("calibration", "CAL_RHO_AP.value"))
    j, prs = dis["H4_G_Joint"], dis["pairs"]
    put("DIS_VERDICT", j["verdict"] + (f", {j['label']}" if j.get("label") else ""), src("dissociation", "H4_G_Joint"))
    put("DIS_JOINT", r3(j["R_adj"]), src("dissociation", "H4_G_Joint.R_adj"))
    put("DIS_N", str(j["n"]), src("dissociation", "H4_G_Joint.n"))
    put("DIS_RHO_P_X", r3(prs["H4_G_P_U4"]["rho_w"]), src("dissociation", "pairs.H4_G_P_U4.rho_w"))
    put("DIS_RHO_C_X", r3(prs["H4_G_C_U4"]["rho_w"]), src("dissociation", "pairs.H4_G_C_U4.rho_w"))
    cv = prs["H4_G_Cov_U4"]
    put("DIS_RHO_COV_X", (f"Against Coverage on the same brands, ρ = {r3(cv['rho_w'])} (n = {cv['n']}), "
                          f"{cv['verdict']}" + (f", {cv['label']}" if cv.get("label") else "") + "."),
        src("dissociation", "pairs.H4_G_Cov_U4"))
    put("DIS_PREVIEW_SENTENCE", preview_sentence(dis["G4_preview_rows"]), src("dissociation", "G4_preview_rows"))
    amend = git(ROOT, "show", f"{PREREG_TAG}:{AMENDMENT}")      # the locked file, at the tag (any branch)
    if amend is None:
        raise SystemExit(f"REFUSED: {PREREG_TAG}:{AMENDMENT} not readable")
    m = re.search(r"Deposited (\d{4}-\d{2}-\d{2})", amend)
    put("PRED_AMENDMENT_DATE", day(m.group(1) + "T12:00:00+00:00"), {"file": AMENDMENT, "at": PREREG_TAG, "where": "Deposited"})
    w4 = locked_w("W4 Predictive validity (PRED_SENTENCE)")
    w4s = re.search(r"\"([^\"]+)\"", w4).group(1).replace("[PRED_AMENDMENT_DATE]", v["PRED_AMENDMENT_DATE"])
    put("PRED_SENTENCE", w4s, {"file": PRE, "at": PREREG_TAG, "where": "section 6.3 W4"})
    sq = dis["S_Q"]
    if sq.get("status") == "computed":
        n_ans = sum(x.get("total", 0) for x in (sq.get("curly_only_S1_answers") or {}).values())
        if sq.get("coding_sensitive"):
            apos = ("Reading the typographic apostrophe in two brand names (a pre-specified sensitivity analysis) "
                    "changes these labels, which are therefore coding-sensitive: "
                    + "; ".join(f"{c['test']} {c['primary']} to {c['under_sensitivity']}" for c in sq["coding_sensitive"])
                    + f". {n_ans} search-on answers carry only the typographic form.")
        else:
            apos = ("Reading the typographic apostrophe in two brand names (a pre-specified sensitivity analysis) "
                    f"changes no Grounding verdict and no verdict of this release; {n_ans} search-on answers carry only "
                    f"the typographic form, and the brands rated on all four number {sq['U4_n_SQ']} under that reading.")
    else:
        apos = f"The apostrophe sensitivity was {sq.get('status')} ({sq.get('reason', '')})."
    put("APOS_SENTENCE", apos, src("dissociation", "S_Q (section 6.3 W5, 10.2)"))
    if cls == "C":
        drafting = "class C (section 6.2): no headline; options memo to Pablo; builds refuse"
    else:
        h, rh = locked_row(cls)
        if h != cls_doc["HEADLINE"] or rh != cls_doc["REPORT_HEADLINE"]:
            raise SystemExit("REFUSED: the scorer's class sentences differ from section 6.2 of the locked text")
        put("HEADLINE", fill_headline(cls, h, cls_doc.get("fill") or {}), {"file": PRE, "at": PREREG_TAG,
                                                                            "where": f"section 6.2 class {cls}"})
        put("REPORT_HEADLINE", rh, {"file": PRE, "at": PREREG_TAG, "where": f"section 6.2 class {cls}"})
        drafting = None
    put("FIG_CALIBRATION", ("![Rank correlation of each of the eight candidate combined scores with Presence over all "
                            "112 brands; vertical line: the K2 limit of 0.95; open marker: a candidate that fails a "
                            "constraint. Source: release calibration output.]"
                            "(../../reports/figs/aias4/fig_01_calibration.pdf){#fig:cal width=94%}"),
        {"rule": "chart built from aias_4_0_calibration.json by scripts/build_charts_aias4.py"})
    put("FIG_DISSOCIATION", ("![Rank correlations within category of Grounding with Presence, Consistency and "
                             "Coverage on the brands rated on all four, and the adjusted correlation with the three "
                             "together, against the pre-registered bands. Source: release dissociation output.]"
                             "(../../reports/figs/aias4/fig_02_dissociation.pdf){#fig:dis width=94%}"),
        {"rule": "chart built from aias_4_0_dissociation.json by scripts/build_charts_aias4.py"})
    if fig_dir:      # rehearsal: synthetic charts live outside the repository
        for k in ("FIG_CALIBRATION", "FIG_DISSOCIATION"):
            v[k] = v[k].replace("../../reports/figs/aias4/", str(Path(fig_dir).resolve()) + "/")
    flags = {"PRED_RESULT": False, "COMPOSITE_ADOPTED": bool(cal["composite"].get("adopted")),
             "PREVIEW_ROWS": bool(dis["G4_preview_rows"].get("issued"))}
    for k, x in v.items():          # markdown: a bare * (G*, Cov*) is escaped as the templates write it (G\*)
        if isinstance(x, str) and not k.startswith("FIG_"):
            v[k] = re.sub(r"(?<!\\)\*", r"\\*", x)
    d = {"synthetic": bool(synthetic), "part": PART, "values": v, "provenance": prov, "flags": flags,
         "class_record": cls_doc, "sources": {k: {"file": f"{OUT_REL}/{n}"} for k, n in NAMES.items()},
         "status": ("SYNTHETIC REHEARSAL of the data lock: NOT RESULTS" if synthetic else
                    f"data lock ({DATA_LOCK_TAG})"), "written_utc": datetime.now(timezone.utc).isoformat()}
    if drafting:
        d["drafting_pauses"] = drafting
    d["pending"] = sorted(k for k in T.PENDING if not v.get(k))
    return d


FACT_KEYS = ("PAPER_PAGES", "REPORT_PAGES", "REPORT_CODE", "REPORT_FILE", "COVER_IMAGE", "ABSTRACT_VERBATIM",
             "PLAIN_FOUND", "PLAIN_SHORT", "MONTH", "DEPOSIT", "PART_REFS")


def add_facts(d, facts):
    for k, x in facts.items():
        if k.startswith("_"):
            continue
        if k not in FACT_KEYS:
            raise SystemExit(f"REFUSED: {k} is not a build fact")
        d["values"][k] = x
        d["provenance"][k] = {"facts_file": facts.get("_source", "build facts"), "where": k}
    d["pending"] = sorted(k for k in T.PENDING if not d["values"].get(k))
    return d


def main(argv=None):
    ap = argparse.ArgumentParser(description="AIAS 4.0 data lock: values file for the final builds")
    ap.add_argument("--root", type=Path, default=ROOT, help="repository holding the outputs and refs (rehearsal: "
                                                            "the scratch repository)")
    ap.add_argument("--synthetic", action="store_true")
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--update", type=Path)
    ap.add_argument("--facts", type=Path)
    ap.add_argument("--fig-dir", type=Path, help="synthetic only: where the rehearsal charts are")
    a = ap.parse_args(argv)
    if a.fig_dir and not a.synthetic:
        raise SystemExit("REFUSED: --fig-dir is for a synthetic rehearsal only")
    out = (a.out or OUT_REAL).resolve()
    inside = str(out).startswith(str(ROOT.resolve()))
    if a.synthetic and inside:
        raise SystemExit("REFUSED: a synthetic values file is written outside the repository")
    if not a.synthetic and (out != OUT_REAL.resolve() or a.root.resolve() != ROOT.resolve()):
        raise SystemExit(f"REFUSED: the real values file is {OUT_REAL}, read from this repository's outputs")
    if a.update:
        d = json.loads(a.update.read_text(encoding="utf-8"))
        if bool(d.get("synthetic")) != a.synthetic:
            raise SystemExit("REFUSED: --synthetic must match the values file")
        d = add_facts(d, json.loads(a.facts.read_text(encoding="utf-8")))
    else:
        if not a.synthetic and out.exists():
            raise SystemExit(f"REFUSED: {out} exists (the data lock is written once; facts are added with --update)")
        d = lock(a.root.resolve(), a.root.resolve() / OUT_REL, a.synthetic, a.fig_dir)
        if a.facts:
            d = add_facts(d, json.loads(a.facts.read_text(encoding="utf-8")))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {out}: class {d['values'].get('CLASS')}; {'SYNTHETIC; ' if d['synthetic'] else ''}"
          f"keys still empty: {', '.join(d['pending']) or 'none'}")
    return 3 if d.get("drafting_pauses") else 0


if __name__ == "__main__":
    sys.exit(main())
