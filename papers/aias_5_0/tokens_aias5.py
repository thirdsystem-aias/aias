#!/usr/bin/env python3
"""
tokens_aias5.py -- the token map for the AIAS 5.0 drafts (the final validated release): paper template, Third
System report content and website study page. DRAFT, pre-data (branch aias-5.0-draft, Thu Nov 26, 2026). Nothing
public. Same two kinds of token and the same rules as AIAS 3.0 (papers/aias_3_0/tokens_aias3.py @ 6f27101):

  {{L:KEY}}  a value that exists today in a locked or published record, resolved by sources_aias5.py from the cited
             file at the cited commit. Never typed by hand.
  {{P:KEY}}  a value that depends on an input that does not exist yet. Every KEY is in PENDING, which names the
             future input (INPUTS) that fills it, where in that input it is read, and what it prints. A final build
             reads the values file written at the 5.0 data lock and refuses any {{P:KEY}} it cannot fill and any
             token left in its output.

A content dict with "requires": [FLAG, ...] is kept only when every FLAG (or "!FLAG") holds in the values file's
"flags"; in a draft build every item is kept and marked.

  python3 papers/aias_5_0/tokens_aias5.py                 # table: token -> input -> source -> earliest date
  python3 papers/aias_5_0/tokens_aias5.py --inputs        # the future inputs and their dates
"""
import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import sources_aias5 as S  # noqa: E402

TOKEN = re.compile(r"\{\{([LP]):([A-Za-z0-9_.]+)\}\}")
ANY_TEMPLATE = re.compile(r"\{\{|\{%")
VALUES_DEFAULT = ROOT / "osf" / "aias_5_0" / "outputs" / "aias_5_0_values.json"   # written at the 5.0 data lock

# ---------------------------------------------------------------------------------------------------------------
# The future inputs. Dates come from locked or dated records (cited) or are derived and marked "proposed"; a date
# that depends on a decision not yet taken says so. Unknowns are [OPEN].
INPUTS = {
    "I0_release_prereg": {
        "what": "AIAS 5.0 release pre-registration: five-score calibration and dissociation (discovery on the archived "
                "t4 and t5 waves, confirmation on t6), the discriminant-validity test, the predictive-validity "
                "reading, outcome-contingent headline wording in the AIAS 2.0 / 3.0 form",
        "file": "osf/aias_5_0/prereg/PRE_REGISTRATION_aias_5_0.md; tag aias-5-0-prereg-r1; OSF Registries entry",
        "step": "draft -> Pablo -> lock 24 h after he receives it -> OSF Registries (deposit convention from January "
                "2027, CLAUDE.md); data and code to Zenodo",
        "prereg": "NOT DRAFTED",
        "pablo": "new pre-registration; which part is 5.0's (the third to pass); Keepa in or out",
        "earliest": "proposed: draft ~Mon 2026-12-21, lock ~Tue 2027-01-05 (after 4.0's score set exists: ~Wed 12/30 "
                    "if Grounding passes, else [OPEN]); must lock before t5/t6 component values are read for it",
    },
    "I1_t6_prereg": {
        "what": "t6 wave pre-registration (osf/t6/prereg/PRE_REGISTRATION_t6_DRAFT_r0.md on this branch): t4's design "
                "repeated on the same three model IDs, three-month stability tests",
        "file": "osf/<vNN>/prereg/PRE_REGISTRATION_<vNN>.md at lock ([OPEN] phase number); OSF Registries entry",
        "step": "r0 draft (Nov 26) -> re-estimate from t5's recorded usage -> vendor re-check -> Pablo -> 24 h -> lock "
                "-> OSF Registries",
        "prereg": "DRAFT r0 (this branch)",
        "pablo": "new collection (spend under the $100 cap); the extra-arm question",
        "earliest": "lock in January 2027 (Pablo's Nov 25 plan); proposed ~Tue 2027-01-19, at the latest Wed "
                    "2027-02-10 so the 24 h and the deposit land before the window",
    },
    "I2_t6_scored": {
        "what": "t6 collected, coded (J1 winner as v0.23 judge) and scored once: t4 -> t6 and t5 -> t6 stability",
        "file": "osf/<vNN>/ outputs of the t6 scorer",
        "step": "collection (window from Fri 2027-02-12), acquisition lock, coding, scoring once",
        "prereg": "DRAFT (I1)",
        "pablo": "only at the $80 pause or the projection pause",
        "earliest": "collection Fri 2027-02-12 to Sun 2027-02-14 (proposed window); scored ~Tue 2027-02-16 to Fri "
                    "2027-02-19 (derived from t5's plan: collection 12/3, paper ~12/10)",
    },
    "I3_part_third": {
        "what": "The part that passes its gate third and joins AIAS 5.0 (Grounding via v1.22, or Sentiment via v1.21, "
                "whichever is not AIAS 4.0's), with its Paper B or redesign verdict",
        "file": "v1.21 outputs (osf/methodology/v1_21/) or v1.22 outputs (osf/methodology/v1_22/)",
        "step": "t5 collection (12/3-12/6) -> judge or source coding -> gate rule, once",
        "prereg": "LOCKED (v1.21-prereg-r1, Nov 24); v1.22 DRAFT r2 (lock planned Thu 11/26)",
        "pablo": "no (gate rules are locked); yes if neither passes (5.0 then has no third part: [OPEN] wording)",
        "earliest": "Sentiment about Dec 6 (Pablo, Nov 26); Grounding about Dec 6 if the C11 re-audit moves, else "
                    "about Dec 18 (control panel, Nov 26)",
    },
    "I4_aias4": {
        "what": "AIAS 4.0's released score set (four scores) and its calibration outputs",
        "file": "osf/aias_4_0/outputs/ (branch aias-4.0-draft, not yet built)",
        "step": "AIAS 4.0 release",
        "prereg": "NOT DRAFTED (4.0 pre-build is a separate lane)",
        "pablo": "inside 4.0",
        "earliest": "about Wed 2026-12-30 if Grounding passes; otherwise the Fri 2027-02-19 slot (control panel, "
                    "Nov 26)",
    },
    "I5_calibration": {
        "what": "Four -> five-score calibration (Full study list #37 / #49): scale and rating rule of the new part, "
                "candidate combined scores against the no-composite rules, share of brands rated",
        "file": "osf/aias_5_0/outputs/aias_5_0_calibration.json",
        "step": "discovery on archived t4 + t5 after I0's lock; confirmation on t6 after I2",
        "prereg": "NOT PRE-REGISTERED (in I0)",
        "pablo": "inside I0",
        "earliest": "discovery ~Wed 2027-01-06 (proposed); confirmation after I2 (~2/19)",
    },
    "I6_dissociation": {
        "what": "Five-score dissociation (#38 / #50): every pair and each score against the other four, same brands "
                "and week",
        "file": "osf/aias_5_0/outputs/aias_5_0_dissociation.json",
        "step": "as I5",
        "prereg": "NOT PRE-REGISTERED (in I0)",
        "pablo": "inside I0",
        "earliest": "t4 + t5 ~Wed 2027-01-06 (proposed); t6 after I2",
    },
    "I7_pred_stage2": {
        "what": "v0.43 Stage 2: Presence (primary) and each component added by dated amendment (Coverage drafted as "
                "AIAS 3.0 Appendix A; Grounding and Sentiment only by their own amendments)",
        "file": "osf/v43/ Stage 2 verdicts",
        "step": "three outcome pulls at least 24 h apart from Wed 2027-03-10; Stage 2 scoring once",
        "prereg": "LOCKED (v0.43-prereg-r1, 8c96d9c); component amendments: Coverage drafted (1072cdc), others "
                  "NOT DRAFTED",
        "pablo": "each amendment is a new registration",
        "earliest": "result not before Fri 2027-03-12",
    },
    "I8_snapshots": {
        "what": "Predictive validity on the monthly snapshots (#62): v0.43's monthly pulls, stored and not analysed "
                "for Stage 2 (v0.43 §4.5)",
        "file": "osf/v43/data/ monthly snapshot pulls",
        "step": "own pre-registration before any snapshot is analysed; run after the Mar 1 pull",
        "prereg": "NOT PRE-REGISTERED",
        "pablo": "new pre-registration",
        "earliest": "pre-register in December (proposed ~Fri 2026-12-18); run ~Tue 2027-03-02",
    },
    "I9_keepa": {
        "what": "OPTIONAL: one licensed Keepa month of Amazon sales rank (v0.43 §4.6: added by dated amendment with "
                "its own hypotheses before its first snapshot)",
        "file": "osf/v43/ amendment + Keepa pulls",
        "step": "Pablo's go and account -> amendment -> pulls -> scoring",
        "prereg": "NOT PRE-REGISTERED",
        "pablo": "YES: spend and account, early March (Pablo, Nov 26)",
        "earliest": "[OPEN]: a month of sales rank starting in early March ends in early April, after ~3/19",
    },
    "I10_discriminant": {
        "what": "Discriminant validity against Mental and Physical Availability (#63)",
        "file": "osf/aias_5_0/outputs/aias_5_0_discriminant.json",
        "step": "in I0 or its own pre-registration; inputs [OPEN]",
        "prereg": "NOT PRE-REGISTERED",
        "pablo": "YES: which outside measures stand for Mental and Physical Availability",
        "earliest": "[OPEN] (January if archived measures suffice)",
    },
    "I11_labels": {
        "what": "Human-label validation of Sentiment (Paper B), only if Sentiment's redesign passes",
        "file": "[OPEN]",
        "step": "on hold; nothing goes to students; Pablo chooses class (January) or paid raters",
        "prereg": "NOT PRE-REGISTERED",
        "pablo": "YES (control chat brings the choice about Dec 6-7)",
        "earliest": "[OPEN]; without it Sentiment stays provisional (v1.21 LABEL row)",
    },
    "I12_build": {
        "what": "Build facts: PDFs, page counts, report code, cover image, abstract as published, plain summary, "
                "deposit IDs, deviations count, Fable review",
        "file": "the built PDFs and the Zenodo / OSF Registries receipts",
        "step": "charts -> paper -> report -> page-by-page pre-flight -> Fable review -> deposit -> website",
        "prereg": "n/a",
        "pablo": "cover file ('Round atrium', photo library v2); report code; Zenodo token (December)",
        "earliest": "after the 5.0 data lock (~Sat 2027-03-13, proposed)",
    },
}

# ---------------------------------------------------------------------------------------------------------------
# PENDING tokens: KEY -> (input, where in it, what it prints)
PENDING = {
    "PREREG_ID": ("I0_release_prereg", "OSF Registries DOI of the release pre-registration", "registration"),
    "PREREG_TAG": ("I0_release_prereg", "tag name", "git tag"),
    "PREREG_DATE": ("I0_release_prereg", "registration date (UTC)", "lock date"),
    "DATA_LOCK_TAG": ("I12_build", "tag aias-5-0-data-locked", "data-lock tag"),
    "PAPER_STATUS_LEAD": ("I12_build", "build stage, written by datalock_aias5.py", "paper status lead"),
    "DEVIATIONS_COUNT": ("I12_build", "dated entries in osf/aias_5_0/anchor/DEVIATIONS.md", "number"),
    "CLASS": ("I0_release_prereg", "values.class (I0 wording table applied to I5/I6/I2 verdicts)", "wording class"),
    "HEADLINE": ("I0_release_prereg", "values.headline (row for CLASS)", "headline sentence"),
    "REPORT_HEADLINE": ("I0_release_prereg", "values.report_headline (managerial form, fixed in I0)", "headline"),
    "PART4_NAME": ("I4_aias4", "the part AIAS 4.0 released", "part name"),
    "PART5_NAME": ("I3_part_third", "the part that passed third", "part name"),
    "PART5_SENTENCE": ("I3_part_third", "gate verdict -> I0 sentence", "how the third part passed"),
    "PART5_ABSTRACT_SENTENCE": ("I3_part_third", "the third part or none (datalock_aias5.py part5_lines)",
                                "abstract: what the release adds"),
    "PART5_SITE_CLAUSE": ("I3_part_third", "the third part or none (datalock_aias5.py part5_lines)",
                          "site short line: what the release adds"),
    "OWN_INSTRUMENTS_SENTENCE": ("I3_part_third", "the scored parts after Coverage (datalock_aias5.py)",
                                 "section 3.2: the parts scored by their own locked instruments"),
    # The score count (STILL_NEEDS D1): written by datalock_aias5.py from the number of scored parts, so a four-score
    # release (only one of Grounding and Sentiment passed) never prints "five".
    "N_SCORES": ("I3_part_third", "len(parts) as a word, lower case (datalock_aias5.py)", "'four' or 'five'"),
    "N_SCORES_CAP": ("I3_part_third", "len(parts) as a word, capitalised (datalock_aias5.py)", "'Four' or 'Five'"),
    "N_OTHERS": ("I3_part_third", "len(parts) - 1 as a word (datalock_aias5.py)", "'three' or 'four'"),
    "N_LATER_PARTS": ("I3_part_third", "parts after Coverage, len(parts) - 3 (datalock_aias5.py)",
                      "'one more part' or 'two more parts'"),
    "T6_PREREG_ID": ("I1_t6_prereg", "OSF Registries DOI of t6", "registration"),
    "T6_PRES_RHO": ("I2_t6_scored", "H_Stab3m_Presence.rho (3 decimals)", "t4 -> t6 Presence rho"),
    "T6_PRES_N": ("I2_t6_scored", "H_Stab3m_Presence.n", "brands"),
    "T6_PRES_V": ("I2_t6_scored", "H_Stab3m_Presence.verdict", "verdict word"),
    "T6_CONS_RHO": ("I2_t6_scored", "H_Stab3m_Consistency.rho (3 decimals)", "t4 -> t6 Consistency rho"),
    "T6_CONS_V": ("I2_t6_scored", "H_Stab3m_Consistency.verdict", "verdict word"),
    "T6_DRIFT_V": ("I2_t6_scored", "H_Stab3m_Drift.verdict", "verdict word"),
    "T6_PARTS_SENTENCE": ("I2_t6_scored", "component legs -> I0 sentence", "parts over three months"),
    "T6_PANEL_SENTENCE": ("I2_t6_scored", "MC_Served / replacement rule -> sentence", "panel as served"),
    "CAL_COMPOSITE_SENTENCE": ("I5_calibration", "composite.verdict -> I0 sentence", "combined score or not"),
    "CAL_RHO_AP": ("I5_calibration", "composite.best.rho_A_P (3 decimals)", "best candidate vs Presence"),
    "CAL_N_CANDIDATES": ("I5_calibration", "candidates (count)", "number"),
    "FIG_CALIBRATION": ("I5_calibration", "figure from calibration.json", "figure"),
    "DIS_VERDICT": ("I6_dissociation", "verdicts (word)", "dissociation verdict"),
    "DIS_N": ("I6_dissociation", "joint.n", "brands rated on all five"),
    "DIS_SENTENCE": ("I6_dissociation", "pairs and joint tests -> I0 sentence", "what the five scores share"),
    "FIG_DISSOCIATION": ("I6_dissociation", "figure from dissociation.json", "figure"),
    "PRED_S2_PRESENCE_V": ("I7_pred_stage2", "H_Pred_Presence_Confirm.verdict", "verdict word"),
    "PRED_S2_SENTENCE": ("I7_pred_stage2", "Stage 2 verdicts incl. amendments -> I0 sentence", "predictive result"),
    "PRED_SNAP_SENTENCE": ("I8_snapshots", "verdict -> sentence, or 'not pre-registered'", "snapshots result"),
    "KEEPA_SENTENCE": ("I9_keepa", "status or verdict -> sentence", "sales-rank leg"),
    "DISC_SENTENCE": ("I10_discriminant", "verdict -> sentence", "discriminant validity"),
    "LABELS_SENTENCE": ("I11_labels", "status -> sentence", "Sentiment label validation"),
    "FIG_STABILITY": ("I2_t6_scored", "figure from t6 outputs", "figure"),
    "MONTH": ("I12_build", "release month", "date line"),
    "PAPER_PAGES": ("I12_build", "pdfinfo", "pages"),
    "REPORT_PAGES": ("I12_build", "pdfinfo", "pages"),
    "REPORT_CODE": ("I12_build", "report catalogue entry (Pablo's call)", "code"),
    "REPORT_FILE": ("I12_build", "report PDF file name", "file name"),
    "COVER_IMAGE": ("I12_build", "photo library: 'Round atrium' (full-size file from Pablo)", "cover id"),
    "DEPOSIT": ("I12_build", "Zenodo DOI (data, code, paper, report), linked from the registration", "record"),
    "ABSTRACT_VERBATIM": ("I12_build", "the paper's abstract as published", "abstract"),
    "PLAIN_FOUND": ("I12_build", "drawn only from the published abstract", "plain 'found' line"),
    "PLAIN_SHORT": ("I12_build", "drawn only from the published abstract", "plain 'short' paragraph"),
}

FLAGS = {
    "KEEPA_RUN": "the Keepa amendment was registered and its result is in",
    "SNAP_RUN": "the monthly-snapshot analysis (#62) was pre-registered and run",
    "DISC_RUN": "the discriminant-validity test (#63) was run",
    "COMPOSITE_ADOPTED": "I5 adopted a combined score (else five scores side by side)",
    "PART5_PRESENT": "a third part passed its gate (else 5.0 releases validation only: [OPEN] wording)",
    "SENTIMENT_IN": "Sentiment is one of the released parts (then LABELS_SENTENCE applies)",
}


class TokenError(KeyError):
    pass


def keys_in(obj):
    if isinstance(obj, str):
        return set(TOKEN.findall(obj))
    if isinstance(obj, dict):
        out = set()
        for k, v in obj.items():
            if k != "requires" and not str(k).startswith("_"):
                out |= keys_in(v)
        return out
    if isinstance(obj, (list, tuple)):
        out = set()
        for v in obj:
            out |= keys_in(v)
        return out
    return set()


def load_values(path):
    d = json.loads(Path(path).read_text(encoding="utf-8"))
    for k in ("synthetic", "values", "flags"):
        if k not in d:
            raise TokenError(f"values file {path} has no '{k}'")
    return d


def resolve(kind, key, mode, values=None):
    if kind == "L":
        return S.resolve(key)
    if key not in PENDING:
        raise TokenError(f"unmapped placeholder {{{{P:{key}}}}}")
    if mode == "draft":
        return f"[[P:{key}]]"
    v = (values or {}).get("values", {}).get(key)
    if v is None or v == "":
        raise TokenError(f"placeholder {{{{P:{key}}}}} has no value in the values file ({PENDING[key][0]})")
    return str(v)


def holds(req, values):
    neg = req.startswith("!")
    r = req[1:] if neg else req
    if r not in FLAGS:
        raise TokenError(f"unknown flag {r}")
    ok = bool((values or {}).get("flags", {}).get(r, False))
    return ok != neg


def fill_text(s, mode, values=None, used=None):
    def rep(m):
        if used is not None:
            used.add((m.group(1), m.group(2)))
        return resolve(m.group(1), m.group(2), mode, values)
    out = TOKEN.sub(rep, s)
    if mode == "final" and ANY_TEMPLATE.search(out):
        raise TokenError(f"template syntax left after fill: {out[:90]}")
    return out


def fill_content(obj, mode, values=None, used=None):
    if isinstance(obj, str):
        return fill_text(obj, mode, values, used)
    if isinstance(obj, dict):
        reqs = obj.get("requires", [])
        if mode == "final" and not all(holds(r, values) for r in reqs):
            return None
        out = {k: fill_content(v, mode, values, used) for k, v in obj.items()
               if k != "requires" and not str(k).startswith("_")}
        if mode == "draft" and reqs:
            out["_draft_requires"] = reqs
        return out
    if isinstance(obj, (list, tuple)):
        return [x for x in (fill_content(v, mode, values, used) for v in obj) if x is not None]
    return obj


def table():
    rows = []
    for k, (inp, where, what) in PENDING.items():
        i = INPUTS[inp]
        rows.append((k, inp, i["file"].split(";")[0], where, i["prereg"], i["earliest"]))
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description="AIAS 5.0 token map")
    ap.add_argument("--inputs", action="store_true")
    a = ap.parse_args(argv)
    if a.inputs:
        for k, i in INPUTS.items():
            print(f"{k}\n  file: {i['file']}\n  prereg: {i['prereg']}\n  Pablo: {i['pablo']}\n  earliest: {i['earliest']}")
        return 0
    for r in table():
        print("\t".join(r))
    print(f"\n{len(PENDING)} placeholder keys, {len(INPUTS)} future inputs, {len(S.LOCKED)} locked keys")
    return 0


if __name__ == "__main__":
    sys.exit(main())
