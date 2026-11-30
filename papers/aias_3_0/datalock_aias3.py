#!/usr/bin/env python3
"""
datalock_aias3.py -- the AIAS 3.0 release data lock (pre-registration sections 6.2 and 11.4): read G3 from the AIAS 6.0
Preview's results, recompute the class mechanically from G2 and G3, and write the values file the final builds read.

  Real day (after the Preview's results file is committed on its scoring branch; nothing typed):
    python3 papers/aias_3_0/datalock_aias3.py --preview-ref <REF>              # -> osf/aias_3_0/outputs/aias_3_0_values.json
  Rehearsal (synthetic Preview file in the Preview's results schema; output outside the repository, marked synthetic):
    python3 papers/aias_3_0/datalock_aias3.py --preview-file F --synthetic --out DIR/aias_3_0_values_SYNTHETIC.json
  Second pass, after the final builds (build facts: page counts, report code and file, cover, abstract as built):
    python3 papers/aias_3_0/datalock_aias3.py --facts FACTS.json [--synthetic --out ...] --update VALUES.json

What it does, in order (nothing else is redone, section 11.4):
  1. values_aias3.build(): every value read from the release outputs at 776099b / 779da4c (G3 "not issued").
  2. The Preview's Coverage rows, read by the release scorer's own read_preview() (section 5.4) from REF (git show) or,
     in a rehearsal, from a file; G2 = H3_Cov_Joint as run at 776099b.
  3. The class by the release scorer's own wording_class() (section 6.2; score_aias_3_0.py, blob checked against
     776099b); the HEADLINE and REPORT_HEADLINE rows of that class from the locked pre-registration; class C stops
     here (drafting pauses: the values file is written with the class and no headline, and the builds refuse it).
  4. The G3-dependent sentences: DIS_PREVIEW_SENTENCE (paper), REPORT_PREVIEW_SENTENCE (report, managerial),
     CLASS_G3, CLASS_PROVISO, REPORT_PROVISO, CLASS_STATUS_INTRO, CLASS_STATUS_45, CLASS_LIMIT, DATA_LOCK_TAG.
  5. Both classes stay on record ("class_record": the class at the release runs and the class at the data lock).
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "osf" / "aias_3_0" / "scripts"))
import values_aias3 as VA  # noqa: E402
import tokens_aias3 as T  # noqa: E402

DATA_LOCK_TAG = "aias-3-0-data-locked"
SCORER = "osf/aias_3_0/scripts/score_aias_3_0.py"
OUT_REAL = ROOT / "osf" / "aias_3_0" / "outputs" / "aias_3_0_values.json"
PAIR_WORDS = {"PxCov": "Presence", "CxCov": "Consistency", "RxCov": "Ranking", "SxCov": "Sentiment",
              "CovxG": "Grounding"}
PAIR_ORDER = ["PxCov", "CxCov", "RxCov", "SxCov", "CovxG"]


def git(*a):
    r = subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else None


def load_scorer():
    """The release scorer as run at 776099b (its blob must be the same), for read_preview and wording_class."""
    at_run = git("rev-parse", f"{VA.REF['runs']}:{SCORER}")
    here = git("hash-object", str(ROOT / SCORER))
    if not at_run or at_run != here:
        raise SystemExit(f"REFUSED: {SCORER} differs from the file that ran at {VA.REF['runs'][:7]} ({here} vs {at_run})")
    import score_aias_3_0 as S3
    return S3


class FileReader:
    """Rehearsal only: stands in for the scorer's git Reader on a local synthetic file."""
    def __init__(self, path):
        self.path = Path(path)

    def exists(self, ref, path):
        return self.path.is_file()

    def json(self, ref, path):
        return json.loads(self.path.read_text(encoding="utf-8"))

    def commit(self, ref):
        return "SYNTHETIC-FILE"


def r3(x):
    return VA.r3(x)


def preview_sentences(pv, g2, cls_doc):
    """Paper (academic) and report (managerial) sentences for the Preview's Coverage rows, read as issued."""
    if pv.get("status") != "issued":
        return ("The AIAS 6.0 Preview's Coverage tests were not issued at the release's data lock; they are added by "
                "the dated addendum of the pre-registration's section 11.4, before the paper lock.",
                "The AIAS 6.0 Preview's own checks on Coverage were not available when this release was locked.")
    s = pv.get("S_tests") or {}
    rows = [k for k in PAIR_ORDER if k in s] + sorted(k for k in s if k not in PAIR_ORDER)
    parts = [f"with {PAIR_WORDS.get(k, k)} $\\rho_w$ = {r3(s[k]['rho'])} ({s[k]['verdict']}, n = {s[k]['n']})"
             for k in rows]
    it = pv.get("I_test_Cov") or {}
    itxt = (f"its I-test on the earlier members of the included set ({', '.join(it.get('predecessors', []))}), "
            f"$R_{{adj}}$ = {r3(it['R_adj'])} (one-sided permutation p = {r3(it['p_perm'])}, n = {it['n']}), "
            f"{it['verdict']}") if it.get("verdict") else "its I-test not computed"
    paper = (f"Read as issued (primary coding; results file at {str(pv.get('commit'))[:10]}), the Preview's S-tests of "
             f"Coverage are: {'; '.join(parts)}; {itxt}; H_PC_N3 is {pv.get('H_PC_N3')}; and Coverage's component "
             f"status, G3, is {pv.get('G3')}. These are the Preview's verdicts, not the release's; with G2 "
             f"{g2} they give wording class {cls_doc['class']} (Section 3.5).")
    if cls_doc.get("both_stated"):
        paper += (f" G2 and G3 differ, so both are stated: the release's own test (G2, {g2}) asks whether Coverage "
                  "adds to Presence and Consistency taken together on U3, while the Preview's I-test asks it against "
                  "every included part before Coverage, on its own complete-profile set.")
    st = pv.get("G3")
    word = {"DISTINCT": "agreed: Coverage stood apart from every earlier part it was tested against",
            "PARTLY DISTINCT": "found Coverage only partly separate from the earlier parts",
            "NOT DISTINCT": "found Coverage overlapping an earlier part"}.get(st, "could not settle the question")
    report = f"The AIAS 6.0 Preview's own checks on the same week {word}."
    return paper, report


def class_texts(cls, g3_issued, g3):
    """The paper's class-status sentences (tokens CLASS_STATUS_INTRO, CLASS_STATUS_45, CLASS_LIMIT)."""
    if not g3_issued:
        return VA.class_text_prelock(cls, g3)
    return {"CLASS_STATUS_INTRO": f"computed mechanically at the data lock with G3 {g3}.",
            "CLASS_STATUS_45": f"at the data lock; the class is {cls}.",
            "CLASS_LIMIT": (f"7. **Class at the data lock.** The class was first computed at the release runs, before "
                            f"the AIAS 6.0 Preview's Coverage tests existed (G3 not issued); it was recomputed by the "
                            f"same rule at the data lock ({DATA_LOCK_TAG}) with G3 {g3}, giving class {cls}. Both "
                            f"are on record in the values file; nothing else was redone.")}


def headline_row(cls, values):
    row = VA.one("lock", VA.PRE, r"\n\| \*\*" + re.escape(cls) + r"\*\* \| [^|]+\| \"([^\"]+)\" \| \"([^\"]+)\" \|")
    h, rh = row
    if "…" in h or "…" in rh:                       # class B: the locked headline names R_adj = …
        h = h.replace("R_adj = …", f"$R_{{adj}}$ = {values['DIS_JOINT']}")
    if "[cause]" in h:
        raise SystemExit("REFUSED: class U needs its [cause] from the run record; not mechanical here")
    return h, rh


def lock(preview_ref=None, preview_file=None, synthetic=False):
    S3 = load_scorer()
    d = VA.build()
    v = d["values"]
    g2 = VA.get("runs", VA.DIS, ["CLASS", "G2"])
    before = VA.get("runs", VA.DIS, ["CLASS"])
    if preview_file:
        if not synthetic:
            raise SystemExit("REFUSED: --preview-file is for a synthetic rehearsal only; the real lock reads a git ref")
        pv = S3.read_preview(FileReader(preview_file), "SYNTHETIC")
        if not json.loads(Path(preview_file).read_text()).get("SYNTHETIC"):
            raise SystemExit("REFUSED: the rehearsal Preview file is not marked SYNTHETIC")
    else:
        pv = S3.read_preview(S3.Reader(ROOT), preview_ref)
        if preview_ref and pv["status"] != "issued":
            raise SystemExit(f"REFUSED: {preview_ref} holds no {S3.PINS['preview']['results']}")
        doc = S3.Reader(ROOT).json(preview_ref, S3.PINS["preview"]["results"]) if preview_ref else {}
        if doc.get("SYNTHETIC") or (doc.get("structure") or {}).get("DRY_RUN"):
            raise SystemExit("REFUSED: the Preview results at that ref are synthetic or a dry run")
    cd = S3.wording_class(g2, pv.get("G3"))
    cls, g3 = cd["class"], cd["G3"]
    issued = pv.get("status") == "issued" and cd["G3_read_as"] != "not issued"
    put = lambda k, x, src: (v.__setitem__(k, x), d["provenance"].__setitem__(k, src))  # noqa: E731
    src_pv = {"preview": preview_ref or str(preview_file), "commit": pv.get("commit"), "rule": "section 5.4 / 6.2"}
    put("CLASS", cls, {"rule": "section 6.2, wording_class(G2, G3) of score_aias_3_0.py", "G2": g2, "G3": g3})
    put("CLASS_G3", g3, src_pv)
    put("DATA_LOCK_TAG", DATA_LOCK_TAG, {"rule": "section 11.4"})
    put("PAPER_STATUS_LEAD", f"Built after the release's data lock ({DATA_LOCK_TAG}).", {"rule": "build stage"})
    d["class_record"] = {"at_release_runs": before, "at_data_lock": cd, "preview": pv}
    d["pending"].pop("DATA_LOCK_TAG", None)
    if cls == "C":
        for k in ("HEADLINE", "REPORT_HEADLINE"):
            v.pop(k, None)
        d["drafting_pauses"] = "class C (section 6.2): no headline; options memo to Pablo; builds refuse"
    else:
        h, rh = headline_row(cls, v)
        put("HEADLINE", h, {"commit": VA.REF["lock"], "path": VA.PRE, "where": f"section 6.2, class {cls} row"})
        put("REPORT_HEADLINE", rh, {"commit": VA.REF["lock"], "path": VA.PRE, "where": f"section 6.2, class {cls}"})
    paper, report = preview_sentences(pv, g2, cd)
    put("DIS_PREVIEW_SENTENCE", paper, src_pv)
    put("DIS_PREVIEW_POINTER", "Its Coverage tests are read as issued in Section 4.5, beside the release's own."
        if issued else "They had not been issued at the release's data lock (Section 4.5).", src_pv)
    put("REPORT_PREVIEW_SENTENCE", report, src_pv)
    put("CLASS_PROVISO", f"(Wording class {cls}.)" if issued else v["CLASS_PROVISO"], src_pv)
    put("REPORT_PROVISO", "" if issued else v["REPORT_PROVISO"], src_pv)
    for k, x in class_texts(cls, issued, g3).items():
        put(k, x, src_pv)
    d["pending"] = {k: r for k, r in d["pending"].items() if not v.get(k)}
    d["pending"].pop("DIS_PREVIEW_SENTENCE", None)
    d["synthetic"] = bool(synthetic)
    d["status"] = ("SYNTHETIC REHEARSAL of the data lock: NOT RESULTS" if synthetic else
                   f"data lock ({DATA_LOCK_TAG}): release outputs at 776099b, S-Q at 779da4c, Preview at "
                   f"{str(pv.get('commit'))[:10]}")
    return d


FACT_KEYS = ("PAPER_PAGES", "REPORT_PAGES", "REPORT_CODE", "REPORT_FILE", "COVER_IMAGE", "ABSTRACT_VERBATIM",
             "PLAIN_FOUND", "PLAIN_SHORT", "MONTH", "DEPOSIT", "DEVIATIONS_COUNT")


def add_facts(d, facts):
    for k, x in facts.items():
        if k.startswith("_"):
            continue
        if k not in FACT_KEYS:
            raise SystemExit(f"REFUSED: {k} is not a build fact")
        d["values"][k] = x
        d["provenance"][k] = {"facts_file": facts.get("_source", "build facts"), "where": k}
        d["pending"].pop(k, None)
    return d


def main(argv=None):
    ap = argparse.ArgumentParser(description="AIAS 3.0 data lock: class with G3, values file for the final builds")
    ap.add_argument("--preview-ref")
    ap.add_argument("--preview-file", type=Path)
    ap.add_argument("--synthetic", action="store_true")
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--update", type=Path, help="add --facts to this values file instead of re-locking")
    ap.add_argument("--facts", type=Path)
    a = ap.parse_args(argv)
    out = a.out or OUT_REAL
    inside = str(out.resolve()).startswith(str(ROOT.resolve()))
    if a.synthetic and inside:
        raise SystemExit("REFUSED: a synthetic values file is written outside the repository")
    if not a.synthetic and out.resolve() != OUT_REAL.resolve():
        raise SystemExit(f"REFUSED: the real values file is {OUT_REAL}")
    if a.update:
        d = json.loads(a.update.read_text(encoding="utf-8"))
        if bool(d.get("synthetic")) != a.synthetic:
            raise SystemExit("REFUSED: --synthetic must match the values file")
        d = add_facts(d, json.loads(a.facts.read_text(encoding="utf-8")))
    else:
        if not (a.preview_ref or a.preview_file):
            print("WARNING: no Preview results given: G3 'not issued' (section 11.4: addendum before the paper lock)")
        d = lock(a.preview_ref, a.preview_file, a.synthetic)
        if a.facts:
            d = add_facts(d, json.loads(a.facts.read_text(encoding="utf-8")))
    if not a.synthetic and not a.update and out.exists():
        raise SystemExit(f"REFUSED: {out} exists (the data lock is written once; facts are added with --update)")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    left = sorted(k for k in T.PENDING if not d["values"].get(k))
    print(f"wrote {out}: class {d['values'].get('CLASS')} (G2 {d['class_record']['at_data_lock']['G2']}, G3 "
          f"{d['values'].get('CLASS_G3')}); {'SYNTHETIC; ' if d['synthetic'] else ''}keys still empty: "
          f"{', '.join(left) or 'none'}")
    return 3 if d.get("drafting_pauses") else 0


if __name__ == "__main__":
    sys.exit(main())
