#!/usr/bin/env python3
"""
AIAS 6.0 Preview: PRE-DATA-LOCK DRAFT builder (paper and report with pending slots). DRAFT ONLY, NOT RESULTS.

Why this exists (lane 2, Thu 2026-12-03): the locked plan scores the Preview once, after the data lock, and the data
lock waits for v1.14 Stage 2 (pre-registration section 11.4; choice 5). Until then no Preview statistic may exist.
This tool builds everything that does not need the scorer's --run:

  1. A read-only PRE-READ of the inputs, with the locked scorer's own functions and in the scorer's own order up to
     MQ_Gate (run() stops before structure(): no S-test, I-test, descriptive or sensitivity is computed): MQ_Lock,
     the pins, the hashed readers of v0.42, v1.14 (Stage 1), v1.12 and v1.13, AIAS 2.0, MQ_Join, MQ_Parity,
     the cross-records, the activation check, MQ_Blind, MQ_Panel, the gate states (section 4.1), K and the labels.
     Written OUTSIDE osf/aias_6_0_preview/outputs/ (the scorer's once-only guard looks there; nothing is written
     there). It is a readiness check, not the scorer's output; the scorer re-reads everything at the data lock.
  2. The paper: the locked template rendered with the fill's own engine; every value that only the scorer's run
     can write is a red [PENDING: ...] slot; sections 3.3-3.9, the class-dependent Discussion and the appendix
     tables are pending slots. Every page stamped DRAFT.
  3. The report (TS-SY-AIAS6.0Preview-r1): the real-mode builder with the content filled from the same values;
     every token the scorer's outputs must supply prints [PENDING]; finding 03's chart (part states) is drawn from
     the pre-read gate states, the other charts are placeholder panels. Every page stamped DRAFT.

When the two inputs land, none of this is used: the runbook's real chain (RUNBOOK_preview_6.0.md sections 2-4)
replaces it.

  AIAS_ROOT=$PWD ~/aias/venv/bin/python papers/aias_6_0_preview/pending/build_pending_aias6.py \
      --ref v0.42=v0.42-scoring-locked --ref v1.14=<sha> --ref v1.12=<sha> --ref v1.13=<sha> --out DIR
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "papers/aias_6_0_preview"))
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "reports"))

import aias6_values as VV  # noqa: E402
import fill_paper_aias6 as FP  # noqa: E402

S = FP.scorer()
DRAFT_STAMP = "DRAFT — PENDING DATA LOCK — NOT RESULTS"


def sha256(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def git_show(ref: str, path: str) -> bytes:
    return subprocess.run(["git", "-C", str(ROOT), "show", f"{ref}:{path}"], capture_output=True, check=True).stdout


# =========================================================================== 1. pre-read (scorer order, to MQ_Gate)
def preread(refs: dict, out: Path) -> dict:
    lock = S.mq_lock(S.ROOT)
    if not lock["ok"]:
        raise SystemExit("MQ_Lock: " + "; ".join(lock["why"]))
    probs = S.pin_problems(S.ROOT, S.INPUTS)
    if probs:
        raise SystemExit("pins: " + "; ".join(probs))
    rd = S.Reader(S.ROOT)
    sp42 = S.INPUTS["v0.42"]
    v042 = S.read_v042(rd, sp42, refs["v0.42"], None)
    v114 = S.read_v114(rd, S.INPUTS["v1.14"], refs["v1.14"])
    v112 = S.read_v112(rd, S.INPUTS["v1.12"], refs["v1.12"])
    v113 = S.read_v113(rd, S.INPUTS["v1.13"], refs["v1.13"])
    a20 = S.read_aias20(rd, S.INPUTS["aias_2_0"])
    full = {"v0.42 brand table": v042["keys"], "AIAS 2.0 profiles (t3)": a20["keys"],
            "v1.12 unit table": v112["keys"], "v1.13 units (via coder_key)": v113["keys"]}
    join = S.mq_join(full, {"v1.14 Stage 1 units": v114["keys"]})
    parity = S.mq_parity_comparators(v042, v114)
    xchk = S.cross_checks(v042, v114, v112, v113, S.INPUTS)
    act = S.check_activation(v112, v113, S.INPUTS)
    blind_in = [("v0.42", v042["ref"], sp42["brand_table"]), ("v1.14", v114["ref"], S.INPUTS["v1.14"]["stage1"]),
                ("v1.12", v112["ref"], S.INPUTS["v1.12"]["unit_table"]),
                ("v1.13", v113["ref"], S.INPUTS["v1.13"]["verdicts"])]
    mb = S.mq_blind(S.ROOT, S.PREREG_TAG, [(r, p) for _n, r, p in blind_in])
    mb["late_inputs"] = sorted({n for n, r, p in blind_in for (er, ep, _d) in mb["early"] if (er, ep) == (r, p)})
    panel_ok = not v042["dropped_S0"]
    states = S.read_gate_states(v114, None, v112, v113, False, S.INPUTS.get("sentiment_paper_b"))
    K = S.included_set(states)
    labels = S.part_labels(states, v042, v112, v113, panel_ok)
    stage2_path = S.INPUTS["v1.14"]["stage2"]
    doc = {"what": "PRE-READ before the data lock (lane 2, 2026-12-03): the locked scorer's own readers and checks, "
                   "in run() order up to MQ_Gate. NOT the scorer's output; no structure statistic computed.",
           "created_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
           "refs": {k: {"ref": v, "commit": rd.commit(v)} for k, v in refs.items()},
           "MQ_Lock": lock, "MQ_Join": join, "MQ_Parity_comparators": parity, "cross_records": xchk,
           "activation": act, "MQ_Blind": mb, "MQ_Panel": {"ok": panel_ok, "dropped_S0": v042["dropped_S0"]},
           "gate_states": states, "K": K, "labels": labels,
           "H_Gen_Presence": v042["H_Gen_Presence"], "H_Gen_Phi": v042["H_Gen_Phi"],
           "v1.14": {"STAGE1_VERDICT": v114["STAGE1_VERDICT"], "GATE": v114["GATE"],
                     "stage2_present": rd.exists(refs["v1.14"], stage2_path), "stage2_path": stage2_path},
           "v1.12_GATE": v112["gate"], "v1.13_GATE": v113["gate"], "v1.11_H1_H5": None, "S_t4": False,
           "inputs_read": rd.log}
    out.mkdir(parents=True, exist_ok=True)
    (out / "preread_gates_aias6.json").write_text(json.dumps(S._jsonable(doc), indent=1, ensure_ascii=False) + "\n")
    comp_dir = out / "components"
    comp_dir.mkdir(exist_ok=True)
    comps = {}
    for name in ("v1.14", "v1.12", "v1.13"):
        b = git_show(refs[name], VV.COMPONENT_PATHS[name])
        (comp_dir / VV.COMPONENT_FILES[name]).write_bytes(b)
        rec = rd.log.get(f"{refs[name]}:{VV.COMPONENT_PATHS[name]}") or {}
        if rec.get("sha256") and rec["sha256"] != sha256(b):
            raise SystemExit(f"component file {name} differs from the scorer's read")
        comps[name] = json.loads(b.decode("utf-8"))
    return {"doc": doc, "components": comps}


# =========================================================================== 2. values (the fill's wording)
def P(text: str) -> str:
    """A pending slot in the paper (LaTeX macro defined in the header)."""
    return "\\pend{" + text + "}"


def values(pre: dict) -> tuple[dict, dict, dict, dict]:
    """(values, cases, flags, report_only) for the parts that exist before the data lock. Wording is the fill's
    (fill_paper_aias6.compute), applied to the pre-read; what only the scorer's run can write is a pending slot."""
    G, comps = pre["doc"], pre["components"]
    states, K, labels = G["gate_states"], G["K"], G["labels"]
    src = {"components": comps}
    names = FP.names
    v = {}
    commit, pdate = FP.tag_info()
    dev = FP.deviations_text()
    r_pending = not G["v1.14"]["GATE"]
    s_fallback_pending = states["S"] == "NOT_RUN" and G.get("v1.11_H1_H5") is None
    v["PAPER_DATE"] = "DRAFT before the data lock, " + datetime.now().strftime("%B %-d, %Y")
    v["PREREG_TAG"], v["PREREG_COMMIT"], v["PREREG_DATE"] = S.PREREG_TAG, commit, pdate
    v["DEV_SENTENCE"] = dev[0]
    v["DEV_S_REF"] = f"DEVIATIONS Entry {dev[2]['sentiment']}"
    v["VALIDATION_LINE"] = S.VALIDATION_LINE
    kword = VV.NUMWORD[len(K)]
    v["K_SENTENCE"] = (f"Read before the data lock, the included set has {kword} parts ({names(K)}). "
                       + P("final at the data lock, after v1.14 Stage 2"))
    v["K_CAPTION"] = "Included set $K$ as read before the data lock: " + names(K) + "."
    v["HEADLINE"] = P("headline fixed in §6.6 (class A, A$_k$, B, C or U), set by H\\_Structure after the data lock")
    v["W1_SENTENCE"] = P("W1 sentence on H\\_PC\\_N3, set by the scorer's run")
    v["S_FALLBACK_CAUSE"] = ("v1.11 issued no verdict file, because its judge stage halted under its own "
                             "pre-registered rule")
    v["W2_SENTENCE"] = ("Sentiment is not on the Preview's panel (NOT RUN), and its legacy-panel fallback is pending: "
                        + v["S_FALLBACK_CAUSE"] + ".")
    rp = " (retest pending)" if r_pending else ""
    v["R_GATE_SOURCE"] = "Stage 1 interim verdict" if r_pending else "final gate after its retest"
    v["R_RETEST"] = rp
    gw = G["v1.14"]
    v["R_GATE_SOURCE_WORD"] = f"{v['R_GATE_SOURCE']} {gw.get('GATE') or gw.get('STAGE1_VERDICT')}{rp}"
    stab_bar = getattr(S.R, "STAB_CONF", None)
    legs_txt, review, numbers = {}, [], {}
    for m in ("R", "Cov", "G"):
        parts, clauses = [], []
        legs_m = VV.component_legs(src, m)
        for leg in legs_m:
            name = leg["name"]
            label, said, kind = VV.leg_words(name)
            sym = "$\\rho$" if kind == "stab" else "$\\rho_w$"
            rs, ns, rr, raw = [], [], [], []
            for (cond, rho, n, prho, pn) in leg["stats"]:
                if rho is None:
                    continue
                raw.append(abs(float(rho)))
                rs.append(VV.r3m(rho) + (f" ({cond})" if cond else ""))
                rr.append(VV.r2m(rho) + (f" with {cond}" if cond else ""))
                numbers["/".join(map(str, prho[1:]))] = rho
                if n is not None and len(legs_m) == 1 and VV.i0(n) not in ns:
                    ns.append(VV.i0(n))
                    numbers["/".join(map(str, pn[1:]))] = n
            t = (label + ": " if label else "") + FP.esc(name)
            if rs:
                t += f", {sym} = {VV.joinand(rs)}" + (f", $n$ = {VV.joinand(ns)}" if ns and len(legs_m) == 1 else "")
            bar = (f"under the {VV.r2m(stab_bar)} stability bar" if (kind == "stab" and m == "R" and stab_bar)
                   else "between the two bars" if (kind == "sep" and raw and all(
                       S.SEP_CONF < x < S.SEP_FALS for x in raw)) else "")
            if bar and kind == "stab":
                t += f", {bar}"
            parts.append(t)
            if said:
                c = said + ((f" (rank correlation {VV.joinand(rr)}" + (f", {bar})" if bar else ")")) if rr else "")
                clauses.append(c)
        legs_txt[m] = "; ".join(parts) if parts else "the marginal leg is not named in the component files read"
        if states[m] == "MARGINAL":
            review.append(f"{VV.NAME[m]} is under review: " + (
                f"in its own study its scores {VV.joinand(clauses)}." if clauses else
                "its own study's gate was MARGINAL."))
    v["R_LEGS"], v["COV_LEGS"], v["G_LEGS"] = legs_txt["R"], legs_txt["Cov"], legs_txt["G"]
    for var in ("R_UND_CAUSE", "COV_UND_CAUSE", "G_UND_CAUSE"):
        v[var] = "the cause is not named in the component files read"
    v["S_UND_CAUSE"] = "the cause is not named in the files read"
    v["RANK_ABSTRACT"] = {
        "MARGINAL": f"Ranking{rp} is under review: its {v['R_GATE_SOURCE']} was MARGINAL, so it is reported apart "
                    f"from the included parts and counts in no verdict.",
        "PASS_RETEST_PENDING": "Ranking is included as provisional, retest pending.",
        "PASS": "Ranking is included as provisional after its final gate.",
        "FAIL": f"Ranking{rp} did not pass its {v['R_GATE_SOURCE']} and is not in the profile.",
        "UNDETERMINED": f"Ranking's {v['R_GATE_SOURCE']} was UNDETERMINED{rp}; it is not in the profile.",
        "NOT_RUN": ""}[states["R"]]
    if v["RANK_ABSTRACT"]:
        v["RANK_ABSTRACT"] += " The published score reports Ranking as part of Presence (v1.16)."
    v["RANK_DISCUSSION"] = {
        "MARGINAL": f"Ranking's place is open{rp}: its {v['R_GATE_SOURCE']} was MARGINAL ({legs_txt['R']}). It "
                    f"stands outside every structure verdict here, and its correlations with the included parts are "
                    f"descriptive only." + (" Whether it joins the profile is decided by v1.14's final gate after "
                                            "its retest, entered by dated addendum." if r_pending else "")}.get(
        states["R"], P("Ranking paragraph for this gate state"))
    for m, nm in (("P", "BRIDGE_P"), ("C", "BRIDGE_C")):
        v[nm] = f"is labelled “{labels[m]['bridge']}”"
    n112 = VV.i0(G["MQ_Join"]["expected_units"])
    pn = VV.i0(G["MQ_Parity_comparators"]["units_compared"])
    v["MQ_SENTENCE"] = (f"Before the data lock, a read-only pre-check with the scorer's own functions found that every "
                        f"unit table carried the same {n112} unit keys one to one (MQ\\_Join). Presence and Consistency "
                        f"recomputed from v0.42's files with v1.14's locked function equalled v1.14's values on all "
                        f"{pn} units it lists (MQ\\_Parity). Every hash record that chains the components' files "
                        f"agreed, and the lock record was verified (MQ\\_Lock). "
                        + P("the scorer repeats every check at the data lock"))
    mb = G["MQ_Blind"]
    v["BLIND_SENTENCE"] = ("Every $t_4$-based input was committed after the pre-registration tag (MQ\\_Blind)."
                           if mb.get("ok") is True else
                           f"Some $t_4$-based inputs were committed before the pre-registration tag "
                           f"({FP.esc(VV.joinand(mb.get('late_inputs') or []))}) (MQ\\_Blind).")
    v["DROPPED"] = FP.esc(", ".join(G["MQ_Panel"].get("dropped_S0") or []))
    src_word = {"R": f"v1.14 Stage 1 {gw.get('STAGE1_VERDICT')}; Stage 2 " + ("present" if gw.get("GATE") else
                                                                              "not yet issued"),
                "S": "no output (v1.11 issued no verdict file); no $S_{t_4}$",
                "Cov": f"v1.12 gate {G.get('v1.12_GATE')}", "G": f"v1.13 gate {G.get('v1.13_GATE')}"}
    rows = [["Presence", "AIAS 1.0 (published)", "always included", labels["P"]["label"], "yes"],
            ["Consistency", "AIAS 2.0", "always included", labels["C"]["label"], "yes"]]
    for m in ("R", "S", "Cov", "G"):
        lab = labels[m]
        shown = "yes" if lab.get("shown_in_profile") else ("under review" if lab.get("band") else "no")
        rows.append([VV.NAME[m], src_word[m], VV.STATE_WORD[states[m]], lab.get("label") or "none", shown])
    v["TABLE_GATES"] = FP.md_table(["Part", "Its own gate", "State read", "Label", "In profile"], rows,
                                   ["l", "l", "l", "l", "l"])
    v["LEAN_DISCUSSION"] = P("sentence on whether the complete-profile set leans to well-named brands (D9)")
    v["LEAN_LIMIT"] = P("limitation sentence on the complete-profile set (D9)")
    v["N_TESTS_HERE"] = P("number of S-tests and I-tests run")
    v["TABLE_D1"] = P("Table D1: score distributions per part, from the scorer's descriptives")
    v["TABLE_D9"] = P("Table D9: units by number of included parts rated, from the scorer's descriptives")
    cases = {"CASE_PANEL": "COMPLETE" if G["MQ_Panel"]["ok"] else "REDUCED", "CASE_R": states["R"],
             "CASE_S": states["S"], "CASE_COV": states["Cov"], "CASE_G": states["G"]}
    flags = {"SYNTHETIC": False, "CLASS_C_DRAFT": False, "STRUCT": False, "W2": states["S"] == "NOT_RUN",
             "S_FALLBACK_PENDING": s_fallback_pending, "RANK_SHOWN": states["R"] != "NOT_RUN", "R_PENDING": r_pending,
             "COV_REDUCED": bool(labels["Cov"].get("reduced_panel")),
             "G_REDUCED": bool(labels["G"].get("reduced_panel")), "S_SCORED": False, "ANY_FAIL_PART": False,
             "PROV_NOTE": False, "ANY_EXPLORATORY": False, "ANY_MARGINAL_PART": True, "SENS_HS_CHANGE": False,
             "R_LEG_NOTE": False, "UK_LEANS": False, "UNDER_REVIEW": bool(review)}
    rstate = {"PASS": "here it passed its own test and is in the structure test",
              "PASS_RETEST_PENDING": "here it passed its own first test and is in the structure test, retest pending",
              "MARGINAL": "here it is under review", "FAIL": "here it did not pass its own test",
              "UNDETERMINED": "here its own test could not be determined", "NOT_RUN": "here it is pending"}[states["R"]]
    report = {"REPORT_RANK_INTRO": "Ranking is reported inside Presence in the published score. This preview was "
                                   "locked a day earlier, so it still reads Ranking as its own part, and " + rstate + ".",
              "REPORT_UNDER_REVIEW": " ".join(review), "K_SENTENCE": v["K_SENTENCE"].split(" \\pend")[0]}
    return v, cases, flags, {"report": report, "numbers": numbers}


# =========================================================================== 3. paper
HEADER_ADD = ("  \\usepackage{setspace}\n  \\usepackage{xcolor}\n"
              "  \\newcommand{\\pend}[1]{\\textcolor[HTML]{B5441A}{\\textbf{[PENDING: #1]}}}\n")
TITLE_ADD = ("\\vspace{14pt}\\textcolor[HTML]{B5441A}{\\textbf{DRAFT before the data lock. Structure results are "
             "pending slots. Not results; not for release.}}\\\\\n")
STRUCT_PENDING = """## 3.3 to 3.9 Structure tests, descriptives and sensitivity analyses

\\pend{each subsection below is written by the paper fill from the scorer's outputs, which exist only after the data lock (§11.4)}

- 3.3 Presence and Consistency on the newest models (H\\_PC\\_N3): \\pend{$n$, $\\rho_w(P, C^*)$, 90\\% interval, verdict and W1 sentence}
- 3.4 Pairwise and incremental separability: \\pend{S-test table, I-test table and Figure 1}
- 3.5 Component status and H\\_Structure: \\pend{status of each member of $K$; H\\_Structure with $k$, $d$ and $u$; wording class and headline}
- 3.6 Parts under review: \\pend{descriptive correlations of the parts under review with the members of $K$}
- 3.7 The composite check: \\pend{v1.9's constraints on the mean of the parts in $K$ (descriptive)}
- 3.8 Dimensions, bridge and coverage of the profile: \\pend{D3, the D5 bridge to AIAS 2.0, the complete-profile set, D4, D6, D7 and Figure 2}
- 3.9 Sensitivity analyses: \\pend{SA to SH and the SD table}

"""
CLASS_PENDING = "\\pend{Discussion paragraph of the outcome class, selected by H\\_Structure (§6.6)}\n"
APPX_PENDING = "\n\n\\pend{Tables D2 and D7 and the list of the complete-profile set, from the scorer's descriptives}\n"


def _cut(text: str, start_marker: str, end_marker: str, include_end: bool, repl: str) -> str:
    i = text.index(start_marker)
    j = text.index(end_marker, i)
    j = j + len(end_marker) if include_end else j
    return text[:i] + repl + text[j:]


def paper_template() -> str:
    t = FP.TEMPLATE.read_text(encoding="utf-8")
    t = t.replace("  \\usepackage{setspace}\n", HEADER_ADD, 1)
    anchor = "Data and code: OSF \\texttt{ec6wh}, \\texttt{aias\\_6\\_0\\_preview}\\\\\n"
    assert anchor in t
    t = t.replace(anchor, anchor + TITLE_ADD, 1)
    t = _cut(t, "{% if STRUCT %}\n## 3.3 Presence and Consistency", "# 4. Discussion", False, STRUCT_PENDING)
    t = _cut(t, "{% switch CLASS %}", "{% endswitch %}", True, CLASS_PENDING)
    t = _cut(t, "{% if STRUCT %}\n\nTable: Rank correlations", "{% endif %}", True, APPX_PENDING)
    return t


def build_paper(v, cases, flags, out: Path) -> Path:
    md = FP.render(paper_template(), v, cases, flags)
    src = out / "aias_6_0_preview_paper_PENDING_DRAFT.md"
    src.write_text(md, encoding="utf-8")
    pdf = out / "DRAFT_aias_6_0_preview_paper_pending.pdf"
    r = subprocess.run([sys.executable, str(ROOT / "scripts/build_paper_aias6.py"), "--source", str(src),
                        "--output", str(pdf), "--watermark", DRAFT_STAMP], capture_output=True, text=True)
    print(r.stdout[-1500:], r.stderr[-1500:])
    if r.returncode != 0:
        raise SystemExit("paper build failed")
    return pdf


# =========================================================================== 4. report
PEND_R = "TBD"
PEND_WORDING = "[PENDING: wording set by the outcome]"
PENDING_VARS = ("CLASS", "PC", "UK_LEANS")


def _pending_req(x) -> bool:
    return isinstance(x, dict) and any(r.lstrip("!").split("=")[0] in PENDING_VARS for r in x.get("requires", []))


def collapse(o):
    """Alternatives that depend on an outcome only the scorer's run decides become one pending item."""
    if isinstance(o, list):
        out, done = [], False
        for x in o:
            if _pending_req(x):
                if not done:
                    y = {k: val for k, val in x.items() if k != "requires"}
                    if "text" in y:
                        y["text"] = PEND_WORDING
                    out.append(y)
                    done = True
                continue
            out.append(collapse(x))
        return out
    if isinstance(o, dict):
        return {k: collapse(val) for k, val in o.items()}
    return o


def build_report(pre, v, cases, flags, extra, out: Path) -> Path:
    import tokens_aias6 as T
    import build_report_aias6_preview as B
    import build_charts_aias6_report as CH
    G = pre["doc"]
    results = {"title": S.TITLE, "prereg_tag": S.PREREG_TAG, "MQ_Join": G["MQ_Join"],
               "validation_status_line": S.VALIDATION_LINE, "gate_states": G["gate_states"], "labels": G["labels"],
               "K": G["K"], "refs": G["refs"], "structure": {"wording_class": None},
               "created_utc": G["created_utc"], "MQ_Panel": G["MQ_Panel"]}
    src = {"results": results, "gates": G, "inputs": {}, "components": pre["components"], "profile": {"rows": []}}
    rflags = dict(flags, STRUCT=bool(G["MQ_Panel"]["ok"]))
    ctx = {"src": src, "paper": extra["report"], "cases": dict(cases), "flags": rflags, "scorer": S, "class": None}
    orig = T.resolve

    def resolve(key, c):
        try:
            return orig(key, c)
        except Exception:      # a value only the scorer's run writes
            return PEND_R
    T.resolve = resolve
    T.context = lambda outputs, synthetic=False: ctx
    for name in ("STANDFIRST", "GLANCE_NUMBERS", "SUMMARY", "INTRO", "MEASURED_PARAS", "CHARTS", "FINDINGS",
                 "SCORED_ROWS", "LIMITS", "NEXT", "CLOSING_STATEMENT"):
        setattr(B.C, name, collapse(getattr(B.C, name)))
    for item in B.C.GLANCE_NUMBERS:           # a big number only the scorer's run writes: TBD (fits the column)
        m = T.TOKEN.search(item.get("value", ""))
        if m:
            try:
                orig(m.group(1), ctx)
            except Exception:
                item["value"] = "TBD"
    charts = out / "report_charts"
    charts.mkdir(parents=True, exist_ok=True)

    class X:
        pass
    X.res, X.tok, X.synthetic, X.watermark = results, ctx, False, None
    X.charts = {k: val for k, val in T.fill_content(B.C.CHARTS, ctx).items() if val is not None}
    X.v = staticmethod(lambda key: T.resolve(key, ctx))
    CH.fig_03(X, charts)
    for key in CH.CHART_KEYS:
        if key == "report_fig_03_part_states" or key + ".pdf" not in X.charts:
            continue
        fig = CH.frame(X, key, "[PENDING: drawn from the scorer's outputs after the data lock]", 3.0)
        ax = fig.add_axes([0.05, 0.25, 0.9, 0.45])
        ax.set_xticks([]); ax.set_yticks([])
        for s in ax.spines.values():
            s.set_color("#B5441A")
        ax.text(0.5, 0.5, "PENDING CHART", color="#B5441A", fontsize=18, fontweight="bold", ha="center",
                va="center", transform=ax.transAxes)
        CH.save(X, fig, key, charts)
    res = B.build(VV.OUTDIR, charts, out / "report_tmp", synthetic=False)
    final = Path(res["output"])
    import watermark_aias6 as WM
    WM.stamp(final, final, DRAFT_STAMP)
    dst = out / ("DRAFT_" + final.name)
    final.replace(dst)
    for b in res["budget"]:
        print(f"p{b['page']:>2} {b['kind']:<40} words={b['words']!s:>4} budget={b['budget']!s:>4} "
              f"{'' if b['ok'] else 'OVER'}")
    print("pre-flight:", "PASS" if res["preflight"]["ok"] else "FAIL", res["preflight"]["problems"] or "")
    print("report pages:", res["pages"])
    return dst


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--ref", action="append", default=[], metavar="NAME=REF")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args(argv)
    refs = dict(x.split("=", 1) for x in a.ref)
    if str(a.out.resolve()).startswith(str((ROOT / "osf").resolve())):
        raise SystemExit("REFUSED: the draft is never written under osf/")
    pre = preread(refs, a.out)
    v, cases, flags, extra = values(pre)
    (a.out / "pending_values_aias6.json").write_text(json.dumps(
        {"values": v, "cases": cases, "flags": flags, "report": extra["report"],
         "numbers_from_component_files": extra["numbers"]}, indent=1, ensure_ascii=False) + "\n")
    print("gate states", pre["doc"]["gate_states"], "K", pre["doc"]["K"])
    paper = build_paper(v, cases, flags, a.out)
    report = build_report(pre, v, cases, flags, extra, a.out)
    for p in (paper, report):
        print("wrote", p, sha256(p.read_bytes()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
