#!/usr/bin/env python3
"""
fill_paper_v0_45.py -- fills papers/v0_45/v0_45_paper_template.md from the t5 scorer's outputs (AIAS v0.45, the
short-term stability paper, programme study #59).

Template engine as v0.42's (papers/v0_42/fill_paper_v0_42.py on branch t4-paper):
  {% switch CASE %} {% case A|B %} ... {% endswitch %}   {% if FLAG %} ... {% else %} ... {% endif %}   {{NAME}}
Every switch must match exactly one case; the output may contain no `{{` or `{%`. No number is typed here: every
printed number is a leaf of v45_verdicts.json, of the S-Q comparison or of the J1 record, formatted by a named
function; the provenance of each (file, JSON path, raw value, formatter) is written beside the paper.

Inputs
  --verdicts  osf/v45/v45_verdicts.json            (score_v0_45.py --run)
  --sq-dir    osf/v45/sensitivity/out              (quotes_v0_45.py --t5: comparison_SQ.json, flips_t5_SQ.json)
  --j1        osf/v45/data/judge_parity_J1_v0_45.json
  --facts     a small JSON of build facts the scorer does not hold: MONTH, DEPOSIT, G2 (the test-run line),
              DEVIATIONS (list of entry titles after Entry 2, may be empty), BUDGET_EVENTS (list of the budget
              guard's pauses and stops from the collection log, in words, may be empty; required in real mode,
              because budget_v0_45.Ledger writes only approvals to the state file)
  --budget-state osf/v45/data/t5_budget_state.json (approvals; absent = none recorded)
  --fig-dir   where scripts/build_charts_v45.py wrote fig_01/fig_02
Real mode refuses: synthetic verdicts; prereg_tag != v0.45-prereg-r1; the tag missing here; the OSF anchor not
naming the tag's commit; MC_Probe_Parity or G3 not passed; no S-Q comparison.
--synthetic requires synthetic verdicts (flag "synthetic": true), skips tag/anchor checks and prints the SYNTHETIC
banners; the PDF build then requires a watermark.
"""
import argparse
import json
import math
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TEMPLATE = HERE / "v0_45_paper_template.md"
ANCHOR = ROOT / "osf/v45/anchor/osf_anchor_v0_45.json"
PREREG_TAG = "v0.45-prereg-r1"
MODELS = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-argon"]
MNAME = {"claude-fable-5-2": "Claude Fable 5.2", "gpt-6-astra": "GPT-6 Astra", "gemini-4-argon": "Gemini 4 Argon"}
SUBS = [("v0.19", "Audiophile headphones"), ("v0.20", "Skincare"), ("v0.21", "Cosmetics"), ("v0.22", "Automotive"),
        ("v0.23", "Premium spirits")]


class FillError(RuntimeError):
    pass


# =========================================================================== template engine (v0.42's)
_TAG = re.compile(r"\{%\s*(switch|case|endswitch|if|else|endif)\b\s*([^%]*?)\s*%\}")
_PH = re.compile(r"\{\{\s*([A-Z0-9_]+)\s*\}\}")


def _tokens(tpl):
    tpl = re.sub(r"(?m)^[ \t]*(\{%[^%]*%\})[ \t]*\n", r"\1", tpl)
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
    nodes, _ = _parse(_tokens(tpl), 0, set())
    acc = {}

    def walk(ns):
        for n in ns:
            if n[0] == "switch":
                acc.setdefault(n[1], set()).update(a for alts, _ in n[2] for a in alts)
                for _, b in n[2]:
                    walk(b)
            elif n[0] == "if":
                walk(n[2])
                walk(n[3])
    walk(nodes)
    return acc


def render(tpl, values, cases, flags):
    nodes, _ = _parse(_tokens(tpl), 0, set())
    body = _eval(nodes, cases, flags, set())
    missing = sorted({m.group(1) for m in _PH.finditer(body) if m.group(1) not in values})
    if missing:
        raise FillError(f"no value for placeholders: {missing}")
    body = _PH.sub(lambda m: values[m.group(1)], body)
    for bad in ("{{", "{%"):
        if bad in body:
            raise FillError(f"unfilled template syntax {bad!r} in output")
    return body


def md_table(header, rows):
    widths = [max(4, max([len(header[j])] + [len(r[j]) for r in rows])) for j in range(len(header))]
    widths[0] += 4
    sep = "".join(("|:" if j == 0 else "|") + "-" * widths[j] + ("" if j == 0 else ":") for j in range(len(header)))
    return "\n".join(["| " + " | ".join(header) + " |", sep + "|"] + ["| " + " | ".join(r) + " |" for r in rows])


# =========================================================================== formatters
def f3(x):
    return f"{x:.3f}".replace("-", "−") if x < 0 else f"{x:.3f}"


def f2(x):
    s = f"{x:.2f}"
    return "0.00" if s == "-0.00" else s


def fp(x):
    """p with its relation sign: '< 0.001' or '= 0.012' (the template writes 'p {{X_P}}')."""
    return "< 0.001" if x < 0.001 else f"= {x:.3f}"


def f1(x):
    return f"{x:.1f}"


def fint(x):
    return f"{int(x):,}"


def fpct(x):
    return f"{100 * x:.0f}%"


def fsigned3(x):
    s = f"{abs(x):.3f}"
    if s == "0.000":
        return s
    return ("+" if x > 0 else "−") + s


class Val:
    """Reads leaves from the source files and records the provenance of every printed number."""

    def __init__(self, srcs):
        self.srcs, self.prov = srcs, []

    def raw(self, src, path):
        o = self.srcs[src]
        for k in path:
            if isinstance(o, list):
                k = int(k)
            elif k not in o:
                raise KeyError((src, path))
            o = o[k]
        return o

    def has(self, src, path):
        try:
            v = self.raw(src, path)
        except (KeyError, IndexError, TypeError):
            return False
        return v is not None and not (isinstance(v, float) and not math.isfinite(v))

    def f(self, src, path, fmt, missing="--"):
        if not self.has(src, path):
            return missing
        v = self.raw(src, path)
        s = fmt(v)
        self.prov.append({"text": s, "source": src, "path": "/".join(map(str, path)), "raw": v, "fmt": fmt.__name__})
        return s


# =========================================================================== cases
def case_of(h, extra=None):
    v = h.get("verdict", "UNDETERMINED")
    return v if v != "UNDETERMINED" or extra is None else extra(h)


def headline(pres, drift):
    """One class from the primary test and the drift test (rehearsal/OUTCOME_CLASSES_t5.md section 2)."""
    if pres == "CONFIRMED":
        return {"CONFIRMED": "HOLD", "UNDETERMINED": "HOLD_NODRIFT"}.get(drift, "HOLD_MOVED")
    return {"PARTIAL": "PARTIAL", "FALSIFIED": "BROKE", "UNDETERMINED": "UNDET"}[pres]


def why_presence(h, cond):
    if h.get("reason"):
        return "fewer than two of the three models answered at least 90% of their calls " + \
               ("with search off" if cond == "S0" else "with search on") + " at both waves"
    return "its statistic was undefined on the data"


def compute(srcs, facts, synthetic, fig_dir, prereg_commit, budget_state=None):
    V = Val(srcs)
    d = srcs["v"]
    H = d["verdicts"]
    hp, hc, hd, hs = (H["H_Stab_Presence"], H["H_Stab_Consistency"], H["H_Stab_Drift"], H["H_Stab_Search_Presence"])
    cases, flags, vals = {}, {"SYNTHETIC": synthetic}, {}
    # ------------------------------------------------ cases
    cases["CASE_PRES"] = hp["verdict"]
    cases["CASE_SEARCH"] = hs["verdict"]
    if hc["verdict"] == "UNDETERMINED":
        if hc.get("reason"):
            cases["CASE_PHI"] = "UNDETERMINED_PANEL"
        elif isinstance(hc.get("n"), (int, float)) and hc["n"] < 40:
            cases["CASE_PHI"] = "UNDETERMINED_FLOOR"
        else:
            raise FillError(f"H_Stab_Consistency UNDETERMINED with no reason and n = {hc.get('n')} (not < 40): "
                            "no template sentence fits")
    else:
        cases["CASE_PHI"] = hc["verdict"]
    if hd["verdict"] == "UNDETERMINED":
        r = hd.get("reason", "")
        if r:
            cases["CASE_DRIFT"] = "UNDETERMINED_PAIR" if "run pair" in r else "UNDETERMINED_PANEL"
        elif isinstance(hd.get("within"), (int, float)) and hd["within"] < 0.30:
            cases["CASE_DRIFT"] = "UNDETERMINED_NOISE"
        else:
            raise FillError(f"H_Stab_Drift UNDETERMINED with no reason and within = {hd.get('within')} (not < 0.30): "
                            "no template sentence fits")
    elif hd["verdict"] == "PARTIAL":
        # prereg 2.4: PARTIAL is either p < .05 with SR >= 0.75 (movement detected) or p >= .05 with SR < 0.90
        # (no-drift rule not cleared: movement not ruled out); the two need different sentences
        if not isinstance(hd.get("p_exact"), (int, float)):
            raise FillError("H_Stab_Drift PARTIAL without p_exact")
        cases["CASE_DRIFT"] = "PARTIAL_MOVED" if hd["p_exact"] < 0.05 else "PARTIAL_OPEN"
    else:
        cases["CASE_DRIFT"] = hd["verdict"]
    if (hp["verdict"] == "PARTIAL" and isinstance(hp.get("rho"), (int, float)) and hp["rho"] >= 0.70
            and isinstance(hp.get("p_perm"), (int, float)) and hp["p_perm"] >= 0.05):
        raise FillError(f"H_Stab_Presence PARTIAL with rho = {hp['rho']:.3f} >= 0.70 and p = {hp['p_perm']:.3f} >= .05: "
                        "the PARTIAL sentences (paper and brief) say the order fell short of 0.70; write this case "
                        "by hand")
    cases["HEADLINE"] = headline(hp["verdict"], hd["verdict"])
    sq = srcs.get("sq")
    cases["CASE_SQ"] = ("SAME" if sq["all_verdicts_same"] else "DIFFERS")
    flags["PRES_REDUCED"] = hp.get("panel") == "reduced panel"
    flags["PRES_HAS"] = hp["verdict"] != "UNDETERMINED"
    flags["DRIFT_REDUCED"] = hd.get("panel") == "reduced panel"
    flags["S_REDUCED"] = hs.get("panel") == "reduced panel" and hs["verdict"] != "UNDETERMINED"
    flags["GAP_OUT"] = d["manipulation_checks_t5"]["MC_Gap"].get("pass") is False
    # ------------------------------------------------ front matter and facts
    vals.update({"MONTH": facts["MONTH"], "DEPOSIT": facts["DEPOSIT"], "PREREG_TAG": d["prereg_tag"],
                 "PREREG_COMMIT": prereg_commit, "CASE_ID": str((d.get("rehearsal_case") or {}).get("case", "")).replace("*", "\\*"),
                 "CASE_DESC": str((d.get("rehearsal_case") or {}).get("description", "")).replace("%", "\\%"),
                 "FIG_SYN": " SYNTHETIC REHEARSAL, NOT RESULTS." if synthetic else ""})
    devs = facts.get("DEVIATIONS") or []
    base_dev = ("DEVIATIONS records the successor judge's J1 result (Entry 1) and the S-Q sensitivity analysis "
                "(Entry 2), both written before any $t_5$ call")
    vals["DEV_SENTENCE"] = base_dev + ("." if not devs else "; later entries: " + "; ".join(devs) + ".")
    vals["DEV_STATUS"] = "deviations: Entries 1 and 2 (ex ante)" + ("" if not devs else " and " + "; ".join(devs)) + "."
    vals["G2_SENTENCE"] = facts["G2"]
    # ------------------------------------------------ manipulation checks
    MC = ["manipulation_checks_t5"]
    vals["MC_ANSWERED"] = V.f("v", MC + ["MC_Complete", "answered"], fint)
    vals["GAP_DAYS"] = V.f("v", MC + ["MC_Gap", "days"], f1)
    vals["WIN_FIRST"] = d["manipulation_checks_t5"]["MC_Window"]["first_call_utc"][:16].replace("T", " ")
    vals["WIN_LAST"] = d["manipulation_checks_t5"]["MC_Window"]["last_call_utc"][:16].replace("T", " ")
    vals["WIN_HOURS"] = V.f("v", MC + ["MC_Window", "span_hours"], f1)
    vals["G1_OTHER"] = V.f("v", MC + ["MC_Probe_Parity", "calls_with_other_prompt"], fint)
    g3 = d["manipulation_checks_t5"]["G3_t4_parity"]
    vals["G3_SENTENCE"] = ("$t_4$'s values recomputed here equalled v0.42's published brand table in every cell (G3)."
                           if g3.get("pass") else
                           "G3 was not run: no v0.42 brand table was supplied (rehearsal).")
    ex4, ex5 = d["models_excluded"]["t4"], d["models_excluded"]["t5"]
    if ex4 or ex5:
        names = sorted({MNAME[x.split("|")[0]] + (" (search off)" if x.endswith("S0") else " (search on)") for x in ex4 + ex5})
        vals["EXCL_SENTENCE"] = ("Under the 90% rule these model-conditions were dropped: " + ", ".join(names) + ".")
    else:
        vals["EXCL_SENTENCE"] = "No model was dropped in either condition at either wave."
    sc = d["manipulation_checks_t5"]["MC_Served_change"]
    silent = [MNAME[m] for m in MODELS if sc[m]["flag_changed"] and not sc[m]["t5"]]
    changed = [MNAME[m] for m in MODELS if sc[m]["flag_changed"] and sc[m]["t5"]]
    bits = []
    if changed:
        bits.append("The served model ID differed from $t_4$'s for " + ", ".join(changed) +
                    ", flagged as a possible model change behind the same ID.")
    if silent:
        bits.append(", ".join(silent) + " answered no $t_5$ call, so no served ID was recorded at $t_5$.")
    vals["SERVED_SENTENCE"] = " ".join(bits) if bits else "The served model IDs matched $t_4$'s for every model."
    vals["BUDGET_USD"] = V.f("v", MC + ["MC_Budget", "t5_calls_usd"], f2)
    vals["RESERVE_USD"] = V.f("v", MC + ["MC_Budget", "judge_reserve_usd"], f2)
    vals["CAP_USD"] = V.f("v", MC + ["MC_Budget", "cap_usd"], lambda x: f"{x:.0f}")
    # MC_Budget (prereg 2.7): every pause, approval and stop, with the calls not sent
    pmc = d["manipulation_checks_t5"]["MC_Complete"].get("per_model_condition") or {}
    not_sent = {c: sum(max(0, int(x.get("expected", 0)) - int(x.get("calls", 0)))
                       for k, x in pmc.items() if k.endswith("|" + c)) for c in ("S0", "S1")}
    n_ns = not_sent["S0"] + not_sent["S1"]
    for c, n in (("all", n_ns), ("S1", not_sent["S1"])):
        V.prov.append({"text": fint(n), "source": "v", "path": f"manipulation_checks_t5/MC_Complete/per_model_condition"
                       f" ({c}): sum(expected - calls)", "raw": n, "fmt": "fint"})
    events = [str(e).rstrip(".") for e in (facts.get("BUDGET_EVENTS") or [])]
    appr = (budget_state or {}).get("approvals") or {}
    events += [{"past_80": "the pre-registrant approved continuing past the US$80 pause",
                "projection": "the pre-registrant approved continuing past the projection pause"}[k]
               for k in ("past_80", "projection") if appr.get(k)]
    if not events and n_ns == 0:
        vals["BUDGET_EVENTS_SENTENCE"] = "The budget guard recorded no pause or stop, and every design call was sent (MC_Budget)."
    else:
        ns = (f"{fint(n_ns)} design calls were not sent" +
              (f" ({fint(not_sent['S1'])} of them search-on)" if not_sent["S1"] and not_sent["S0"] else
               " (all search-on)" if not_sent["S1"] else "") if n_ns else "every design call was sent")
        vals["BUDGET_EVENTS_SENTENCE"] = (
            ("Budget guard (MC_Budget): " + "; ".join(events) + "; " + ns + "." if events else
             "The budget guard recorded no pause or stop (MC_Budget); " + ns + "."))
    vals["_S1_NOT_SENT"] = (not_sent["S1"], bool(events))
    j1 = srcs["j1"]
    if j1.get("verdict", {}).get("pass"):
        vals["J1_SENTENCE"] = (f"it agreed with Sonnet 4.5's binary code on {V.f('j1', ['verdict', 'binary_share_all'], fpct)} "
                               f"of {V.f('j1', ['verdict', 'n_all'], fint)} earlier answers (DEVIATIONS Entry 1), and it coded "
                               "the $t_5$ premium-spirits brand answers.")
    else:
        vals["J1_SENTENCE"] = "no candidate passed, so premium-spirits recognition was not coded at $t_5$."
    # ------------------------------------------------ H_Stab_Presence
    P = ["verdicts", "H_Stab_Presence"]
    for k, src_path, fmt in (("PRES_RHO", ["rho"], f3), ("PRES_P", ["p_perm"], fp), ("PRES_N", ["n"], fint),
                             ("PRES_CI_LO", ["ci95_rho", 0], f3), ("PRES_CI_HI", ["ci95_rho", 1], f3),
                             ("PRES_DELTA", ["delta"], fsigned3), ("PRES_DCI_LO", ["ci95_delta", 0], fsigned3),
                             ("PRES_DCI_HI", ["ci95_delta", 1], fsigned3), ("PRES_RHO_U", ["rho_uncentred_v041"], f3),
                             ("P_RHO", ["P_alongside", "rho"], f3), ("P_N", ["P_alongside", "n"], fint)):
        vals[k] = V.f("v", P + src_path, fmt)
    vals["PRES_PANEL_NOTE"] = "; reduced panel" if flags["PRES_REDUCED"] else ""
    held = str((hp.get("P_alongside") or {}).get("v23_t4_codes", "")).startswith("successor")
    vals["P_JUDGE_NOTE"] = ("with one judge at both waves" if held else
                            "with different recognition judges at the two waves, flagged by the scorer")
    vals["P_JUDGE_LIMIT"] = ("P is compared with one judge at both waves" if held else
                             "P mixes the two judges' codes, so its comparison is flagged")
    vals["PRES_MODELS"] = ", ".join(MNAME[m] for m in hp.get("models", []))
    vals["PRES_WHY"] = why_presence(hp, "S0") if hp["verdict"] == "UNDETERMINED" else ""
    rows = []
    for m in MODELS:
        rows.append([MNAME[m], V.f("v", P + ["per_model", m, "rho"], f3),
                     V.f("v", ["descriptives", "disattenuated_rho_S0", m, "rho_star"], f3)])
    for s, name in SUBS:
        rows.append([f"{name} ({s})", V.f("v", P + ["per_substrate", s, "rho"], f3), ""])
    vals["TABLE_PRES_MODEL"] = md_table(["Model or category", "$\\rho$", "$\\rho^{*}$ (disattenuated)"], rows)
    # ------------------------------------------------ H_Stab_Consistency
    C = ["verdicts", "H_Stab_Consistency"]
    for k, p_, fmt in (("PHI_RHO", ["rho"], f3), ("PHI_P", ["p_perm"], fp), ("PHI_N", ["n"], fint),
                       ("PHI_CI_LO", ["ci95_rho", 0], f3), ("PHI_CI_HI", ["ci95_rho", 1], f3)):
        vals[k] = V.f("v", C + p_, fmt)
    if cases["CASE_PHI"] == "UNDETERMINED_PANEL":
        vals["PHI_WHY"] = "$\\varphi$ needs all three models at both waves, and at least one was dropped"
    elif cases["CASE_PHI"] == "UNDETERMINED_FLOOR":
        vals["PHI_WHY"] = f"$\\varphi$ was defined at both waves for {vals['PHI_N']} brands, below the floor of 40"
    else:
        vals["PHI_WHY"] = ""
    if "partitions" in hc:
        parts = []
        for w in ("t4", "t5"):
            pr = hc["partitions"][w]
            bits = [f"{V.f('v', C + ['partitions', w, k], fint)} {k}" for k in ("defined", "undefined", "zero", "saturated") if k in pr]
            parts.append(f"at ${w[0]}_{w[1]}$ " + ", ".join(bits))
        vals["PHI_PART_SENTENCE"] = ("Brands by $\\varphi$ partition: " + "; ".join(parts) + ". The Consistency score C* "
                                     f"gave $\\rho_{{pw}}$ = {V.f('v', C + ['C_star_alongside', 'rho'], f3)} over "
                                     f"{V.f('v', C + ['C_star_alongside', 'n'], fint)} brands.")
    else:
        vals["PHI_PART_SENTENCE"] = ""
    # ------------------------------------------------ H_Stab_Drift
    Dp = ["verdicts", "H_Stab_Drift"]
    for k, p_, fmt in (("DRIFT_W", ["within"], f3), ("DRIFT_X", ["cross"], f3), ("DRIFT_SR", ["SR"], f3),
                       ("DRIFT_D", ["D"], fsigned3), ("DRIFT_P", ["p_exact"], fp), ("DRIFT_SPLITS", ["n_splits"], fint)):
        vals[k] = V.f("v", Dp + p_, fmt)
    vals["DRIFT_PANEL_NOTE"] = "; reduced panel" if flags["DRIFT_REDUCED"] else ""
    vals["DRIFT_MODELS"] = ", ".join(MNAME[m] for m in hd.get("models", []))
    vals["DRIFT_WHY"] = {"UNDETERMINED_PANEL": "fewer than two models were kept at both waves",
                         "UNDETERMINED_PAIR": "a pair of runs had no computable $\\rho_{pw}$"}.get(cases["CASE_DRIFT"], "")
    rows, pairs = [], []
    for m in MODELS:
        rows.append([MNAME[m]] + [V.f("v", Dp + ["per_model", m, k], f) for k, f in
                                  (("within", f3), ("cross", f3), ("D", fsigned3), ("SR", f3))])
        if V.has("v", Dp + ["per_model", m, "pair_matrix"]):
            M = hd["per_model"][m]["pair_matrix"]
            lab = ["$t_4$ r1", "$t_4$ r2", "$t_4$ r3", "$t_5$ r1", "$t_5$ r2", "$t_5$ r3"]
            mrows = [[lab[i]] + [("" if i == j else V.f("v", Dp + ["per_model", m, "pair_matrix", i, j], f2)) for j in range(6)]
                     for i in range(6)]
            pairs.append(md_table([MNAME[m]] + lab, mrows) +
                         f"\n\nTable: Run-pair $\\rho_{{pw}}$ of single runs, {MNAME[m]}, search off (rates k/n).\n")
    vals["TABLE_DRIFT"] = md_table(["Model", "W", "X", "D", "SR"], rows)
    # Discussion sentence on drift, used by the PARTIAL and BROKE paragraphs (no claim the drift test can't carry)
    vals["DRIFT_DISCUSS"] = {
        "CONFIRMED": "The drift test found no change between the waves beyond run-to-run noise (§3.4): single runs "
                     "of the same week disagreed about as much as runs of different weeks",
        "PARTIAL_MOVED": "The drift test found more movement between the waves than run-to-run noise (§3.4), and "
                         "the per-model rows show where it came from",
        "PARTIAL_OPEN": "The drift test found no movement between the waves beyond run-to-run noise at p < .05, but "
                        "it did not clear its no-drift rule either (§3.4), so such movement is not ruled out",
        "FALSIFIED": "The drift test found more movement between the waves than run-to-run noise (§3.4), and the "
                     "per-model rows show where it came from",
    }.get(cases["CASE_DRIFT"], "The drift test could not separate movement between the waves from run-to-run "
                               "noise (§3.4), so the per-model rows are the only guide to where the order moved")
    # smallest attainable exact p: a split and its complement give the same D, so 2^M of the 20^M splits tie
    m_drift = len(hd.get("models") or []) if hd.get("n_splits") else 3
    m_drift = m_drift if m_drift >= 2 else 3
    vals["DRIFT_PMIN"] = f"{(2 ** m_drift) / (20 ** m_drift):g}"
    vals["TABLE_PAIRS"] = "\n".join(pairs) if pairs else "No run-pair matrix was computed."
    # ------------------------------------------------ H_Stab_Search_Presence
    Sp = ["verdicts", "H_Stab_Search_Presence"]
    for k, p_, fmt in (("S_RHO", ["rho"], f3), ("S_P", ["p_perm"], fp), ("S_N", ["n"], fint),
                       ("S_CI_LO", ["ci95_rho", 0], f3), ("S_CI_HI", ["ci95_rho", 1], f3)):
        vals[k] = V.f("v", Sp + p_, fmt)
    vals["S_WHY"] = why_presence(hs, "S1") if hs["verdict"] == "UNDETERMINED" else ""
    s1_ns, budget_ev = vals.pop("_S1_NOT_SENT")
    if hs["verdict"] == "UNDETERMINED" and s1_ns:
        vals["S_WHY"] += f"; {fint(s1_ns)} search-on calls were not sent" + (" after a budget stop" if budget_ev else "") + \
            " (§3.1)"
    vals["S_PANEL_NOTE"] = "; reduced panel" if flags["S_REDUCED"] else ""
    vals["S_MODELS"] = ", ".join(MNAME[m] for m in hs.get("models", []))
    vals["CASE_SEARCH"] = hs["verdict"]
    # ------------------------------------------------ parts
    Pt = d["parts"]
    word = {"NOT MEASURED": "not measured", "PENDING": "pending", "DESCRIPTIVE": "descriptive only"}
    prow = [["Presence", hp["verdict"], "`H_Stab_Presence`, this study"],
            ["Consistency", hc["verdict"], "`H_Stab_Consistency`, this study"]]
    rk = Pt["Ranking"]
    if rk["verdict"] == "PENDING":
        rk_src = "v1.14 Stage 2 `H3_Retest_Reliability`: not yet available"
        vals["RANKING_SENTENCE"] = ("Ranking's retest belongs to v1.14 Stage 2, whose output was not yet available "
                                    "when this study was scored; its verdict, source file and SHA-256 are reported "
                                    "when it is (pre-registration §5.5).")
    else:
        rk_src = "v1.14 Stage 2 `H3_Retest_Reliability`, carried" + (
            f" ($\\rho$ = {V.f('v', ['parts', 'Ranking', 'rho'], f3)}, n = {V.f('v', ['parts', 'Ranking', 'n'], fint)})"
            if V.has("v", ["parts", "Ranking", "rho"]) else "")
        cf = Path(str(rk.get("carried_from", "")))
        try:
            shown = str(cf.resolve().relative_to(ROOT))
        except ValueError:
            shown = cf.name
        if not rk.get("sha256"):
            raise FillError("Ranking is carried without a SHA-256 (pre-registration §5.5)")
        vals["RANKING_SENTENCE"] = (f"Ranking's verdict is carried from v1.14 Stage 2's output file `{shown}` "
                                    f"(pre-registration §5.5), SHA-256:\n\n`{rk['sha256']}`")
    prow.append(["Ranking", word.get(rk["verdict"], rk["verdict"]), rk_src])
    for name in ("Grounding", "Coverage", "Sentiment"):
        c = Pt[name]
        if c["verdict"] in ("NOT MEASURED",):
            src = {"Grounding": "no locked score at both waves",
                   "Coverage": "no re-ask at $t_5$ (budget, pre-registration §4.5)",
                   "Sentiment": "no locked Sentiment score on these models"}[name]
        else:
            src = (f"component leg, gate {c.get('gate')}: $\\rho$ = {V.f('v', ['parts', name, 'rho'], f3)}, "
                   f"n = {V.f('v', ['parts', name, 'n'], fint)}")
        prow.append([name, word.get(c["verdict"], c["verdict"]), src])
    vals["TABLE_PARTS"] = md_table(["Part", "Verdict", "Source"], prow)
    measured = [r[0] for r in prow if r[1] not in ("not measured", "pending", "descriptive only")]
    descr = [r[0] for r in prow if r[1] == "descriptive only"]
    unmeasured = [r[0] for r in prow if r[1] == "not measured"]
    def and_list(xs):
        return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
    num = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six"}
    pending = [r[0] for r in prow if r[1] == "pending"]
    vals["PARTS_ABSTRACT"] = (
        f"Of AIAS's six parts, {num.get(len(measured), str(len(measured)))} have a $t_4 \\rightarrow t_5$ result here or "
        f"carried from their own studies ({and_list(measured)})" +
        (f"; {and_list(pending)} is pending its own study" if pending else "") +
        (f"; {and_list(descr)} is reported as descriptive only, because its own gate did not pass" if descr else "") +
        (f"; {and_list(unmeasured)} could not be measured at $t_5$." if unmeasured else "."))
    # ------------------------------------------------ descriptives
    rr = []
    for m in MODELS:
        for c in ("S0", "S1"):
            rr.append([f"{MNAME[m]}, {'search off' if c == 'S0' else 'search on'}"] +
                      [V.f("v", ["descriptives", "run_to_run_reliability", f"{w}|{m}|{c}", k], f3)
                       for w in ("t4", "t5") for k in ("rel1", "rel3")])
    vals["TABLE_REL"] = md_table(["Model, condition", "rel1 $t_4$", "rel3 $t_4$", "rel1 $t_5$", "rel3 $t_5$"], rr)
    F = ["descriptives", "floor_persistence", "S0"]
    if V.has("v", F + ["below_t4"]):
        vals["FLOOR_SENTENCE"] = (f"Of the {V.f('v', F + ['below_t4'], fint)} brands below the recall floor at $t_4$, "
                                  f"{V.f('v', F + ['still_below_t5'], fint)} were still below it at $t_5$, and "
                                  f"{V.f('v', F + ['above_t4_below_t5'], fint)} brands above it at $t_4$ fell below it.")
    else:
        vals["FLOOR_SENTENCE"] = ""
    rs = []
    for m in MODELS:
        a, b = (V.f("v", ["descriptives", "recognition_share_by_model", f"{w}|{m}", "share_recognized"], fpct,
                    missing="no coded answer") for w in ("t4", "t5"))
        rs.append(f"{MNAME[m]} {a} at $t_4$ and {b} at $t_5$")
    vals["RECOG_SENTENCE"] = "Share of brands coded recognized: " + "; ".join(rs) + "."
    jac = [f"{MNAME[m]} {V.f('v', ['descriptives', 'cited_domains', m, 'jaccard'], f2)}" +
           (" (no search-on answer at one wave)" if not (d["descriptives"]["cited_domains"][m]["t4_top"] and
                                                     d["descriptives"]["cited_domains"][m]["t5_top"]) else "")
           for m in MODELS]
    vals["SEARCH_SENTENCE"] = ("Overlap (Jaccard) of each model's 20 most-cited domains between the waves, search on: "
                               + "; ".join(jac) + ".")
    vals["COST_T4"] = V.f("v", ["descriptives", "cost_usd_recorded", "t4"], f2)
    vals["COST_T5"] = V.f("v", ["descriptives", "cost_usd_recorded", "t5"], f2)
    # ------------------------------------------------ S-Q
    vals["SQ_CELLS_T5"] = V.f("flips", ["n_cells_differ"], fint)
    vals["SQ_CURLY_T5"] = V.f("flips", ["answers_with_U2019_or_U2018"], lambda x: fint(x if not isinstance(x, dict) else x.get("total", sum(v for v in x.values() if isinstance(v, int)))))
    diff = [t["test"] for t in sq["tests"] if not t["same_verdict"]]
    vals["SQ_DIFF_TESTS"] = ", ".join(f"`{t}`" for t in diff)
    if diff:
        names = [f"`{t}`" for t in diff]
        joined = names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]
        vals["SQ_DIFF_PHRASE"] = (f"the label of {joined} changed, so that test is" if len(diff) == 1 else
                                  f"the labels of {joined} changed, so those tests are")
    else:
        vals["SQ_DIFF_PHRASE"] = ""
    sqr = []
    for i, t in enumerate(sq["tests"]):
        k = "SR" if t["test"] == "H_Stab_Drift" else "rho"     # H_Stab_Drift has SR, no rho
        sqr.append([f"`{t['test']}`" + (" (SR)" if k == "SR" else ""), t["primary"].get("verdict", "--"),
                    V.f("sq", ["tests", i, "primary", k], f3),
                    t["SQ"].get("verdict", "--"), V.f("sq", ["tests", i, "SQ", k], f3),
                    "same" if t["same_verdict"] else "coding-sensitive"])
    vals["TABLE_SQ"] = md_table(["Test", "Primary", "$\\rho$ or SR", "S-Q", "S-Q value", "Label"], sqr)
    vals["FIG1"] = str(Path(fig_dir) / "fig_01_presence_t4_t5.pdf")
    vals["FIG2"] = str(Path(fig_dir) / "fig_02_drift_runs.pdf")
    return vals, cases, flags, V.prov


# =========================================================================== checks and main
def git(*a):
    return subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True)


def real_checks(d):
    if d.get("synthetic"):
        raise FillError("verdicts are synthetic; use --synthetic")
    if d.get("prereg_tag") != PREREG_TAG:
        raise FillError(f"prereg_tag is {d.get('prereg_tag')}, not {PREREG_TAG}")
    r = git("rev-parse", f"refs/tags/{PREREG_TAG}^{{commit}}")
    if r.returncode != 0:
        raise FillError(f"tag {PREREG_TAG} not in this repository")
    commit = r.stdout.strip()
    anchor = json.loads(ANCHOR.read_text(encoding="utf-8"))
    if commit not in json.dumps(anchor):
        raise FillError("the OSF anchor record does not name the tag's commit")
    mc = d["manipulation_checks_t5"]
    if not mc["MC_Probe_Parity"]["pass"] or mc["G3_t4_parity"].get("pass") is not True:
        raise FillError("gate G1 or G3 did not pass")
    return commit[:7]


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--verdicts", type=Path, default=ROOT / "osf/v45/v45_verdicts.json")
    ap.add_argument("--sq-dir", type=Path, default=ROOT / "osf/v45/sensitivity/out")
    ap.add_argument("--j1", type=Path, default=ROOT / "osf/v45/data/judge_parity_J1_v0_45.json")
    ap.add_argument("--facts", type=Path, required=True)
    ap.add_argument("--fig-dir", type=Path, default=ROOT / "papers/v0_45/figs")
    ap.add_argument("--out", type=Path, default=HERE / "v0_45_paper_draft.md")
    ap.add_argument("--budget-state", type=Path, default=ROOT / "osf/v45/data/t5_budget_state.json")
    ap.add_argument("--synthetic", action="store_true")
    a = ap.parse_args(argv)
    d = json.loads(a.verdicts.read_text(encoding="utf-8"))
    if a.synthetic:
        if not d.get("synthetic"):
            raise FillError("--synthetic needs synthetic verdicts")
        commit = "SYNTHETIC"
    else:
        commit = real_checks(d)
    cmp_ = a.sq_dir / ("comparison_SQ.json")
    if not cmp_.exists():
        raise FillError(f"no S-Q comparison at {cmp_}: run quotes_v0_45.py --t5 first (DEVIATIONS Entry 2)")
    srcs = {"v": d, "sq": json.loads(cmp_.read_text(encoding="utf-8")),
            "flips": json.loads((a.sq_dir / "flips_t5_SQ.json").read_text(encoding="utf-8")),
            "j1": json.loads(a.j1.read_text(encoding="utf-8"))}
    facts = json.loads(a.facts.read_text(encoding="utf-8"))
    if not a.synthetic and "BUDGET_EVENTS" not in facts:
        raise FillError("facts need BUDGET_EVENTS (the guard's pauses and stops from the collection log; [] if none)")
    bstate = json.loads(a.budget_state.read_text(encoding="utf-8")) if a.budget_state.exists() else None
    vals, cases, flags, prov = compute(srcs, facts, a.synthetic, a.fig_dir, commit, bstate)
    body = render(TEMPLATE.read_text(encoding="utf-8"), vals, cases, flags)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(body, encoding="utf-8")
    prov_path = Path(str(a.out).replace(".md", "_provenance.json"))
    prov_path.write_text(json.dumps({"synthetic": a.synthetic, "cases": cases, "flags": flags,
                                     "inputs": {k: str(p) for k, p in (("verdicts", a.verdicts), ("sq", cmp_),
                                                                         ("j1", a.j1), ("facts", a.facts))},
                                     "numbers": prov}, indent=1, ensure_ascii=False, default=str), encoding="utf-8")
    print("cases:", cases)
    print(f"wrote {a.out} ({len(prov)} numbers traced) and {prov_path}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except FillError as e:
        print(f"[fill v0.45] REFUSED: {e}", file=sys.stderr)
        sys.exit(3)
