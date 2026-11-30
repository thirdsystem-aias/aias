#!/usr/bin/env python3
"""
tokens_aias4.py -- the token map for the AIAS 4.0 release drafts: paper template, Third System report content and
website study page. DRAFT, pre-data (branch aias-4.0-draft, Thu 2026-11-26). Nothing public.

Three kinds of token, one syntax for all three documents:

  {{L:KEY}}  a value that exists today in a locked or published record, resolved by sources_aias4.py from the cited
             file at the cited commit. Never typed by hand.
  {{P:KEY}}  a value that depends on an input that does not exist yet. Every KEY is in PENDING, which names the
             future input that fills it (INPUTS). A final build refuses any {{P:KEY}} it cannot fill.
  {{X:KEY}}  wording that depends on WHICH part AIAS 4.0 adds. Grounding (v1.22) is in line, and the release
             pre-registration is conditional on its gate rule GB (v1.22 r2 §3.5) returning PASS (Pablo, Thu
             2026-11-26, 7:13 am, via the control chat). With any other GB the Fri 2027-02-19 slot goes to the next
             part that passes under its OWN release pre-registration; Sentiment's redesign (v1.21) is the candidate
             in line, and its wording is kept here for that case (papers/aias_4_0/SENTIMENT_SWITCH_NOTES.md).
             PARTS[part][KEY] holds the text, which may itself carry L and P tokens. Every build names its part
             (--part grounding | sentiment); nothing else in the drafts changes.

A content dict with "requires": [FLAG, ...] is kept only when every FLAG ("!FLAG" negated) holds in the values file.

  python3 papers/aias_4_0/tokens_aias4.py                 # table: token -> input -> source -> earliest date
  python3 papers/aias_4_0/tokens_aias4.py --inputs        # the future inputs and their dates
"""
import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import sources_aias4 as S  # noqa: E402

TOKEN = re.compile(r"\{\{([LPX]):([A-Za-z0-9_.]+)\}\}")
ANY_TEMPLATE = re.compile(r"\{\{|\{%")
VALUES_DEFAULT = ROOT / "osf" / "aias_4_0" / "outputs" / "aias_4_0_values.json"   # written at the data lock
PART_NAMES = ("grounding", "sentiment")

# ---------------------------------------------------------------------------------------------------------------
# Future inputs. Dates come from locked or dated records (cited) or from Pablo's dated messages; a date that
# depends on a decision or an outcome not yet known says so.
INPUTS = {
    "I0_release_prereg": {
        "what": "AIAS 4.0 release pre-registration (r0 drafted 2026-11-26 on this branch): four-score calibration, "
                "four-score dissociation, outcome-contingent wording, predictive leg registered pending",
        "file": "osf/aias_4_0/prereg/PRE_REGISTRATION_aias_4_0.md; tag aias-4-0-prereg-r1; anchor osf/aias_4_0/anchor/",
        "step": "Grounding: r0b -> r1 by Mon 2026-11-30 -> Pablo -> lock 24 h later, before t5's first call "
                "(Thu 2026-12-03 06:00 UTC) -> OSF ec6wh aias_4_0/prereg (a 2026 lock deposits to ec6wh); run only "
                "if GB = PASS. Sentiment: its own release pre-registration, only if GB is not PASS and v1.21 passes",
        "prereg": "DRAFT r0b (this branch); conditional on GB = PASS",
        "pablo": "new pre-registration: r1 reaches him by Mon 2026-11-30 (morning); his choices in its §17",
        "earliest": "Grounding: r1 by Mon 2026-11-30, lock by Wed 2026-12-02 evening CT, before t5's first call "
                    "(Pablo, Thu 11/26 7:13 am, via the control chat). Sentiment: a separate pre-registration after "
                    "v1.21's Stage C (judge from Mon 2026-12-07 06:00 UTC, v1.21 §13); date [OPEN]",
    },
    "I1_part_gate": {
        "what": "The added part's gate. Grounding: v1.22 Stage 1 output (HB1-HB4 and the completion rule GB, "
                "r2 §3.5). Sentiment: v1.21 GATE (§8) after Stage C",
        "file": "Grounding: osf/methodology/v1_22/outputs/stage1/ (branch v1.22). Sentiment: v1.21 Stage C "
                "verdicts (branch sentiment-redesign)",
        "step": "t5 collected (v0.45, from Thu 2026-12-03) and scored -> the part's Stage 1 / Stage C, once",
        "prereg": "Grounding: v1.22 DRAFT r2 (locks as r3, tag v1.22-prereg-r1). Sentiment: LOCKED v1.21-prereg-r1",
        "pablo": "no (a MARGINAL Grounding gate goes to him under v1.22 r2 §3.5; a FAIL ends the part's 4.0 role)",
        "earliest": "Grounding about Sun 2026-12-06 (Pablo, Thu 11/26 7:11 am: re-audit right after t5's last "
                    "call, est. Dec 3-5). Sentiment: after Mon 2026-12-07 (judge start), date [OPEN]",
    },
    "I2_aias3_data_lock": {
        "what": "AIAS 3.0's data lock: its class (A/B/C/U), its calibration table and Cov*'s rule as selected",
        "file": "osf/aias_3_0/outputs/ (tag aias-3-0-data-locked)",
        "step": "AIAS 3.0 release pre-registration (r0 at 1072cdc) -> lock -> runs -> data lock",
        "prereg": "AIAS 3.0 r0 DRAFT (locks as aias-3-0-prereg-r1)",
        "pablo": "only if 3.0 is class C (pause; his decision)",
        "earliest": "right after the Preview's data lock, about Fri 2026-12-04 to Sat 12/5 (Pablo, Thu 11/26 "
                    "7:13 am, via the control chat; AIAS 3.0 r0 §11.4 at 1072cdc still says Sat 2026-12-12)",
    },
    "I3_preview_outputs": {
        "what": "AIAS 6.0 Preview outputs: its Coverage status, H_PC_N3, and its rows for the added part "
                "(Grounding: descriptive rows, because the Preview reads v1.13's MARGINAL gate; Sentiment: none, the "
                "Preview's Sentiment is v1.11's score, not v1.21's tone)",
        "file": "osf/aias_6_0_preview/outputs/results_aias_6_0_preview.json",
        "step": "score_aias_6_0_preview.py --run, once, at the Preview data lock",
        "prereg": "LOCKED (aias-6-0-preview-prereg-r1)",
        "pablo": "no",
        "earliest": "data lock the day v1.14 Stage 2 exists, about Fri 2026-12-04 to Sat 12/5 (Pablo, Thu 11/26 "
                    "7:13 am, via the control chat); public as soon as ready, about Thu 2026-12-10 (Pablo, Thu "
                    "11/26 7:39 am, control chat)",
    },
    "I4_calibration": {
        "what": "Three -> four-score calibration (the N -> N+1 step): the part's rating rule, eight candidate "
                "combined scores against K1-K3 extended, the selection, the share of brands rated",
        "file": "osf/aias_4_0/outputs/aias_4_0_calibration.json (score_aias_4_0.py --calibration, once)",
        "step": "after I0's lock, I1 and I2; reads 3.0's score set, the part's t4 score and t5 values for the "
                "selection",
        "prereg": "in I0 (DRAFT r0)",
        "pablo": "inside I0",
        "earliest": "Grounding: after I0's lock, I1 = PASS and I2, about Sun 2026-12-06 to Mon 12/7",
    },
    "I5_dissociation": {
        "what": "Four-score dissociation: the part against Presence, Consistency and Coverage together (R_adj, "
                "j = 3), pairwise rows, the Coverage pair as a class input, the Preview's rows as read",
        "file": "osf/aias_4_0/outputs/aias_4_0_dissociation.json (score_aias_4_0.py --dissociation, once)",
        "step": "after I0's lock, I2 and I3",
        "prereg": "in I0 (DRAFT r0)",
        "pablo": "inside I0; class C pauses drafting for his decision",
        "earliest": "about Sun 2026-12-06 to Mon 12/7 (after I1 = PASS, I2 and I3, each about 12/4 to 12/6)",
    },
    "I6_predictive_part": {
        "what": "The part added to v0.43 Stage 2 by its §2.6 amendment (outcome: search-interest change to the four "
                "weeks ending 2027-03-06); Amazon sales rank only via one licensed Keepa month in March 2027, which "
                "needs Pablo's separate go",
        "file": "amendment: osf/v43/prereg/ (with I0's lock); result: v0.43 Stage 2 verdicts",
        "step": "amendment deposited with I0; three outcome pulls from 2027-03-10, at least 24 h apart",
        "prereg": "RULE LOCKED (v0.43 §2.6); the amendment text is Appendix A of I0",
        "pablo": "Keepa: yes (separate go and account); the search-interest leg: no (registered pending, as 3.0's D3)",
        "earliest": "amendment with I0's lock; result not before Fri 2027-03-12 (not part of AIAS 4.0)",
    },
    "I7_t5_scored": {
        "what": "t5 (v0.45) scored Presence and Consistency on N3, used by the calibration's selection "
                "(partial retest) and read by the part's gate",
        "file": "osf/v45/ outputs of score_v0_45.py",
        "step": "t5 collection (window from Thu 2026-12-03 06:00 UTC, 72 h), acquisition lock, coding, scoring once",
        "prereg": "LOCKED (v0.45-prereg-r1)",
        "pablo": "no",
        "earliest": "before the Grounding gate (about Sun 2026-12-06)",
    },
    "I8_apostrophe": {
        "what": "S-Q for the added part: the typographic-apostrophe reading applied to its t4 inputs (as AIAS 3.0 "
                "§10.2 does for Coverage); for Grounding, whether the t4 S-Q coded tables (v0.45, 47f1748) include "
                "the search-on answers is [OPEN]",
        "file": "osf/aias_4_0/outputs/aias_4_0_dissociation.json (S-Q block)",
        "step": "in the same run as I5",
        "prereg": "in I0 (DRAFT r0)",
        "pablo": "no (sensitivity; never changes a verdict)",
        "earliest": "with I5",
    },
    "I9_build": {
        "what": "Build facts: PDFs, page counts, report code, cover image, abstract as published, plain summary, "
                "deposit, deviations count, Fable review",
        "file": "the built PDFs and the deposit receipts",
        "step": "charts -> paper -> report (after the paper) -> page-by-page pre-flight -> Fable review -> deposit "
                "-> website",
        "prereg": "n/a",
        "pablo": "cover image (photo library series image for AIAS 4.0), report code; Zenodo token if anything "
                 "deposits in January (deposit rule of Nov 25)",
        "earliest": "after the data lock (about Sun 2026-12-06 to Mon 12/7); ship target about Fri 2026-12-18, "
                    "fallback Wed 2026-12-30 if the chain slips (Pablo, Thu 11/26 7:39 am, control chat)",
    },
}

PENDING = {
    # pre-registration and lock record
    "PREREG_TAG": ("I0_release_prereg", "tag name", "the release pre-registration tag"),
    "PREREG_COMMIT": ("I0_release_prereg", "tag object -> commit (10 hex)", "commit the tag names"),
    "PREREG_DATE": ("I0_release_prereg", "tagger date (UTC)", "lock date"),
    "DATA_LOCK_TAG": ("I9_build", "tag aias-4-0-data-locked", "data-lock tag name"),
    "DEVIATIONS_COUNT": ("I9_build", "count of dated entries in osf/aias_4_0/anchor/DEVIATIONS.md", "number"),
    "PAPER_STATUS_LEAD": ("I9_build", "build stage, written by datalock_aias4.py", "paper status lead"),
    # headline (wording fixed in I0, chosen mechanically at the data lock)
    "CLASS": ("I0_release_prereg", "values.class (I0 §6.2 rule on I5's verdicts)", "wording class"),
    "HEADLINE": ("I0_release_prereg", "values.headline (I0 §6.2 row for CLASS)", "headline sentence"),
    "REPORT_HEADLINE": ("I0_release_prereg", "values.report_headline (I0 §6.2)", "report headline"),
    # the added part's gate (I1)
    "PART_GATE": ("I1_part_gate", "Grounding: GB word; Sentiment: GATE word", "the part's gate as issued"),
    "PART_GATE_DATE": ("I1_part_gate", "UTC date of the scored output's commit", "gate date"),
    "PART_B_SENTENCE": ("I1_part_gate", "verdict words and statistics -> I0 §6.3 sentence W10",
                        "what the second test of the part found"),
    "PART_RETEST_SENTENCE": ("I1_part_gate", "Grounding HB2 (and HB3); Sentiment H4 -> I0 sentence W6",
                             "the part's stability over about three weeks"),
    # AIAS 3.0 (I2)
    "COV_CLASS_SENTENCE": ("I2_aias3_data_lock", "3.0 class and headline -> I0 sentence W11",
                           "how AIAS 3.0 released Coverage"),
    # calibration (I4)
    "CAL_RULE": ("I4_calibration", "selected.rule", "the part's scale and rating rule as selected"),
    "CAL_SHARE_RATED": ("I4_calibration", "selected.share_rated_112 (3 decimals)", "share of 112 brands rated"),
    "CAL_N_CANDIDATES": ("I4_calibration", "candidates (count)", "number of candidate combined scores"),
    "CAL_COMPOSITE_SENTENCE": ("I4_calibration", "composite.verdict -> I0 sentence W1", "whether any combination passed"),
    "CAL_RHO_AP": ("I4_calibration", "CAL_RHO_AP.value (3 decimals) with its candidate and basis (r1 section 2.1 R3)",
                   "the selected candidate's |rho| with Presence, or the smallest of the eight"),
    "CAL_RHO_AP_VALUE": ("I4_calibration", "CAL_RHO_AP.value (3 decimals) alone", "the number of CAL_RHO_AP"),
    "FIG_CALIBRATION": ("I4_calibration", "figure built from calibration.json", "figure / chart path"),
    # dissociation (I5, I3)
    "DIS_VERDICT": ("I5_dissociation", "verdicts.H4_X_Joint (word)", "the release's own test"),
    "DIS_JOINT": ("I5_dissociation", "joint.statistic R_adj (3 decimals)", "the part against the three together"),
    "DIS_N": ("I5_dissociation", "joint.n", "brands rated on all four"),
    "DIS_RHO_P_X": ("I5_dissociation", "pairs.P_X.rho (3 decimals)", "rho with Presence on U4"),
    "DIS_RHO_C_X": ("I5_dissociation", "pairs.C_X.rho (3 decimals)", "rho with Consistency on U4"),
    "DIS_RHO_COV_X": ("I5_dissociation", "pairs.Cov_X.rho and verdict -> I0 sentence", "the Coverage pair on U4"),
    "DIS_PREVIEW_SENTENCE": ("I3_preview_outputs", "the Preview's rows for the part -> I0 sentence",
                             "the Preview's locked tests, as read"),
    "FIG_DISSOCIATION": ("I5_dissociation", "figure built from dissociation.json", "figure / chart path"),
    # predictive validity (I6)
    "PRED_SENTENCE": ("I6_predictive_part", "amendment status -> I0 sentence W4", "predictive status of the part"),
    "PRED_AMENDMENT_DATE": ("I6_predictive_part", "deposit date of the v0.43 amendment", "date"),
    # coding sensitivity (I8)
    "APOS_SENTENCE": ("I8_apostrophe", "S-Q label changes -> I0 sentence W5", "effect of the apostrophe reading"),
    # build (I9)
    "MONTH": ("I9_build", "release month", "date line"),
    "PAPER_PAGES": ("I9_build", "pdfinfo of the paper PDF", "page count"),
    "REPORT_PAGES": ("I9_build", "pdfinfo of the report PDF", "page count"),
    "REPORT_CODE": ("I9_build", "report_catalogue entry (Pablo's call)", "report code"),
    "REPORT_FILE": ("I9_build", "report PDF file name", "file name"),
    "COVER_IMAGE": ("I9_build", "photo library series image for AIAS 4.0 (Pablo)", "cover image id"),
    "DEPOSIT": ("I9_build", "deposit receipt (ec6wh path in 2026; OSF Registries + Zenodo from January 2027)",
                "where the record is"),
    "ABSTRACT_VERBATIM": ("I9_build", "the paper's abstract as published", "abstract for content/abstracts.json"),
    "PLAIN_FOUND": ("I9_build", "drawn only from the published abstract", "plain 'found' line"),
    "PLAIN_SHORT": ("I9_build", "drawn only from the published abstract", "plain 'short' paragraph"),
    "PART_REFS": ("I9_build", "reference entries of the part's Paper B / redesign paper as published (Grounding: "
                  "v1.22; Sentiment: v1.20 and v1.21)", "reference list lines"),
}

FLAGS = {
    "PRED_RESULT": "v0.43 Stage 2 has a verdict for the part (not before 2027-03-12; never in AIAS 4.0 by schedule)",
    "COMPOSITE_ADOPTED": "I4 adopted a combined score (default: never in 4.0; I0 §4.6)",
    "PREVIEW_ROWS": "the Preview issued rows for the part (Grounding: yes if its outputs exist; Sentiment: never)",
}

# ---------------------------------------------------------------------------------------------------------------
# PARTS: the wording that changes with the part. Grounding first (in line; I0 runs only if GB = PASS); Sentiment
# only if Grounding's gate is FAIL, MARGINAL or UNDETERMINED, v1.21's gate is PASS, and a separate Sentiment release
# pre-registration is locked (I0 §1.4; papers/aias_4_0/SENTIMENT_SWITCH_NOTES.md).
PARTS = {
    "grounding": {
        "PART": "Grounding",
        "PART_LC": "grounding",
        "SYM": r"G\*",
        "SYM_MATH": r"G^*",
        "SLUG_PART": "grounding",
        "VERSIONS": "v1.13 and v1.22",
        "TITLE_PART": "Presence, Consistency, Coverage and Grounding",
        "SUBTITLE": "The AIAS™ 4.0 Release: What AI Answers Rest On When They Search, Added to the Measurement",
        "REPORT_TITLE": "Named, and Resting on Whose Pages",
        "DECK": "AIAS™ 4.0 adds Grounding: how far AI answers that search the web rest on a brand's own website",
        "CONDITION": "search on",
        "DEF": "the share of a brand's search-on AI answers whose retrieved sources include the brand's own "
               "website, rated when at least {{L:g.floor}} such answers name the brand and the brand has a recorded "
               "own domain",
        "PLAIN_DEF": "how often AI answers that search the web for a category rest on a brand's own website",
        "PAPER_A": "Grounding Paper A (Methodology v1.13) built the score from the same week's search-on answers and "
                   "ran the separability gate: {{L:g.gate}}. The score was separate from Consistency (within category, ρ = "
                   "{{L:g.h2.rho_a}} and {{L:g.h2.rho_b}}, {{L:g.h2.v}}); its link with Presence sat between the "
                   "bands (ρ = {{L:g.h1.rho_a}} and {{L:g.h1.rho_b}} with search on and off, n = {{L:g.h1.n}}, "
                   "{{L:g.h1.v}}); and run-to-run reliability could not be computed, because too few brands had "
                   "enough grounded answers in a single run ({{L:g.h3.n1}}, {{L:g.h3.n2}} and {{L:g.h3.n3}} brands "
                   "per run pair, below the floor the test needed; {{L:g.h3.v}}).",
        "PAPER_B": "Grounding Paper B (Methodology v1.22) re-tested the two unmet conditions on fresh answers three "
                   "weeks later, with a completion rule fixed before those answers existed. {{P:PART_B_SENTENCE}}",
        "OVERLAP_NOTE": "Against Coverage, Paper A's reading on the same week was {{L:g.h6.rho}} (n = {{L:g.h6.n}}, "
                        "{{L:g.h6.v}}); no later test re-measured it.",
        "PREVIEW_NOTE": "The AIAS 6.0 Preview reads Grounding by {{L:pv.g_rule}}, so it prints Grounding's rows as "
                        "descriptive, outside its verdicts.",
        "LABEL": "released component; gate completed on a second wave after a marginal first gate",
        "CONDITIONAL": "conditional on a MARGINAL Paper A gate completed by Paper B",
        "LOCK_WHEN": "before the first answer of the wave that completed Grounding's gate was collected, on the "
                     "condition, fixed in advance, that the gate returned PASS,",
        "FIG_A_LINE": "![Every computed gate leg of Grounding Paper A against its pre-registered bands, with bootstrap "
                      "intervals (Grounding Paper A, figure unchanged). ]"
                      "(../../reports/figs/v113/chart_07_legs_bands.pdf){#fig:ga width=92%}",
        "LIMIT": "Grounding is read from search-on answers while the other three scores are read with search off; "
                 "one search-using model supplied few grounded answers (Gemini 4 Argon returned sources in a share of "
                 "{{L:g.mq2.gemini}} of its category answers), and most retrieved domains fell outside the source "
                 "classes (share {{L:g.mq3.share}}).",
        "FUTURE": "A third wave ($t_6$, targeted for {{L:t6.target}}) extends Grounding's stability test under Paper "
                  "B's second stage; Coverage with search on and the structure studies of Paper B are reported "
                  "there.",
        "REF": "González Castro, P. U. (2026). *{{L:g.title}}* (AIAS™ Methodology v1.13). Third System; OSF "
               "`ec6wh/methodology/v1_13`.\n\n{{P:PART_REFS}}",
    },
    "sentiment": {
        "PART": "Sentiment",
        "PART_LC": "sentiment",
        "SYM": "TONE",
        "SYM_MATH": r"\mathrm{TONE}",
        "SLUG_PART": "sentiment",
        "VERSIONS": "v1.20 and v1.21",
        "TITLE_PART": "Presence, Consistency, Coverage and Sentiment",
        "SUBTITLE": "The AIAS™ 4.0 Release: The Tone of AI Answers, Added to the Measurement",
        "REPORT_TITLE": "Named, and in What Tone",
        "DECK": "AIAS™ 4.0 adds Sentiment: how favourably AI answers describe a brand beside the brands named with it",
        "CONDITION": "search off",
        "DEF": "{{L:s.v121.measure}}, that is, how favourably answers describe the brand compared with the other brands "
               "named in the same answers, judged by two AI judges",
        "PLAIN_DEF": "how favourably AI answers describe a brand compared with the brands named beside it",
        "PAPER_A": "Sentiment's first measure followed Presence too closely: its separability test was "
                   "{{L:s.v120.h2.v}} (within category, ρ = {{L:s.v120.h2.t1}}, {{L:s.v120.h2.t2}} and {{L:s.v120.h2.t3}} at three "
                   "waves; Methodology v1.20).",
        "PAPER_B": "A redesigned measure, {{L:s.v121.measure}}, was fixed in advance and locked on "
                   "{{L:s.v121.locked}} (Methodology v1.21), then tested once on unseen answers. "
                   "{{P:PART_B_SENTENCE}}",
        "OVERLAP_NOTE": "Before any calibration that combines it, the redesign's own rule tests tone against each "
                        "other score on the same brands under the same bands (Methodology v1.21, §8).",
        "PREVIEW_NOTE": "The AIAS 6.0 Preview's Sentiment is the first measure, not the redesign, so it prints no "
                        "row for tone.",
        "LABEL": "released component; provisional (AI-judged; human-label check pending)",
        "CONDITIONAL": "AI-judged and provisional until the human-label check",
        "LOCK_WHEN": "after Sentiment's gate was issued, under a release pre-registration of its own,",
        "FIG_A_LINE": "",
        "LIMIT": "Sentiment is judged by AI models, not by people; the human-label check is pending.",
        "FUTURE": "The human-label check of the judges (Sentiment Paper B) decides whether the provisional label is "
                  "removed.",
        "REF": "{{P:PART_REFS}}",
    },
}


class TokenError(KeyError):
    pass


def keys_in(obj):
    """All (kind, key) tokens in a string, list or dict (dict keys starting with '_' are notes)."""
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


def part_keys(part):
    """Tokens reachable through the X values of one part (L and P inside the part's wording)."""
    return keys_in(PARTS[part])


def load_values(path):
    d = json.loads(Path(path).read_text(encoding="utf-8"))
    for k in ("synthetic", "values", "flags", "part"):
        if k not in d:
            raise TokenError(f"values file {path} has no '{k}'")
    if d["part"] not in PART_NAMES:
        raise TokenError(f"values file names an unknown part: {d['part']}")
    return d


def resolve(kind, key, mode, values=None, part="grounding", _depth=0):
    """mode 'draft': L and X filled, P shown as a placeholder. mode 'final': all filled or an error."""
    if kind == "L":
        if mode == "final" and S.is_draft(key):
            raise TokenError(f"{{{{L:{key}}}}} is read from a draft commit ({S.DRAFT_COMMITS[S.LOCKED[key]['commit']]})")
        return S.resolve(key)
    if kind == "X":
        if part not in PARTS:
            raise TokenError(f"unknown part {part}")
        if key not in PARTS[part]:
            raise TokenError(f"unmapped part token {{{{X:{key}}}}} for part {part}")
        if _depth > 2:
            raise TokenError("X tokens nest too deep")
        return fill_text(PARTS[part][key], mode, values, None, part, _depth + 1)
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


def fill_text(s, mode, values=None, used=None, part="grounding", _depth=0):
    def rep(m):
        if used is not None:
            used.add((m.group(1), m.group(2)))
        return resolve(m.group(1), m.group(2), mode, values, part, _depth)
    out = TOKEN.sub(rep, s)
    if mode == "final" and ANY_TEMPLATE.search(out):
        raise TokenError(f"template syntax left after fill: {out[:90]}")
    return out


def fill_content(obj, mode, values=None, used=None, part="grounding"):
    if isinstance(obj, str):
        return fill_text(obj, mode, values, used, part)
    if isinstance(obj, dict):
        reqs = obj.get("requires", [])
        if mode == "final" and not all(holds(r, values) for r in reqs):
            return None
        out = {k: fill_content(v, mode, values, used, part) for k, v in obj.items()
               if k != "requires" and not str(k).startswith("_")}
        if mode == "draft" and reqs:
            out["_draft_requires"] = reqs
        return out
    if isinstance(obj, (list, tuple)):
        return [x for x in (fill_content(v, mode, values, used, part) for v in obj) if x is not None]
    return obj


def table():
    rows = []
    for k, (inp, where, what) in PENDING.items():
        i = INPUTS[inp]
        rows.append((k, inp, i["file"].split(";")[0], where, i["prereg"], i["earliest"]))
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description="AIAS 4.0 token map")
    ap.add_argument("--inputs", action="store_true")
    a = ap.parse_args(argv)
    if a.inputs:
        for k, i in INPUTS.items():
            print(f"{k}\n  file: {i['file']}\n  prereg: {i['prereg']}\n  Pablo: {i['pablo']}\n  earliest: {i['earliest']}")
        return 0
    for r in table():
        print("\t".join(r))
    print(f"\n{len(PENDING)} placeholder keys, {len(INPUTS)} future inputs, {len(S.LOCKED)} locked keys, "
          f"{len(PARTS)} part profiles ({', '.join(PARTS)}) with {len(PARTS['grounding'])} keys each")
    return 0


if __name__ == "__main__":
    sys.exit(main())
