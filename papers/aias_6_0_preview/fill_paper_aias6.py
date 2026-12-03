#!/usr/bin/env python3
"""
fill_paper_aias6.py -- fills papers/aias_6_0_preview/aias_6_0_preview_paper_template.md from the AIAS 6.0 Preview
scorer's outputs (osf/aias_6_0_preview/scripts/score_aias_6_0_preview.py --run, tag aias-6-0-preview-prereg-r1).

Introduction and Method are fixed text written from the locked pre-registration. Results and Discussion are written
in advance as alternative sentences, one per pre-registered outcome, inside blocks this script selects from the
scorer's outputs (template engine forked unchanged from papers/v1_11/fill_paper_v1_11.py on branch v1.11-paper, itself
from v1.12 and v0.42). The headline sentence follows the wording fixed in pre-registration section 6.6 (classes A,
A_k, B, C, U) and rules W1-W3; for class C (H_Structure FALSIFIED) drafting pauses: the fill refuses unless
--class-c-draft is given, which builds an internal draft marked as such.

No number is typed here: values are leaves of the scorer's outputs, formatted by named functions, with the provenance
of every value written beside the paper. The fill refuses outputs whose state or verdict words the locked scorer's
own functions do not reproduce (check_consistency), component files whose SHA-256 differs from the scorer's input
log, and (real mode) synthetic outputs, a missing tag or an anchor that does not name the tag's commit.

Usage (real run; see papers/aias_6_0_preview/PIPELINE.md):
  python3 papers/aias_6_0_preview/fill_paper_aias6.py
Synthetic test:
  python3 papers/aias_6_0_preview/fill_paper_aias6.py --synthetic --outputs /tmp/aias6_pipeline_test/synth/ranking_marginal \
      --fig-dir /tmp/aias6_pipeline_test/e2e/ranking_marginal/figs --out /tmp/aias6_pipeline_test/e2e/ranking_marginal/paper/aias_6_0_preview_paper_draft.md
"""
import argparse
import json
import math
import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import aias6_values as VV  # noqa: E402

ROOT = VV.ROOT
TEMPLATE = HERE / "aias_6_0_preview_paper_template.md"
ANCHOR = ROOT / "osf/aias_6_0_preview/anchor/git_anchor_aias_6_0_preview.json"
DEVIATIONS = ROOT / "osf/aias_6_0_preview/anchor/DEVIATIONS.md"
# Rehearsal only: AIAS6_DEVIATIONS names another copy of the record (for example the locked file with the proposed
# post-lock entries appended), so a synthetic build prints the entry count and numbers it will print once they are
# filed. Real mode refuses it (verify_real).
DEVIATIONS_ENV = "AIAS6_DEVIATIONS"


class FillError(RuntimeError):
    pass


# =========================================================================== template engine (forked unchanged)
_TAG = re.compile(r"\{%\s*(switch|case|endswitch|if|else|endif)\b\s*([^%]*?)\s*%\}")
_PH = re.compile(r"\{\{\s*([A-Z0-9_]+)\s*\}\}")


def _tokens(tpl):
    tpl = re.sub(r"(?m)^[ \t]*(\{%[^%]*%\})[ \t]*\n", r"\1", tpl)      # a tag alone on its line: drop the line
    out, pos = [], 0
    for m in _TAG.finditer(tpl):
        out.append(("text", tpl[pos:m.start()]))
        out.append((m.group(1), m.group(2).strip()))
        pos = m.end()
    out.append(("text", tpl[pos:]))
    return out


def _parse(toks, i, stop):
    nodes = []
    while i < len(toks):
        kind, arg = toks[i]
        if kind in stop:
            return nodes, i
        if kind == "text":
            nodes.append(("text", arg))
            i += 1
        elif kind == "if":
            then, i = _parse(toks, i + 1, {"else", "endif"})
            other = []
            if toks[i][0] == "else":
                other, i = _parse(toks, i + 1, {"endif"})
            if i >= len(toks) or toks[i][0] != "endif":
                raise FillError(f"unclosed if {arg}")
            nodes.append(("if", arg, then, other))
            i += 1
        elif kind == "switch":
            i += 1
            cases = []
            while i < len(toks) and toks[i][0] == "text":
                if toks[i][1].strip():
                    raise FillError(f"text between switch {arg} and its first case")
                i += 1
            while i < len(toks) and toks[i][0] == "case":
                alts = [a.strip() for a in toks[i][1].split("|")]
                body, i = _parse(toks, i + 1, {"case", "endswitch"})
                cases.append((alts, body))
            if i >= len(toks) or toks[i][0] != "endswitch":
                raise FillError(f"unclosed switch {arg}")
            nodes.append(("switch", arg, cases))
            i += 1
        else:
            raise FillError(f"unexpected {kind} {arg}")
    if stop:
        raise FillError(f"missing {stop}")
    return nodes, i


def _eval(nodes, cases, flags, used):
    out = []
    for n in nodes:
        if n[0] == "text":
            out.append(n[1])
        elif n[0] == "if":
            if n[1] not in flags:
                raise FillError(f"unknown flag {n[1]}")
            used.add(("flag", n[1]))
            out.append(_eval(n[2] if flags[n[1]] else n[3], cases, flags, used))
        else:
            var, alts = n[1], n[2]
            if var not in cases:
                raise FillError(f"unknown switch variable {var}")
            hit = [body for a, body in alts if cases[var] in a]
            if len(hit) != 1:
                raise FillError(f"switch {var}={cases[var]} matched {len(hit)} cases (need exactly 1)")
            used.add(("case", var, cases[var]))
            out.append(_eval(hit[0], cases, flags, used))
    return "".join(out)


def switch_alternatives(tpl):
    """{var: [list of alternative sets]} -- used by the tests to enumerate every outcome."""
    nodes, _ = _parse(_tokens(tpl), 0, set())
    acc = {}

    def walk(ns):
        for n in ns:
            if n[0] == "switch":
                acc.setdefault(n[1], []).append([a for a, _ in n[2]])
                for _, b in n[2]:
                    walk(b)
            elif n[0] == "if":
                walk(n[2]); walk(n[3])
    walk(nodes)
    return acc


def render(tpl, values, cases, flags):
    nodes, _ = _parse(_tokens(tpl), 0, set())
    used = set()
    body = _eval(nodes, cases, flags, used)
    missing = sorted({m.group(1) for m in _PH.finditer(body) if m.group(1) not in values})
    if missing:
        raise FillError(f"no value for placeholders: {missing}")
    body = _PH.sub(lambda m: values[m.group(1)], body)
    for bad in ("{{", "{%"):
        if bad in body:
            raise FillError(f"unfilled template syntax {bad!r} in output")
    return body


# =========================================================================== tables
def md_table(header, rows, align=None):
    align = align or ["l"] + ["r"] * (len(header) - 1)
    vis = lambda t: len(re.sub(r"\$[^$]*\$|\\[a-z]+|[{}`]", "x", t))      # visible width, roughly
    widths = [max(4, min(60, max([vis(header[j])] + [vis(r[j]) for r in rows]))) for j in range(len(header))]
    widths[0] += 4
    sep = ["|:" + "-" * w if a == "l" else "|" + "-" * w + ":" for a, w in zip(align, widths)]
    lines = ["| " + " | ".join(header) + " |", "".join(sep) + "|"]
    lines += ["| " + " | ".join(r) + " |" for r in rows]
    return "\n".join(lines)


class Cells:
    """Collects (formatted, source, path, fmt) for every number put in a table."""

    def __init__(self, val):
        self.val, self.cells = val, []

    def f(self, src, path, fmt, missing="--"):
        try:
            raw = self.val.raw(src, path)
        except VV.Missing:
            return missing
        if raw is None or (isinstance(raw, float) and not math.isfinite(raw)):
            return missing
        s = fmt(raw)
        self.cells.append((s, src, path, fmt.__name__))
        return s


# =========================================================================== consistency with the locked scorer
def scorer():
    sys.path.insert(0, str(ROOT / "osf/aias_6_0_preview/scripts"))
    import score_aias_6_0_preview as S  # noqa: E402  (read-only)
    return S


def _f(x):
    return float("nan") if x is None else float(x)


def check_consistency(src):
    """Every state and verdict word in the outputs is what the locked scorer's functions give (no new decision)."""
    S = scorer()
    V, G = src["results"], src["gates"]
    states = V["gate_states"]
    K = S.included_set(states)
    if K != V["K"] or G["K"] != K or G["gate_states"] != states:
        raise FillError(f"K / gate states are not the scorer's: {V['K']} vs {K}")
    v114 = G.get("v1.14") or {}
    if v114.get("STAGE1_VERDICT") or v114.get("GATE"):
        if S.gate_ranking(v114.get("GATE"), v114.get("STAGE1_VERDICT")) != states["R"]:
            raise FillError("Ranking state is not the scorer's reading of v1.14")
    for m, key in (("Cov", "v1.12_GATE"), ("G", "v1.13_GATE")):
        if G.get(key) and S.gate_component(G[key]) != states[m]:
            raise FillError(f"{m} state is not the scorer's reading of {key}")
    if G.get("v1.11_H1_H5") is not None and S.gate_sentiment(G["v1.11_H1_H5"], bool(G.get("S_t4"))) != states["S"] \
            and states["S"] != "PASS":
        raise FillError("Sentiment state is not the scorer's reading of v1.11")
    for m in ("P", "C"):
        if V["labels"][m]["bridge"] not in S.BRIDGE.values():
            raise FillError(f"bridge label of {m} is not one of the scorer's")
    st = V["structure"]
    panel_ok = bool(V["MQ_Panel"]["ok"])
    if not panel_ok or "S_tests" not in st:
        if st["H_Structure"]["verdict"] != "UNDETERMINED" or st["wording_class"] != "U":
            raise FillError("no structure test, but H_Structure is not UNDETERMINED / class U")
        return
    s_res = {}
    for t in st["S_tests"].values():
        if t.get("source", "Preview") == "Preview":
            ok = (t.get("n") or 0) >= S.N_FLOOR_UNITS and (t.get("categories") or 0) >= S.MIN_CATEGORIES
            if S.band(_f(t["rho"]), ok) != t["verdict"]:
                raise FillError(f"S-test {t['pair']}: verdict {t['verdict']} is not the band of its rho")
        s_res[tuple(t["pair"])] = t
    for x, t in st["I_tests"].items():
        r = _f(t.get("R_adj"))
        if (S.band(r, True) if math.isfinite(r) else "UNDETERMINED") != t["verdict"]:
            raise FillError(f"I-test {x}: verdict {t['verdict']} is not the band of its R_adj")
    status = {m: S.component_status(m, K, s_res, st["I_tests"]) for m in K}
    hs = S.h_structure(K, status, panel_ok)
    if status != st["status"] or hs["verdict"] != st["H_Structure"]["verdict"] or \
            S.wording_class(hs["verdict"], hs["k"]) != st["wording_class"] or s_res[("P", "C")]["verdict"] != st["H_PC_N3"]:
        raise FillError(f"structure words not reproduced: file {st['H_Structure']['verdict']}/{st['wording_class']}, "
                        f"scorer {hs['verdict']}")


# =========================================================================== values
def esc(s):
    return str(s).replace("_", "\\_")


BAND_WORD = {"CONFIRMED": "at most 0.30", "MARGINAL": "between 0.30 and 0.50", "FALSIFIED": "at least 0.50",
             "UNDETERMINED": "below the floor"}


def put_or(val, name, src, path, fmt, alt="n/a"):
    try:
        return val.put(name, src, path, fmt)
    except VV.Missing:
        return val.word(name, alt, [src] + list(path) + ["(null)"])


def names(parts):
    return VV.joinand(VV.NAME[m] for m in parts)


# sensitivities of section 10, in the plan's order, with the labels printed for them
SENS_ORDER = ("SA_without_coi_unit", "SB_uncentred", "SC_leave_one_category_out", "SD_S_tests_on_U_K",
              "SE_without_Sentiment", "SF_Ranking_by_MNP", "SG_Sentiment_legacy_panel", "SH_search_on_variants")
SENS_ROW = {"SA_without_coi_unit": "SA: without the COI-flagged unit", "SB_uncentred": "SB: uncentred ranks",
            "SC_leave_one_category_out": "SC: leave one category out",
            "SD_S_tests_on_U_K": "SD: S-tests on the complete-profile set", "SE_without_Sentiment": "SE: without Sentiment",
            "SF_Ranking_by_MNP": "SF: Ranking by v1.10's MNP", "SG_Sentiment_legacy_panel": "SG: Sentiment, legacy panel",
            "SH_search_on_variants": "SH: search-on variants"}
SENS_WORDS = {"SA": "the conflict-of-interest-flagged unit left out", "SB": "uncentred ranks",
              "SC": "one category left out", "SD": "the S-tests on the complete-profile set",
              "SE": "Sentiment left out", "SF": "Ranking read by v1.10's mean normalised position",
              "SG": "Sentiment from the legacy panel", "SH": "the search-on versions of the scores"}
SENS_PLAIN = {"SA": "one flagged brand left out", "SB": "ranks not centred within category",
              "SC": "one category left out", "SD": "only the brands rated on every part",
              "SE": "Sentiment left out", "SF": "Ranking's older statistic", "SG": "Sentiment from the older panel",
              "SH": "the search-on versions of the scores"}


def sens_code(key):
    return str(key)[:2]


def sens_label(key):
    """'SH_search_on_variants' -> 'SH'; 'SC without v0.19' -> 'SC, without Headphones'."""
    key = str(key)
    if key.startswith("SC without "):
        c = key.replace("SC without ", "")
        return f"SC, without {VV.CAT.get(c, esc(c))}"
    return sens_code(key)


def sens_test(test):
    """'status Cov' -> 'status of Coverage'; 'S-test PxCov' -> 'S-test Presence × Coverage'."""
    if test.startswith("status "):
        return "status of " + VV.NAME.get(test[7:], esc(test[7:]))
    if test.startswith("S-test "):
        a, _, b = test[7:].partition("x")
        return f"S-test {VV.NAME.get(a, a)} × {VV.NAME.get(b, b)}"
    return esc(test)


def S_SEP_CONF():
    return float(scorer().SEP_CONF)


def compute(src, synthetic, fig_dir, prereg_commit, prereg_date, deviations, class_c_draft):
    V, G = src["results"], src["gates"]
    st = V["structure"]
    states = V["gate_states"]
    K = V["K"]
    panel_ok = bool(V["MQ_Panel"]["ok"])
    struct = panel_ok and "S_tests" in st
    val = VV.Values(src)
    cls = st["wording_class"]
    cases = {"CASE_PANEL": "COMPLETE" if panel_ok else "REDUCED", "CASE_R": states["R"], "CASE_S": states["S"],
             "CASE_COV": states["Cov"], "CASE_G": states["G"], "CLASS": cls,
             "CASE_HS": st["H_Structure"]["verdict"]}
    r_pending = not (G.get("v1.14") or {}).get("GATE")
    # Preview call 2 (Pablo, Wed 2026-11-25, 7:15 am CT): without v1.11's verdicts (v1.11 issued no verdict file)
    # the plan's legacy-panel fallback for Sentiment (section 3.4, SG) is printed as pending, with that cause.
    s_fallback_pending = states["S"] == "NOT_RUN" and G.get("v1.11_H1_H5") is None
    flags = {"SYNTHETIC": synthetic, "CLASS_C_DRAFT": cls == "C", "STRUCT": struct, "W2": states["S"] == "NOT_RUN",
             "S_FALLBACK_PENDING": s_fallback_pending,
             "RANK_SHOWN": states["R"] != "NOT_RUN", "R_PENDING": r_pending,
             "ANY_EXPLORATORY": any("label" in t for t in list((st.get("S_tests") or {}).values())
                                    + list((st.get("I_tests") or {}).values())),
             "ANY_MARGINAL_PART": bool(st.get("descriptive_marginal_pairs")),
             "COV_REDUCED": bool(V["labels"]["Cov"].get("reduced_panel")),
             "G_REDUCED": bool(V["labels"]["G"].get("reduced_panel")),
             # Sentiment scored on the t4 answers (S_t4): the AI-judged sentences print only then
             "S_SCORED": bool(G.get("S_t4")),
             # section 4.2 FAIL row: a part that did not pass has its correlations in an appendix table
             "ANY_FAIL_PART": struct and any(states[m] == "FAIL" for m in ("R", "S", "Cov", "G")),
             # the fixed wording says "provisional parts" (classes A and A_k): say which are published
             "PROV_NOTE": cls in ("A", "A_k"),
             "SENS_HS_CHANGE": False, "R_LEG_NOTE": False, "UK_LEANS": False, "UNDER_REVIEW": False,
             # Fable review, Dec 3: CONFIRMED S-tests whose 90% interval reaches past the bar (Limitations)
             "CI_WIDE": False}
    val.word("CI_LIMIT", "", ["results", "structure", "S_tests"])
    val.word("PREREG_TAG", V["prereg_tag"], ["results", "prereg_tag"])
    val.word("PREREG_COMMIT", prereg_commit, ["git", f"refs/tags/{VV.EXPECTED_PREREG_TAG}"])
    val.word("PREREG_DATE", prereg_date, ["git", "taggerdate"])
    val.word("PAPER_DATE", "Synthetic test build" if synthetic else
             datetime.fromisoformat(V["created_utc"]).strftime("%B %Y"), ["results", "created_utc"])
    val.word("FIG_DIR", str(fig_dir), ["argument --fig-dir"])
    val.word("FIG_CAPTION", "SYNTHETIC TEST DATA --- NOT RESULTS." if synthetic else "", ["synthetic flag"])
    val.word("DEV_SENTENCE", deviations[0], deviations[1])
    dev_s = deviations[2].get("sentiment")
    if s_fallback_pending and dev_s is None and not synthetic:
        raise FillError("Sentiment's legacy-panel reading is pending but the deviations record has no entry for it "
                        "(file the proposed entry of proposed_deviations_preview.md first)")
    val.word("DEV_S_REF", f"DEVIATIONS Entry {dev_s}" if dev_s is not None else
             "DEVIATIONS: entry not yet filed, synthetic build", deviations[1])
    val.word("VALIDATION_LINE", V["validation_status_line"], ["results", "validation_status_line"])

    # ---------------- K, states and the words of section 6.6
    out_parts = [m for m in VV.ORDER if m not in K]
    kword = VV.NUMWORD[len(K)]
    byphrase = {}
    for m in out_parts:
        byphrase.setdefault(VV.STATE_PHRASE.get(states[m], states[m].lower()), []).append(m)
    outside = "; ".join(f"{names(ms)} {'are' if len(ms) > 1 else 'is'} {ph}" for ph, ms in byphrase.items())
    val.word("K_SENTENCE", f"The included set has {kword} parts ({names(K)}).",
             ["results", "K", "gate_states"])
    val.word("K_CAPTION", "Included set $K$: " + names(K) + ".", ["results", "K"])
    val.word("OUTSIDE_PHRASE", outside or "every part is in it", ["results", "gate_states"])
    prov_k = [m for m in K if m not in ("P", "C")]
    if cls == "A":
        pn = "Presence and Consistency are published; the other four are provisional."
    elif len(prov_k) == 1:
        pn = f"Presence and Consistency are published; {names(prov_k)} is the provisional one."
    else:
        pn = f"Presence and Consistency are published; {names(prov_k)} are the provisional ones."
    val.word("PROV_NOTE_SENTENCE", "The fixed wording says “provisional parts”. " + pn, ["results", "K"])
    pc = (st.get("S_tests") or {}).get("PxC")
    if pc is not None:
        put_or(val, "HPC_RHO", "results", ["structure", "S_tests", "PxC", "rho"], VV.r3m)
        val.put("HPC_N", "results", ["structure", "S_tests", "PxC", "n"], VV.i0)
        put_or(val, "HPC_LO", "results", ["structure", "S_tests", "PxC", "ci90", 0], VV.r3m)
        put_or(val, "HPC_HI", "results", ["structure", "S_tests", "PxC", "ci90", 1], VV.r3m)
        val.word("HPC_V", st["H_PC_N3"], ["results", "structure", "H_PC_N3"])
    hpc = st.get("H_PC_N3")
    w1 = {"CONFIRMED": "Presence and Consistency stay separable on the newest models.",
          "MARGINAL": f"Presence and Consistency stay separable on the newest models, with moderate coupling "
                      f"(ρ = {val.vals.get('HPC_RHO')}).",
          "FALSIFIED": f"On the newest models Consistency moves with Presence (ρ = {val.vals.get('HPC_RHO')}); "
                       f"AIAS 2.0's separability is shown on the retiring panel only.",
          "UNDETERMINED": "Whether Presence and Consistency stay separable on the newest models could not be determined "
                          "(H\\_PC\\_N3 below its floor).",
          None: "Presence and Consistency were not tested on the newest models (no structure test, §4.3)."}[hpc]
    val.word("W1_SENTENCE", w1, ["results", "structure", "H_PC_N3"],
             ["HPC_RHO"] if hpc in ("MARGINAL", "FALSIFIED") else [])
    val.word("S_FALLBACK_CAUSE", "v1.11 issued no verdict file, because its judge stage halted under its own "
             "pre-registered rule", ["gates", "v1.11_H1_H5"])
    val.word("W2_SENTENCE", ("Sentiment is not on the Preview's panel (NOT RUN), and its legacy-panel fallback is "
                             "pending: " + val.vals["S_FALLBACK_CAUSE"] + ".") if s_fallback_pending else
             "Sentiment is not on the Preview's panel: it is reported beside the profile as a separate "
             "reading on the legacy panel.", ["results", "gate_states", "S"])
    hs = st["H_Structure"]
    for k in ("k", "d", "u"):
        val.put(f"HS_{k.upper()}", "results", ["structure", "H_Structure", k], VV.i0)
    k = hs["k"]
    if not panel_ok:
        cause = "an N3 model failed v0.42's drop rule in the search-off condition (§4.3)"
    elif k < 3:
        cause = f"fewer than three parts were in the included set (only {names(K)})"
    else:
        cause = "fewer than three included parts had a determined status"
    val.word("U_CAUSE", cause, ["results", "structure", "H_Structure"])
    val.word("CLASS", {"A_k": "A$_k$"}.get(cls, cls), ["results", "structure", "wording_class"])
    if cls == "A":
        head = "On the newest models, the six provisional parts of AI Availability are six separate readings of a brand."
    elif cls == "A_k":
        head = (f"On the newest models, the {kword} provisional parts measured so far are separate readings of a brand"
                + (f"; {outside}." if outside else "."))
    elif cls == "B":
        bits = []
        for key, t in st["S_tests"].items():
            if t["verdict"] == "FALSIFIED":
                a, b = t["pair"]
                r = val.put(f"OVL_{key}", "results", ["structure", "S_tests", key, "rho"], VV.r3m)
                bits.append(f"{VV.NAME[b]} overlaps {VV.NAME[a]} (ρ = {r})")
        for m in K[1:]:
            if st["status"][m] == "PARTLY DISTINCT":
                earlier = [e for e in K if VV.ORDER.index(e) < VV.ORDER.index(m)
                           and st["S_tests"][f"{e}x{m}"]["verdict"] == "MARGINAL"]
                with_ = [VV.NAME[e] for e in earlier]
                if st["I_tests"].get(m, {}).get("verdict") == "MARGINAL":
                    with_.append("the earlier parts taken together")
                bits.append(f"{VV.NAME[m]} is only partly separable from {VV.joinand(with_)}")
            elif st["status"][m] == "UNDETERMINED":
                bits.append(f"the status of {VV.NAME[m]} could not be determined")
        head = (f"On the newest models, {VV.NUMWORD[hs['d']]} of the {kword} parts measured are separate readings of a "
                f"brand; " + "; ".join(bits) + ".")
    elif cls == "C":
        head = "No headline: under the pre-registration (§6.6, class C) drafting pauses and the author decides the direction."
    else:
        head = f"On the newest models, how the parts relate could not be determined: {cause}."
    val.word("HEADLINE", head, ["results", "structure", "wording_class"], [n for n in val.vals if n.startswith("OVL_")])
    # Report-only headline (Pablo, Wed 2026-11-25, 8:38 am CT, Preview report points 2 and 3): Presence and
    # Consistency are published, so the report does not call them provisional; the no-structure-test outcome is
    # said without paper wording or section numbers. Not used by the paper template (paper text unchanged).
    if cls == "A":
        rhead = ("On the newest models, Presence, Consistency and the four provisional parts are six separate "
                 "readings of a brand.")
    elif cls == "A_k":
        rhead = (f"On the newest models, the {kword} parts measured so far ({names(K)}) are separate readings of a "
                 f"brand" + (f"; {outside}." if outside else "."))
    elif cls == "U":
        if not panel_ok:
            ucause = "one of the three models was dropped under a rule set in advance, so the test was not run"
        elif k < 3:
            ucause = f"the test needs at least three parts, and only {names(K)} were included"
        else:
            ucause = "fewer than three of the included parts had a determined result"
        rhead = f"On the newest models, how the parts relate could not be determined: {ucause}."
    else:
        rhead = head
    val.word("REPORT_HEADLINE", rhead, ["results", "structure", "wording_class"],
             [n for n in val.vals if n.startswith("OVL_")])

    # ---------------- Ranking (W3: "retest pending" until v1.14's final gate exists) and the marginal legs
    val.word("R_GATE_SOURCE", "Stage 1 interim verdict" if r_pending else "final gate after its retest",
             ["gates", "v1.14"])
    legs_txt, report_review, review_nums = {}, [], []
    stab_bar = getattr(scorer().R, "STAB_CONF", None)
    for m in ("R", "Cov", "G"):
        parts, clauses = [], []
        legs_m = VV.component_legs(src, m)
        for leg in legs_m:
            name = leg["name"]
            label, said, kind = VV.leg_words(name)
            sym = "$\\rho$" if kind == "stab" else "$\\rho_w$"
            rs, ns, rr, raw = [], [], [], []
            for i, (cond, rho, n, prho, pn) in enumerate(leg["stats"]):
                if rho is None:
                    continue
                raw.append(abs(float(rho)))
                r = val.put(f"LEG_{m}_{name}_{i}_RHO", "components", prho[1:], VV.r3m)
                rr.append(val.put(f"LEGR_{m}_{name}_{i}_RHO", "components", prho[1:], VV.r3m)
                          + (f" with {cond}" if cond else ""))
                rs.append(r + (f" ({cond})" if cond else ""))
                if n is not None and len(legs_m) == 1:
                    nv = val.put(f"LEG_{m}_{name}_{i}_N", "components", pn[1:], VV.i0)
                    if nv not in ns:
                        ns.append(nv)
            t = (label + ": " if label else "") + esc(name)
            if rs:
                # n printed for a single leg; with two or three legs the sentence names the statistics only
                t += f", {sym} = {VV.joinand(rs)}" + (f", $n$ = {VV.joinand(ns)}" if ns and len(legs_m) == 1 else "")
            S_ = scorer()
            bar = (f"under the {VV.r2m(stab_bar)} stability bar" if (kind == "stab" and m == "R" and stab_bar)
                   else "between the two bars" if (kind == "sep" and raw and all(
                       S_.SEP_CONF < x < S_.SEP_FALS for x in raw)) else "")
            if bar and kind == "stab":
                t += f", {bar}"
            parts.append(t)
            if said:
                c = said
                if rr:
                    c += f" (rank correlation {VV.joinand(rr)}" + (f", {bar})" if bar else ")")
                clauses.append(c)
        legs_txt[m] = "; ".join(parts) if parts else "the marginal leg is not named in the component files read"
        val.word({"R": "R_LEGS", "Cov": "COV_LEGS", "G": "G_LEGS"}[m], legs_txt[m],
                 ["components", m], [n for n in val.vals if n.startswith(f"LEG_{m}_")])
        if states[m] == "MARGINAL":
            report_review.append(f"{VV.NAME[m]} is under review: " + (
                f"in its own study its scores {VV.joinand(clauses)}." if clauses else
                "its own study's gate was MARGINAL."))
            review_nums += [n for n in val.vals if n.startswith(f"LEGR_{m}_")]
    if states["S"] == "MARGINAL":
        report_review.append("Sentiment is under review: its own study's primary tests read as MARGINAL.")
    flags["UNDER_REVIEW"] = bool(report_review)
    val.word("REPORT_UNDER_REVIEW", " ".join(report_review), ["components"], review_nums)
    for m, var in (("R", "R_UND_CAUSE"), ("Cov", "COV_UND_CAUSE"), ("G", "G_UND_CAUSE")):
        und = []
        for leg in VV.component_legs(src, m, ("UNDETERMINED",)):
            ns = [str(s[2]) for s in leg["stats"] if s[2] is not None]
            why = ((src["components"].get({"R": "v1.14", "Cov": "v1.12", "G": "v1.13"}[m]) or {}).get("reasons")
                   or {}).get(leg["name"])
            und.append(esc(leg["name"]) + (f" ($n$ = {VV.joinand(ns)})" if ns else "")
                       + (f": {esc(why)}" if isinstance(why, str) else ""))
        val.word(var, ("its own record gives UNDETERMINED for " + "; ".join(und)) if und else
                 "the cause is not named in the component files read", ["components", m])
    v111u = [h for h, v in (G.get("v1.11_H1_H5") or {}).items() if v == "UNDETERMINED"]
    val.word("S_UND_CAUSE", ("v1.11 gives UNDETERMINED for " + VV.joinand(esc(h) for h in v111u)) if v111u else
             "the cause is not named in the files read", ["gates", "v1.11_H1_H5"])
    rp = " (retest pending)" if r_pending else ""
    rank_abs = {"PASS": "Ranking is included as provisional after its final gate.",
                "PASS_RETEST_PENDING": "Ranking is included as provisional, retest pending.",
                "MARGINAL": f"Ranking{rp} is under review: its {val.vals['R_GATE_SOURCE']} was MARGINAL, so it is "
                            f"reported apart from the included parts and counts in no verdict.",
                "FAIL": f"Ranking{rp} did not pass its {val.vals['R_GATE_SOURCE']} and is not in the profile.",
                "UNDETERMINED": f"Ranking's {val.vals['R_GATE_SOURCE']} was UNDETERMINED{rp}; it is not in the profile.",
                "NOT_RUN": ""}[states["R"]]
    if rank_abs:  # Preview call 3 (Pablo, Wed 2026-11-25, 7:15 am CT): analysed as locked, described within Presence
        rank_abs += " The published score reports Ranking as part of Presence (v1.16)."
    val.word("RANK_ABSTRACT", rank_abs, ["results", "gate_states", "R"])
    rank_disc = {"PASS": "Ranking enters with its final gate; its place in the structure is as tested above.",
                 "PASS_RETEST_PENDING": "Every Ranking result above is provisional, retest pending: v1.14's final gate "
                                        "needs the $t_5$ retest, and a different final gate is entered by dated addendum.",
                 "MARGINAL": f"Ranking's place is open{rp}: its {val.vals['R_GATE_SOURCE']} was MARGINAL ({legs_txt['R']}). "
                             f"It stands outside every structure verdict here, and its correlations with the included "
                             f"parts are descriptive only."
                             + (" Whether it joins the profile is decided by v1.14's final gate after its retest, entered "
                                "by dated addendum." if r_pending else ""),
                 "FAIL": f"Ranking{rp} did not pass its {val.vals['R_GATE_SOURCE']}; it is reported as a negative result "
                         f"in its own paper and is outside the profile.",
                 "UNDETERMINED": f"Ranking's {val.vals['R_GATE_SOURCE']} was UNDETERMINED{rp}; the structure question "
                                 f"for Ranking stays open.",
                 "NOT_RUN": ""}[states["R"]]
    val.word("RANK_DISCUSSION", rank_disc, ["results", "gate_states", "R"],
             [n for n in val.vals if n.startswith("LEG_R_")] if states["R"] == "MARGINAL" else [])
    val.word("R_RETEST", rp, ["gates", "v1.14", "GATE"])
    # Fable review, Dec 3: a MARGINAL Grounding names its UNDETERMINED gate legs too
    gu = [esc(leg["name"]) for leg in VV.component_legs(src, "G", ("UNDETERMINED",))] if states["G"] == "MARGINAL" else []
    val.word("G_UND_NOTE", (f"; its {VV.joinand(gu)} leg{'s were' if len(gu) > 1 else ' was'} UNDETERMINED") if gu else "",
             ["components", "G"])
    # Fable review, Dec 3: the COI-flagged unit's rated parts in K (SA equals the primary when it is rated on P only)
    drow = next((r for r in src["profile"]["rows"] if (r.get("substrate"), r.get("brand")) == ("v0.19", "Denon")), None)
    if drow is not None:
        rated = [m for m in K if str(drow.get(f"{m}_rated")) == "1"]
        sa = (" In this Preview Denon is rated on Presence alone, so it enters no structure test and SA equals the "
              "primary analysis." if rated == ["P"] else f" In this Preview Denon is rated on {names(rated)}.")
    else:
        sa = ""
    val.word("SA_NOTE", sa, ["profile", "v0.19|Denon"])
    gw = G.get("v1.14") or {}
    val.word("R_GATE_SOURCE_WORD", f"{val.vals['R_GATE_SOURCE']} {gw.get('GATE') or gw.get('STAGE1_VERDICT')}{rp}",
             ["gates", "v1.14"])
    for m, nm in (("P", "BRIDGE_P"), ("C", "BRIDGE_C")):
        val.word(nm, f"is labelled “{V['labels'][m]['bridge']}”", ["results", "labels", m, "bridge"])

    # ---------------- 3.1 checks
    mj = V["MQ_Join"]
    n112 = val.put("JOIN_N", "results", ["MQ_Join", "expected_units"], VV.i0)
    par = V["MQ_Parity_comparators"]
    if par.get("passes"):
        pn = val.put("PARITY_N", "results", ["MQ_Parity_comparators", "units_compared"], VV.i0)
        ptxt = (f"Presence and Consistency recomputed from v0.42's files with v1.14's locked function equalled v1.14's "
                f"values on all {pn} units it lists (MQ\\_Parity)")
    else:
        ptxt = "MQ\\_Parity on Presence and Consistency was not applicable (no v1.14 Stage 1 output)"
    lock = V["MQ_Lock"]
    ltxt = ("the lock record (tag, anchor and every locked file) was verified (MQ\\_Lock)" if lock.get("ok") is True
            else "MQ\\_Lock was not checked (synthetic test run)")
    val.word("MQ_SENTENCE", f"Every unit table carried the same {n112} unit keys one to one (MQ\\_Join). {ptxt}. Every "
             f"hash record that chains the components' files agreed, and {ltxt}.", ["results", "MQ_Join"],
             ["JOIN_N", "PARITY_N"])
    mb = V["MQ_Blind"]
    if mb.get("ok") is True:
        bt = "Every $t_4$-based input was committed after the pre-registration tag (MQ\\_Blind)."
    elif mb.get("ok") is False:
        bt = (f"Some $t_4$-based inputs were committed before the pre-registration tag ({esc(VV.joinand(mb.get('late_inputs') or []))}); "
              f"the Preview's own tests on them are labelled exploratory (MQ\\_Blind).")
    else:
        bt = "MQ\\_Blind was not checked (the tag is not in the repository read)."
    val.word("BLIND_SENTENCE", bt, ["results", "MQ_Blind"])
    val.word("DROPPED", esc(", ".join(V["MQ_Panel"].get("dropped_S0") or [])), ["results", "MQ_Panel"])

    # ---------------- gate table
    v111 = G.get("v1.11_H1_H5") or {}
    src_word = {"R": (f"v1.14 {gw.get('GATE') and 'final gate ' + gw['GATE'] or 'Stage 1 ' + str(gw.get('STAGE1_VERDICT'))}"
                      if (gw.get("GATE") or gw.get("STAGE1_VERDICT")) else "no output"),
                "S": ("v1.11 H1–H5: " + ", ".join(str(v111.get(h, "--")) for h in
                                                    ("H1_Judge_Agreement", "H2_Sep_Presence", "H3_Sep_Consistency",
                                                     "H4_Stability_Short", "H5_Sep_Ranking"))
                      + ("; $S_{t_4}$ scored" if G.get("S_t4") else "; no $S_{t_4}$")) if v111 else "no output",
                "Cov": f"v1.12 gate {G.get('v1.12_GATE')}" if G.get("v1.12_GATE") else "no output",
                "G": f"v1.13 gate {G.get('v1.13_GATE')}" if G.get("v1.13_GATE") else "no output"}
    rows = [["Presence", "AIAS 1.0 (published)", "always included", V["labels"]["P"]["label"], "yes"],
            ["Consistency", "AIAS 2.0", "always included", V["labels"]["C"]["label"], "yes"]]
    for m in ("R", "S", "Cov", "G"):
        lab = V["labels"][m]
        shown = "yes" if lab.get("shown_in_profile") else ("under review" if lab.get("band") else "no")
        rows.append([VV.NAME[m], src_word[m], VV.STATE_WORD[states[m]], lab.get("label") or "none", shown])
    val.table("TABLE_GATES", md_table(["Part", "Its own gate", "State read", "Label", "In profile"], rows,
                                      ["l", "l", "l", "l", "l"]), [])

    # ---------------- structure tables
    if struct:
        cl = Cells(val)
        rows = []
        for key, t in st["S_tests"].items():
            a, b = t["pair"]
            pk = ["structure", "S_tests", key]
            srcw = esc(t.get("source", "Preview")) + (" (exploratory)" if t.get("label") else "")
            rows.append([f"{VV.NAME[a]} × {VV.NAME[b]}", cl.f("results", pk + ["rho"], VV.sr3),
                         f"{cl.f('results', pk + ['ci90', 0], VV.sr3)}, {cl.f('results', pk + ['ci90', 1], VV.sr3)}",
                         cl.f("results", pk + ["n"], VV.i0), cl.f("results", pk + ["categories"], VV.i0),
                         cl.f("results", pk + ["p_perm"], VV.p4), t["verdict"], srcw])
        val.table("TABLE_S", md_table(["Pair", "$\\rho_w$", "90% interval", "$n$", "Cat.", "$p$", "Verdict", "Source"],
                                      rows, ["l", "r", "r", "r", "r", "r", "l", "l"]), cl.cells)
        cl = Cells(val)
        rows = []
        for x, t in st["I_tests"].items():
            pk = ["structure", "I_tests", x]
            rows.append([VV.NAME[x], names(t.get("predecessors") or []), cl.f("results", pk + ["n"], VV.i0),
                         cl.f("results", pk + ["R2"], VV.r3m), cl.f("results", pk + ["R_adj"], VV.r3m),
                         cl.f("results", pk + ["p_perm"], VV.p4), t["verdict"] + (" (exploratory)" if t.get("label") else "")])
        val.table("TABLE_I", md_table(["Part", "Earlier members", "$n$", "$R^2$", "$R_{\\text{adj}}$", "$p$", "Verdict"],
                                      rows, ["l", "l", "r", "r", "r", "r", "l"]), cl.cells)
        val.table("TABLE_STATUS", md_table(["Member", "Status"], [[VV.NAME[m], st["status"][m] + (" (anchor)" if m == "P" else "")]
                                                                 for m in K], ["l", "l"]), [])
        val.word("STATUS_SENTENCE", "Status of the members of $K$ (§6.4): " + "; ".join(
            f"{VV.NAME[m]} {st['status'][m]}" for m in K) + ".", ["results", "structure", "status"])
        cl = Cells(val)
        rows = []
        for key, t in (st.get("descriptive_marginal_pairs") or {}).items():
            a, b = t["pair"]
            pk = ["structure", "descriptive_marginal_pairs", key]
            rows.append([f"{VV.NAME[a]} × {VV.NAME[b]}", cl.f("results", pk + ["rho"], VV.sr3),
                         cl.f("results", pk + ["n"], VV.i0), cl.f("results", pk + ["categories"], VV.i0),
                         BAND_WORD[t["verdict"]]])
        val.table("TABLE_MARGINAL", md_table(["Pair", "$\\rho_w$", "$n$", "Cat.", "$\\lvert\\rho_w\\rvert$ (no verdict)"], rows,
                                             ["l", "r", "r", "r", "l"]), cl.cells)
        # Presence x Ranking (descriptive) and v1.14's own leg H1_Sep_Presence: say they are the same statistic only
        # when the recomputation equals v1.14's value on the same number of units (checked here)
        pr = (st.get("descriptive_marginal_pairs") or {}).get("PxR")
        h1 = (src["components"].get("v1.14") or {}).get("H1_Sep_Presence") or {}
        if states["R"] == "MARGINAL" and pr and pr.get("rho") is not None and h1.get("rho") is not None:
            flags["R_LEG_NOTE"] = True
            a = val.put("RLN_PREVIEW_RHO", "results", ["structure", "descriptive_marginal_pairs", "PxR", "rho"], VV.r3m)
            b = val.put("RLN_V114_RHO", "components", ["v1.14", "H1_Sep_Presence", "rho"], VV.r3m)
            bn = val.put("RLN_V114_N", "components", ["v1.14", "H1_Sep_Presence", "n"], VV.i0)
            same = abs(float(pr["rho"]) - float(h1["rho"])) <= scorer().PARITY_TOL and pr.get("n") == h1.get("n")
            if same:
                txt = (f"The Presence × Ranking row is the same statistic as Ranking's own leg H1\\_Sep\\_Presence in "
                       f"§3.2: the Preview's recomputation equals v1.14's value ($\\rho_w$ = {b}, $n$ = {bn}).")
            else:
                if not synthetic:
                    print(f"[fill aias6] NOTE: Presence x Ranking ({pr['rho']}, n={pr.get('n')}) differs from v1.14 "
                          f"H1_Sep_Presence ({h1['rho']}, n={h1.get('n')})", file=sys.stderr)
                txt = (f"The Presence × Ranking row ($\\rho_w$ = {a}) is the Preview's own computation on the units "
                       f"rated on both. Ranking's own leg H1\\_Sep\\_Presence in §3.2 ($\\rho_w$ = {b}, $n$ = {bn}) is "
                       f"v1.14's value on its own unit set, and the two differ.")
            val.word("R_LEG_NOTE_SENTENCE", txt, ["results", "structure", "descriptive_marginal_pairs", "PxR"],
                     ["RLN_PREVIEW_RHO", "RLN_V114_RHO", "RLN_V114_N"])
        cc = st.get("composite_check") or {}
        if cc:
            P = ["structure", "composite_check"]
            r = put_or(val, "CC_RHO", "results", P + ["rho_A_P"], VV.r3m)
            da = put_or(val, "CC_DA", "results", P + ["K3_dA"], VV.f1m)
            dp = put_or(val, "CC_DP5", "results", P + ["K3_dP_plus_5"], VV.f1m)
            fn = val.put("CC_FLOOR_N", "results", P + ["floor_set", "n"], VV.i0)
            fr = put_or(val, "CC_FLOOR_RHO", "results", P + ["floor_set", "rho_A_P"], VV.r3m)
            yes = lambda b: "passes" if b else "does not pass"  # noqa: E731
            allp = cc.get("K1_passes") and cc.get("K2_passes") and cc.get("K3_passes")
            val.word("COMPOSITE_SENTENCE",
                     f"Descriptively, the equal-weight mean $A_K$ of each brand's rated parts in $K$ would "
                     f"{'pass' if allp else 'not pass'} v1.9's constraints. K1 (separation) {yes(cc.get('K1_passes'))}; "
                     f"K2 (adds information) {yes(cc.get('K2_passes'))}, with $\\rho_w(A_K, P)$ = {r}; K3 (no windfall) "
                     f"{yes(cc.get('K3_passes'))}, with a difference of {da} points for barely named brands against "
                     f"{dp} allowed. On the {fn} units of the complete-profile set, $\\rho_w(A_K, P)$ = {fr}. Nothing is "
                     f"adopted (§7).", ["results"] + P, ["CC_RHO", "CC_DA", "CC_DP5", "CC_FLOOR_N", "CC_FLOOR_RHO"])
        else:
            val.word("COMPOSITE_SENTENCE", "The composite check was not computed.", ["results", "structure"])
        d3 = V["descriptives"]["D3_dimensions"]
        if "participation_ratio" in d3:
            pr = val.put("D3_PR", "results", ["descriptives", "D3_dimensions", "participation_ratio"], VV.r2m)
            na = val.put("D3_NA", "results", ["descriptives", "D3_dimensions", "parallel_analysis", "n_above_null_p95"], VV.i0)
            nu = val.put("D3_N", "results", ["descriptives", "D3_dimensions", "n_U_K"], VV.i0)
            D3 = ["descriptives", "D3_dimensions"]
            eig = [val.put(f"D3_EIG_{i}", "results", D3 + ["eigenvalues", i], VV.r2m)
                   for i in range(len(d3.get("eigenvalues") or []))]
            p95 = [val.put(f"D3_P95_{i}", "results", D3 + ["parallel_analysis", "null_p95", i], VV.r2m)
                   for i in range(len((d3.get("parallel_analysis") or {}).get("null_p95") or []))]
            nav = int(d3["parallel_analysis"]["n_above_null_p95"])
            chance = ("No shared factor stood out above chance." if nav == 0 else
                      f"{VV.NUMWORD.get(nav, str(nav)).capitalize()} of them stood above chance.")
            val.word("D3_SENTENCE", f"On the {nu} units of the complete-profile set, the effective number of dimensions "
                     f"of the included parts' rank correlations was {pr} of {kword} (D3). The eigenvalues were "
                     f"{VV.joinand(eig)}. The 95th percentiles of the within-category permutation null were "
                     f"{VV.joinand(p95)}, and {'none' if nav == 0 else VV.NUMWORD.get(nav, na)} of the eigenvalues "
                     f"{'was' if nav <= 1 else 'were'} above them. {chance}",
                     ["results", "descriptives", "D3_dimensions"],
                     ["D3_PR", "D3_NA", "D3_N"] + [n for n in val.vals if n.startswith(("D3_EIG_", "D3_P95_"))])
        else:
            val.word("D3_SENTENCE", "The dimension analysis (D3) was below its floor.", ["results", "descriptives", "D3_dimensions"])
        D9 = ["descriptives", "D9_coverage", "U_K_against_all", "P"]
        un = val.put("UK_N", "results", ["structure", "U_K", "n"], VV.i0)
        um = put_or(val, "UK_P_MED", "results", D9 + ["U_K", "median"], VV.f1m)
        am = put_or(val, "ALL_P_MED", "results", D9 + ["all", "median"], VV.f1m)
        try:
            leans = float(VV.jget(V, D9 + ["U_K", "median"])) > float(VV.jget(V, D9 + ["all", "median"]))
        except (VV.Missing, TypeError, ValueError):
            leans = None
        flags["UK_LEANS"] = bool(leans)
        if leans:
            ukt = (f"Their median Presence was {um}, against {am} over all {n112} units: the set leans to well-named "
                   f"brands, which sensitivity SD examines (D9).")
            lean_d = (f"so the brands that carry a full profile lean to well-named brands (median Presence {um} against "
                      f"{am}). The correlations with Presence are therefore computed on a restricted range; sensitivity "
                      f"SD (§3.9) shows the effect.")
            lean_l = ("Every rating floor requires a brand to be named, so the complete-profile set leans to "
                      "well-named brands and correlations with Presence are computed on a restricted Presence range.")
        elif leans is False:
            ukt = (f"Their median Presence was {um}, against {am} over all {n112} units, so on these data the set does "
                   f"not lean to well-named brands; sensitivity SD shows what the restriction does (D9).")
            lean_d = (f"yet on these data the brands that carry a full profile do not lean to well-named brands (median "
                      f"Presence {um} against {am}). Sensitivity SD (§3.9) shows what the restriction does.")
            lean_l = ("Every rating floor requires a brand to be named. On these data the complete-profile set does "
                      "not lean to well-named brands (§3.8); on other data the same rule could make it lean.")
        else:
            ukt = "The median Presence of the set could not be compared with that of all units (D9)."
            lean_d = lean_l = None
        val.word("UK_SENTENCE", f"{un} units carry every part of $K$ (the complete-profile set). " + ukt,
                 ["results"] + D9, ["UK_N", "UK_P_MED", "ALL_P_MED", "JOIN_N"])
        if lean_d:
            val.word("LEAN_DISCUSSION", lean_d, ["results"] + D9, ["UK_P_MED", "ALL_P_MED"])
            val.word("LEAN_LIMIT", lean_l, ["results"] + D9)
        val.word("D4_SENTENCE", "The per-unit profile is the deposited `profile_aias_6_0_preview.csv` (D4): every "
                 "part with its rated flag and its label, so a part under review carries that label there. The "
                 "complete-profile set is listed by category in the appendix.", ["results", "descriptives",
                                                                               "D4_profile_table"])
        # D2 on pairwise-complete sets and on the complete-profile set; D7 the search-on profile (appendix)
        D2 = ["descriptives", "D2_rho_matrix"]
        cl = Cells(val)
        rows = []
        for key, t in (VV.jget(V, D2 + ["pairwise_complete"]) or {}).items():
            a, b = key.split("x")
            rows.append([f"{VV.NAME[a]} × {VV.NAME[b]}", cl.f("results", D2 + ["pairwise_complete", key, "rho"], VV.sr3),
                         cl.f("results", D2 + ["pairwise_complete", key, "n"], VV.i0),
                         cl.f("results", D2 + ["on_U_K", key, "rho"], VV.sr3),
                         cl.f("results", D2 + ["on_U_K", key, "n"], VV.i0)])
        val.table("TABLE_D2", md_table(["Pair", "$\\rho_w$, pairwise-complete", "$n$", "$\\rho_w$, complete-profile set",
                                        "$n$"], rows), cl.cells)
        D7 = ["descriptives", "D7_search_on_profile", "matrix"]
        s1n = {"P": "$P_{S1}$", "C": "$C^*_{S1}$", "R": "$R^*_{S1}$", "G": "$G^*$"}
        cl = Cells(val)
        rows = []
        for key, t in (VV.jget(V, D7) if VV.has(V, D7) else {}).items():
            a, b = key.split("x")
            rows.append([f"{s1n.get(a, a)} × {s1n.get(b, b)}", cl.f("results", D7 + [key, "rho"], VV.sr3),
                         f"{cl.f('results', D7 + [key, 'ci90', 0], VV.sr3)}, {cl.f('results', D7 + [key, 'ci90', 1], VV.sr3)}",
                         cl.f("results", D7 + [key, "n"], VV.i0), cl.f("results", D7 + [key, "categories"], VV.i0)])
        val.table("TABLE_D7", md_table(["Pair", "$\\rho_w$", "90% interval", "$n$", "Cat."], rows), cl.cells)
        val.word("D7_SENTENCE", "The rank correlations among the search-on variants (D7) and the full matrix on the "
                 "complete-profile set (D2) are in the appendix.", ["results", "descriptives"])
        uk = VV.jget(V, ["descriptives", "D9_coverage", "U_K"]) if VV.has(V, ["descriptives", "D9_coverage", "U_K"]) else {}
        # v0.23 records its brands by registry code (S02, ...): say so (Fable review, Dec 3)
        coded = lambda bs: bool(bs) and all(re.fullmatch(r"S\d\d", b) for b in bs)  # noqa: E731
        val.word("UK_LIST", "**The complete-profile set by category (D9, §8; provisional).** " + "; ".join(
            f"{VV.CAT.get(c, c)} ({len(bs)}{', v0.23 registry codes' if coded(bs) else ''}): {esc(', '.join(bs))}"
            for c, bs in uk.items() if bs) + ".",
            ["results", "descriptives", "D9_coverage", "U_K"])
        wide, wn = [], []
        for key, t in st["S_tests"].items():
            ci = t.get("ci90") or [None, None]
            if (t.get("verdict") == "CONFIRMED" and ci[0] is not None and ci[1] is not None
                    and (ci[0] < -S_SEP_CONF() or ci[1] > S_SEP_CONF())):
                a, b = t["pair"]
                lo = val.put(f"CIW_{key}_LO", "results", ["structure", "S_tests", key, "ci90", 0], VV.sr3)
                hi = val.put(f"CIW_{key}_HI", "results", ["structure", "S_tests", key, "ci90", 1], VV.sr3)
                wn.append(val.put(f"CIW_{key}_N", "results", ["structure", "S_tests", key, "n"], VV.i0))
                wide.append(f"{VV.NAME[a]} × {VV.NAME[b]} ({lo} to {hi})")
        if wide:
            flags["CI_WIDE"] = True
            one = len(wide) == 1
            val.word("CI_LIMIT", f"The 90% interval{'' if one else 's'} of {VV.joinand(wide)} reach{'es' if one else ''} "
                     f"past {VV.r2(S_SEP_CONF())}, so {'that' if one else 'those'} CONFIRMED verdict{'' if one else 's'} "
                     f"rest{'s' if one else ''} on the point estimate{'' if one else 's'} at $n$ = {VV.joinand(wn)}.",
                     ["results", "structure", "S_tests"], [n for n in val.vals if n.startswith("CIW_")])
        # section 4.2 FAIL row: the failed part's correlations with the members of K, descriptive, in an appendix
        # table. The scorer prints none (its descriptive rows cover the MARGINAL row only), so they are computed here
        # with the locked scorer's own s_test (no permutation, no bootstrap: as its descriptive rows) on the
        # deposited per-unit profile.
        fails = [m for m in ("R", "S", "Cov", "G") if states[m] == "FAIL"]
        rows = []
        if fails:
            S_ = scorer()
            sc = {}
            for row in src["profile"]["rows"]:
                sc[(row["substrate"], row["brand"])] = {
                    m: (float(row[m]) if str(row.get(f"{m}_rated")) == "1" and row.get(m) not in ("", None) else None)
                    for m in VV.ORDER}
            for m in fails:
                for kmem in K:
                    tt = S_.s_test(sc, kmem, m, 0, False)
                    a, b = tt["pair"]
                    ok = math.isfinite(tt["rho"])
                    rows.append([f"{VV.NAME[a]} × {VV.NAME[b]}", VV.sr3(tt["rho"]) if ok else "--", VV.i0(tt["n"]),
                                 VV.i0(tt["categories"]), BAND_WORD[tt["verdict"]]])
        val.table("TABLE_FAIL", md_table(["Pair", "$\\rho_w$", "$n$", "Cat.", "$\\lvert\\rho_w\\rvert$ (no verdict)"], rows,
                                         ["l", "r", "r", "r", "l"]), [])
        val.prov["TABLE_FAIL"]["computed"] = ("score_aias_6_0_preview.s_test(n_perm=0, boot=False) on "
                                              "profile_aias_6_0_preview.csv (section 4.2 FAIL row)")
        sens = V["sensitivities"]
        ch = sens.get("verdict_changes") or []
        hs_ch = [c for c in ch if c["test"] in ("H_Structure", "H_PC_N3")]
        # one short sentence per change (a list of changes in one sentence ran past 45 words with six parts)
        val.word("SENS_SENTENCE", ("No sensitivity analysis changed H\\_Structure or H\\_PC\\_N3." if not hs_ch else
                                   "Under the sensitivity analyses H\\_Structure or H\\_PC\\_N3 changed as follows; the "
                                   "changes are listed beside the verdicts (§3.5), and the primary verdicts stand. "
                                   + " ".join(f"{sens_label(c['sensitivity'])}: {esc(c['test'])} {c['primary']} "
                                              f"$\\rightarrow$ {c['under_sensitivity']}." for c in hs_ch))
                 + (" Single pairs or statuses changed as well. " + " ".join(
                     f"{sens_label(c['sensitivity'])}: {sens_test(c['test'])} {c['primary']} $\\rightarrow$ "
                     f"{c['under_sensitivity']}." for c in ch if c not in hs_ch) if len(ch) > len(hs_ch) else ""),
                 ["results", "sensitivities", "verdict_changes"])
        # section 10: every verdict change is listed beside the verdict (3.5), in plain words, for the paper and report
        beside, plain, sc_groups = [], [], {}
        for c in hs_ch:
            sk = c["sensitivity"]
            sv = sens.get(sk) or (sens.get("SC_leave_one_category_out") or {}).get(sk.replace("SC without ", ""), {})
            det = []
            for key, pair in (sv.get("S_tests") or {}).items():
                if pair[1] != "CONFIRMED":
                    a, b = key.split("x")
                    pth = (["sensitivities", sk, "S_tests", key, 0] if sk in sens else
                           ["sensitivities", "SC_leave_one_category_out", sk.replace("SC without ", ""), "S_tests", key, 0])
                    rv = val.put(f"SB_{sk}_{key}".replace(" ", "_"), "results", pth, VV.r3m)
                    det.append(f"{VV.NAME[a]} × {VV.NAME[b]}, $\\rho_w$ = {rv}")
            for m, s in (sv.get("status") or {}).items():
                if s != st["status"].get(m):
                    det.append(f"{VV.NAME[m]} would be {s}")
            what = "H\\_Structure" if c["test"] == "H_Structure" else "H\\_PC\\_N3"
            if sk.startswith("SC without "):       # leave-one-category-out: one sentence for every category
                cat = VV.CAT.get(sk.replace("SC without ", ""), esc(sk))
                sc_groups.setdefault((what, c["under_sensitivity"]), []).append((cat, det))
            else:
                beside.append(f"With {SENS_WORDS.get(sens_code(sk), esc(sk))} (sensitivity {sens_label(sk)}) {what} "
                              f"would be {c['under_sensitivity']}" + (": " + "; ".join(det) if det else "") + ".")
            p = (f"With {SENS_PLAIN.get(sens_code(sk), 'a sensitivity analysis')} the "
                 + ("result" if c["test"] == "H_Structure" else "Presence and Consistency test")
                 + f" would be {c['under_sensitivity']}.")
            if p not in plain:
                plain.append(p)
        for (what, under), cats in sc_groups.items():
            beside.append(f"With one category left out (sensitivity SC) {what} would be {under} without "
                          f"{VV.joinand(c_ for c_, _ in cats)}." + "".join(
                              f" Without {c_}: {'; '.join(d_)}." for c_, d_ in cats if d_))
        flags["SENS_HS_CHANGE"] = bool(beside)
        val.word("SENS_BESIDE", " ".join(beside) + (" The primary result stands." if beside else ""),
                 ["results", "sensitivities", "verdict_changes"], [n for n in val.vals if n.startswith("SB_")])
        val.word("REPORT_SENS", " ".join(plain) + (" The primary result stands." if plain else ""),
                 ["results", "sensitivities", "verdict_changes"])
        rows = []
        loo = sens.get("SC_leave_one_category_out") or {}
        sd = sens.get("SD_S_tests_on_U_K") or {}
        for key in SENS_ORDER:
            nm = SENS_ROW[key]
            s = sens.get(key) or {}
            if key == "SC_leave_one_category_out":
                hsv = sorted({v["H_Structure"] for v in loo.values()})
                pcv = sorted({str(v.get("H_PC_N3")) for v in loo.values()})
                rows.append([nm, (f"{hsv[0]} in all {VV.NUMWORD.get(len(loo), len(loo))}" if len(hsv) == 1 else
                                  "; ".join(f"{VV.CAT.get(c, c)} {v['H_Structure']}" for c, v in loo.items())),
                             (f"{pcv[0]} in all {VV.NUMWORD.get(len(loo), len(loo))}" if len(pcv) == 1 else
                              "; ".join(f"{VV.CAT.get(c, c)} {v.get('H_PC_N3')}" for c, v in loo.items())), ""])
            elif key == "SD_S_tests_on_U_K":
                pc = (sd.get("S_tests") or {}).get("PxC")
                rows.append([nm, "--", pc[2] if pc else "--", "S-tests only (next table)"])
            elif "H_Structure" in s:
                rows.append([nm, s["H_Structure"], str(s.get("H_PC_N3")), ""])
            elif key == "SG_Sentiment_legacy_panel" and s_fallback_pending:
                rows.append([nm, "--", "--", "pending: v1.11 issued no verdict file"])
            else:
                rows.append([nm, "--", "--", esc(s.get("status", "--"))])
        val.table("TABLE_SENS", md_table(["Sensitivity", "H\\_Structure", "H\\_PC\\_N3", "Note"], rows,
                                         ["l", "l", "l", "l"]), [])
        cl = Cells(val)
        rows = []
        for key, t in (sd.get("S_tests") or {}).items():
            a, b = key.split("x")
            rows.append([f"{VV.NAME[a]} × {VV.NAME[b]}", cl.f("results", ["structure", "S_tests", key, "rho"], VV.sr3),
                         cl.f("results", ["structure", "S_tests", key, "n"], VV.i0), st["S_tests"][key]["verdict"],
                         cl.f("results", ["sensitivities", "SD_S_tests_on_U_K", "S_tests", key, 0], VV.sr3),
                         cl.f("results", ["sensitivities", "SD_S_tests_on_U_K", "S_tests", key, 1], VV.i0), t[2]])
        val.table("TABLE_SD", md_table(["Pair", "$\\rho_w$", "$n$", "Verdict", "$\\rho_w$, SD", "$n$, SD", "Under SD"], rows,
                                       ["l", "r", "r", "l", "r", "r", "l"]), cl.cells)
        np_, ni_ = len(st.get("S_tests") or {}), len(st.get("I_tests") or {})
        val.word("N_TESTS_HERE", f"here {VV.NUMWORD.get(np_, str(np_))} and {VV.NUMWORD.get(ni_, str(ni_))}",
                 ["results", "structure"])
    val.vals.setdefault("N_TESTS_HERE", "none was run here")
    if "LEAN_DISCUSSION" not in val.vals:
        val.word("LEAN_DISCUSSION", "so a full profile can lean to well-named brands, and correlations with Presence "
                 "would then be computed on a restricted range.", ["results", "structure"])
        val.word("LEAN_LIMIT", "Every rating floor requires a brand to be named, so a full profile can lean to "
                 "well-named brands.", ["results", "structure"])
    # ---------------- report-only sentences (same outcome, managerial register; not used by the paper template)
    rs = states["R"]
    rstate = {"PASS": "here it passed its own test and is in the structure test",
              "PASS_RETEST_PENDING": "here it passed its own first test and is in the structure test, retest pending",
              "MARGINAL": "here it is under review", "FAIL": "here it did not pass its own test",
              "UNDETERMINED": "here its own test could not be determined", "NOT_RUN": "here it is pending"}[rs]
    val.word("REPORT_RANK_INTRO", "Ranking is reported inside Presence in the published score. This preview was "
             "locked a day earlier, so it still reads Ranking as its own part, and " + rstate + ".",
             ["results", "gate_states", "R"])
    mq_ok = {"lock": (V.get("MQ_Lock") or {}).get("ok") is True,
             "parity": bool((V.get("MQ_Parity_comparators") or {}).get("passes", True)),
             "records": all(v is True for v in (V.get("cross_records") or {}).values() if isinstance(v, bool)),
             "join": bool(V.get("MQ_Join"))}
    blind = (V.get("MQ_Blind") or {}).get("ok")
    failed = [k for k, v in mq_ok.items() if not v]
    if not failed:
        ck = "All passed"
    elif failed == ["lock"] and synthetic:
        ck = "All passed except the lock check, which a synthetic test run skips"
    else:
        ck = "Not all passed: " + ", ".join(failed) + " (see the methodology log)"
    ck += ("; every score file was committed after the plan was locked" if blind is True else
           "; some score files were committed before the plan was locked, so tests on them are marked exploratory"
           if blind is False else "")
    val.word("REPORT_CHECKS", ck + ".", ["results", "MQ_Lock", "MQ_Join", "MQ_Parity_comparators", "cross_records",
                                          "MQ_Blind"])
    pk = [m for m in K if m not in ("P", "C")]
    val.word("REPORT_F05_NOTE", "Passing these checks is the minimum. A combined score also needs its own "
             "confirmation wave, and " + (f"{VV.NUMWORD[len(pk)]} of the averaged parts ({names(pk)}) "
                                          f"{'is' if len(pk) == 1 else 'are'} still provisional." if pk else
                                          "four parts are still provisional."), ["results", "K"])
    kk = len(K)
    if struct:            # Fable review, Dec 3: "all k included parts separate" when every member is DISTINCT
        all_d = all(st["status"].get(m) == "DISTINCT" for m in K)
        val.word("REPORT_SEP_PHRASE", f"all {VV.NUMWORD.get(kk, str(kk))} included parts separate" if all_d else
                 f"{VV.NUMWORD.get(st['H_Structure']['d'], str(st['H_Structure']['d']))} of "
                 f"{VV.NUMWORD.get(kk, str(kk))} parts separate or partly separate", ["results", "structure", "status"])
    val.word("REPORT_ALL_SEPARATE", f"All {VV.NUMWORD.get(kk, str(kk))} included parts are separate readings "
             "(Presence counted as the anchor).", ["results", "structure", "H_Structure"])
    # ---------------- bridge (descriptive; also without structure)
    B = ["descriptives", "D5_bridge"]
    br = put_or(val, "BR_P_RHO", "results", B + ["rho_P", "rho"], VV.r3m)
    bn = val.put("BR_P_N", "results", B + ["rho_P", "n"], VV.i0)
    sh = put_or(val, "BR_SHIFT", "results", B + ["P_level_shift", "mean_t4_minus_t3"], VV.sf1)
    lo = put_or(val, "BR_SHIFT_LO", "results", B + ["P_level_shift", "ci90", 0], VV.sf1)
    hi = put_or(val, "BR_SHIFT_HI", "results", B + ["P_level_shift", "ci90", 1], VV.sf1)
    bc = put_or(val, "BR_C_RHO", "results", B + ["rho_C_star", "rho"], VV.r3m)
    bcn = val.put("BR_C_N", "results", B + ["rho_C_star", "n"], VV.i0)
    fl = "; below the floor, descriptive" if V["descriptives"]["D5_bridge"]["rho_C_star"].get("below_n_floor") else ""
    dis = []
    for m, key, bt in (("P", "rho_P", "on $\\hat\\pi$"), ("C", "rho_C_star", "on $\\varphi$")):
        d5 = V["descriptives"]["D5_bridge"].get(key) or {}
        lab = V["labels"][m]["bridge"]
        if d5.get("below_n_floor") or d5.get("rho") is None or not math.isfinite(float(d5["rho"])):
            continue
        rv = float(d5["rho"])
        S_ = scorer()      # the programme's bands (section 2), read as continuity: >= upper continues, < lower does not
        d5_band = "CONFIRMED" if rv >= S_.SEP_FALS else "MARGINAL" if rv >= S_.SEP_CONF else "FALSIFIED"
        lab_band = {v: k for k, v in scorer().BRIDGE.items()}.get(lab)
        if lab_band in ("CONFIRMED", "MARGINAL", "FALSIFIED") and lab_band != d5_band:
            dis.append(f"{VV.NAME[m]}'s label (“{lab}”) comes from v0.42's confirmatory bridge test {bt}; the "
                       f"score-level rank correlation here points the other way, and the pre-registered label stands.")
    val.word("BRIDGE_SENTENCE", f"Against the AIAS 2.0 legacy profile ($t_3$, six-model panel), the within-category "
             f"rank correlation of Presence was {br} ({bn} units), with a mean level shift of {sh} points (90% interval "
             f"{lo} to {hi}). For $C^*$ it was {bc} ({bcn} units{fl}), without a level comparison (D5)."
             + (" " + " ".join(dis) if dis else ""),
             ["results"] + B, ["BR_P_RHO", "BR_P_N", "BR_SHIFT", "BR_SHIFT_LO", "BR_SHIFT_HI", "BR_C_RHO", "BR_C_N"])
    # D6: retests where t5 allows (printed in every outcome)
    D6 = V["descriptives"].get("D6_retest") or {}
    d6 = []
    rec = (D6.get("R") or {}).get("record")
    if rec:
        rr = put_or(val, "D6_R_RHO", "results", ["descriptives", "D6_retest", "R", "record", "rho"], VV.r3m)
        rn = put_or(val, "D6_R_N", "results", ["descriptives", "D6_retest", "R", "record", "n"], VV.i0)
        d6.append(f"Ranking, v1.14's H3\\_Retest\\_Reliability as issued ($\\rho$ = {rr}, $n$ = {rn}, "
                  f"{rec.get('verdict')})")
    else:
        d6.append("Ranking, none (no v1.14 Stage 2 output)")
    none_t5 = []
    for m in ("P", "C", "G"):
        e = D6.get(m) or {}
        if e.get("rho") is not None:
            rv = put_or(val, f"D6_{m}_RHO", "results", ["descriptives", "D6_retest", m, "rho"], VV.r3m)
            d6.append(f"{VV.NAME[m]}, $\\rho_w$ = {rv} ({e.get('band')})")
        else:
            none_t5.append(VV.NAME[m])
    if none_t5:
        d6.append(f"{VV.joinand(none_t5)}, none ($t_5$ values not supplied, §11.3)")
    d6.append("Coverage and Sentiment, none by design")
    val.word("D6_SENTENCE", "Retests from $t_4$ to $t_5$ (D6): " + "; ".join(d6) + ".",
             ["results", "descriptives", "D6_retest"], [n for n in val.vals if n.startswith("D6_")])
    # ---------------- appendix
    cl = Cells(val)
    rows = []
    for m in VV.ORDER:
        pk = ["descriptives", "D1_distributions", m, "all"]
        d = VV.jget(V, pk)
        if not d.get("n_rated"):
            rows.append([VV.NAME[m], "0", "--", "--", "--"])
            continue
        rows.append([VV.NAME[m], cl.f("results", pk + ["n_rated"], VV.i0), cl.f("results", pk + ["median"], VV.f1m),
                     f"{cl.f('results', pk + ['q25'], VV.f1m)} to {cl.f('results', pk + ['q75'], VV.f1m)}",
                     f"{cl.f('results', pk + ['min'], VV.f1m)} to {cl.f('results', pk + ['max'], VV.f1m)}"])
    val.table("TABLE_D1", md_table(["Part", "Rated", "Median", "IQR", "Range"], rows), cl.cells)
    rpu = V["descriptives"]["D9_coverage"]["rated_parts_per_unit"]["K"]
    cl = Cells(val)
    rows = []
    for c in VV.SUBS:
        if c not in rpu:
            continue
        rows.append([VV.CAT[c]] + [cl.f("results", ["descriptives", "D9_coverage", "rated_parts_per_unit", "K", c, str(j)],
                                        VV.i0, missing="0") for j in range(len(K) + 1)])
    val.table("TABLE_D9", md_table(["Category"] + [str(j) for j in range(len(K) + 1)], rows), cl.cells)
    return val, cases, flags


# =========================================================================== checks and main
def deviations_path():
    o = os.environ.get(DEVIATIONS_ENV)
    return Path(o) if o else DEVIATIONS


def deviations_text(path=None):
    """(sentence, basis, info): the clarifications before the lock, the numbered entries after it (`## Entry N`,
    N >= 1, as Entry 0 is written), and which entry records the Sentiment departure (its heading names Sentiment's
    legacy-panel reading)."""
    rel = "osf/aias_6_0_preview/anchor/DEVIATIONS.md"
    path = Path(path) if path else deviations_path()
    if not path.exists():
        raise FillError(f"{path} not found (a locked file of {VV.EXPECTED_PREREG_TAG})")
    txt = path.read_text(encoding="utf-8")
    cl = sorted({int(x) for x in re.findall(r"(?m)^\*\*C(\d+) —", txt)})
    heads = re.findall(r"(?m)^## Entry ([1-9]\d*)\b(.*)$", txt)
    n = len(heads)
    crange = f"C{cl[0]}–C{cl[-1]}" if cl else "none"
    s_entry = next((int(k) for k, h in heads if re.search(r"Sentiment", h) and re.search(r"legacy", h, re.I)), None)
    nums = [int(k) for k, _ in heads]
    listed = "" if not nums else (f" (Entry {nums[0]})" if n == 1 else f" (Entries {nums[0]}–{nums[-1]})")
    nw = {**VV.NUMWORD, 7: "seven", 8: "eight", 9: "nine", 10: "ten", 11: "eleven", 12: "twelve"}.get(n, str(n))
    return (f"The deviations record (`{rel}`) holds Entry 0 and the clarifications {crange}, all written before the "
            f"lock, and {nw} entr{'y' if n == 1 else 'ies'} after it{listed}.", [rel],
            {"n": n, "sentiment": s_entry, "path": str(path)})


def tag_info():
    commit = VV.git_tag_commit()
    r = subprocess.run(["git", "-C", str(ROOT), "for-each-ref", "--format=%(taggerdate:iso-strict)",
                        f"refs/tags/{VV.EXPECTED_PREREG_TAG}"], capture_output=True, text=True)
    d = r.stdout.strip()
    return commit, (datetime.fromisoformat(d).strftime("%B %-d, %Y") if d else None)


def verify_real(src):
    if VV.is_synthetic(src):
        raise FillError("the outputs are synthetic (synthetic_fixture, or MQ_Lock not verified): use --synthetic")
    V = src["results"]
    if os.environ.get(DEVIATIONS_ENV):
        raise FillError(f"{DEVIATIONS_ENV} is for synthetic rehearsals; the real fill reads {DEVIATIONS}")
    if V.get("prereg_tag") != VV.EXPECTED_PREREG_TAG:
        raise FillError(f"prereg_tag {V.get('prereg_tag')} != {VV.EXPECTED_PREREG_TAG}")
    commit, date = tag_info()
    if not commit:
        raise FillError(f"tag {VV.EXPECTED_PREREG_TAG} not found in {ROOT}")
    an = json.loads(ANCHOR.read_text(encoding="utf-8")) if ANCHOR.exists() else {}
    if an.get("commit") != commit:
        raise FillError(f"anchor {ANCHOR} missing or does not name {commit}")
    return commit, date


def fill(outputs, out=None, fig_dir=None, synthetic=False, class_c_draft=False, template=TEMPLATE):
    src = VV.load_sources(outputs)
    bad = VV.components_verified(src)
    if bad:
        raise FillError("component files are not the ones the scorer read: " + "; ".join(bad))
    if synthetic:
        if not VV.is_synthetic(src):
            raise FillError("--synthetic given but the outputs are not synthetic")
        c, d = tag_info()
        commit, date = (c[:10] if c else "synthetic run"), (d or "synthetic run")
    else:
        c, date = verify_real(src)
        commit = c[:10]
    check_consistency(src)
    if src["results"]["structure"]["wording_class"] == "C" and not class_c_draft:
        raise FillError("H_Structure FALSIFIED (class C): drafting pauses under the pre-registration (§6.6); write the "
                        "options memo for the author. --class-c-draft builds an internal draft for that memo only")
    fig_dir = fig_dir or "../../reports/figs/aias6"
    val, cases, flags = compute(src, synthetic, fig_dir, commit, date, deviations_text(), class_c_draft)
    text = render(Path(template).read_text(encoding="utf-8"), val.vals, cases, flags)
    if out:
        out = Path(out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
        prov = {"outputs": str(outputs), "synthetic": synthetic, "cases": cases, "flags": flags, "values": val.prov}
        Path(str(out).replace(".md", "_provenance.json")).write_text(
            json.dumps(prov, indent=1, ensure_ascii=False, default=str), encoding="utf-8")
    return text, val, cases, flags


def main(argv=None):
    ap = argparse.ArgumentParser(description="Fill the AIAS 6.0 Preview paper template from the scorer's outputs")
    ap.add_argument("--outputs", type=Path, default=VV.OUTDIR)
    ap.add_argument("--fig-dir", default=None)
    ap.add_argument("--out", type=Path, default=HERE / "aias_6_0_preview_paper_draft.md")
    ap.add_argument("--synthetic", action="store_true")
    ap.add_argument("--class-c-draft", action="store_true", help="class C only: an internal draft for the options memo")
    a = ap.parse_args(argv)
    if a.synthetic and str(a.out.resolve()).startswith(str(ROOT.resolve())):
        print("[fill aias6] REFUSED: synthetic output must be written outside the repository", file=sys.stderr)
        return 2
    try:
        text, val, cases, flags = fill(a.outputs, a.out, a.fig_dir, a.synthetic, a.class_c_draft)
    except (FillError, VV.Missing) as e:
        print(f"[fill aias6] REFUSED: {e}", file=sys.stderr)
        return 3
    print(f"[fill aias6] wrote {a.out} ({len(text.split())} words); cases {cases}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
