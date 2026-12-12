#!/usr/bin/env python3
"""
cost_t6_r2.py -- AIAS(TM) t6 repeat wave (provisional v0.47), pre-registration DRAFT r2, cost section. Sends nothing;
no model is called. Reads t4's recorded usage (usage fields only) through the r1 script cost_t6_draft.py (which wraps
the locked t5 cost code at tag v0.45-prereg-r1) and changes what r2 changes:

  (1) Google's slot is gemini-4-carbon (Gemini 4 Argon is deprecated; requests route to Carbon from 2026-12-15).
      Argon's line is re-estimated with the measured Carbon/Argon price-and-token ratios of v0.49 r4
      (osf/v49/prereg/cost_carbon_r4_out.txt at tag v0.49-prereg-r1, commit 781d72ea): 1.827 central and 1.895 high.
      The ratios were measured on 12 search-OFF calls (v0.49's length check, 2026-12-08). The search-ON ratio is
      unmeasured, so Method B carries the S0 ratio to the token part of the S1 blocks and leaves the search fees
      unchanged (as v0.49's OPT_S1 line does), and a sensitivity row brackets it.
        Method A  the ratio on the whole Google line (search fees included): reproduces study v1.34's $82.91 / $170.15.
        Method B  the ratio on the token part only, search fee ($0.014 per grounding query, as the ledger charges it,
                  free monthly queries ignored) unchanged. The r2 estimate.
  (2) Block order: 4x (the two extra arms) after block 7 (study v1.34's request D6).
  (3) Options for the budget (r2 section 4.5 / 11), each with its cost and its effect on the locked dependents.
  r3 (2026-12-12): Pablo chose R2-D (Google search-on calls dropped, Google S0 kept); the first design in the JSON
  ("D6 r3") is that design and `blocks_r3` / `guard_r3` hold its blocks and guard. Outputs for r3: cost_estimate_t6_r3.json/.txt.
The r1 figures for the N3 pair, GPT-6.2 Astra (proxy) and Claude Opus 5.5 are unchanged (cost_t6_draft.py).
Usage: python3 osf/t6_draft/scripts/cost_t6_r2.py [--json OUT] [--txt OUT]
"""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cost_t6_draft as R1          # noqa: E402  (r1 wrapper of the locked t5 cost code)

BG, RE = R1.BG, R1.RE
RATIO_CENTRAL, RATIO_HIGH = 1.827, 1.895      # v0.49 r4, search-off, measured 2026-12-08 (12 Carbon calls)
SEARCH_FEE = BG.SEARCH_FEE["google"]          # $0.014 per grounding query
ARGON = "gemini-4-argon"
RESERVE = BG.JUDGE_RESERVE_USD


def google_cells(est):
    cells = est["cells"]
    out = {}
    for label, *_ in RE.BLOCKS:
        c = cells[f"{ARGON}|{label}"]
        fee = c["n_searches"] * SEARCH_FEE
        tok = c["t5_central_usd"] - fee
        share = tok / c["t5_central_usd"] if c["t5_central_usd"] else 0.0
        out[label] = {"calls": c["calls"], "argon_central": c["t5_central_usd"], "argon_high": c["t5_high_usd"],
                      "searches": c["n_searches"], "fee": fee, "token_central": tok, "token_share": share,
                      "thinking_tokens": c["thinking_tokens"], "output_tokens": c["output_tokens"]}
    return out


def carbon_line(g, method, s1_factor=1.0, rc=RATIO_CENTRAL, rh=RATIO_HIGH):
    """Carbon cost of one Google block. s1_factor multiplies the S0 ratio on the S1 blocks (sensitivity only)."""
    if method == "A":
        return g["argon_central"] * rc * s1_factor if g["searches"] else g["argon_central"] * rc, \
            g["argon_high"] * rh * s1_factor if g["searches"] else g["argon_high"] * rh
    f = s1_factor if g["searches"] else 1.0
    tok_h = g["argon_high"] * g["token_share"]
    return g["token_central"] * rc * f + g["fee"], tok_h * rh * f + (g["argon_high"] - tok_h)


def build(est, gpt, o, method, s1_factor=1.0, drop=(), order="r2"):
    """Blocks in collection order with cumulative cost (incl. the judge reserve). drop: subset of
    {"gpt62", "opus", "google_s1"}."""
    g = google_cells(est)
    rows = []
    for r in est["blocks"]:
        lab = r["block"]
        gc, gh = carbon_line(g[lab], method, s1_factor)
        if "google_s1" in drop and lab[0] in "567":
            gc = gh = 0.0
        rows.append({"block": lab, "calls": r["calls"] - (g[lab]["calls"] if "google_s1" in drop and lab[0] in "567" else 0),
                     "central": r["central"] - g[lab]["argon_central"] + gc,
                     "high": r["high"] - g[lab]["argon_high"] + gh,
                     "google_central": gc, "google_high": gh})
    b0 = R1.sums(gpt["blocks"], "123")
    ob = o["B S0 x3 (90 calls)"]
    arm = {"calls": 0, "central": 0.0, "high": 0.0}
    if "gpt62" not in drop:
        arm = {"calls": arm["calls"] + b0["calls"], "central": arm["central"] + b0["central"], "high": arm["high"] + b0["high"]}
    if "opus" not in drop:
        arm = {"calls": arm["calls"] + ob["calls"], "central": arm["central"] + ob["central"], "high": arm["high"] + ob["high"]}
    if arm["calls"]:
        x = {"block": "4x extra arms B-S0 x3", **arm, "google_central": 0.0, "google_high": 0.0}
        rows = rows + [x] if order == "r2" else rows[:4] + [x] + rows[4:]
    for lvl in ("central", "high"):
        cum = RESERVE
        for r in rows:
            cum += r[lvl]
            r[f"cum_{lvl}"] = cum
    return rows


def guard(rows):
    out = {}
    for lvl in ("central", "high"):
        pause = next((r["block"] for r in rows if r[f"cum_{lvl}"] >= BG.PAUSE_AT_USD), None)
        stop = next((r["block"] for r in rows if r[f"cum_{lvl}"] >= BG.BUDGET_CAP_USD), None)
        b5 = next(r for r in rows if r["block"].startswith("5 "))
        proj = b5[f"cum_{lvl}"] + 2 * b5[lvl]
        out[lvl] = {"total": rows[-1][f"cum_{lvl}"], "pause_80_in_block": pause, "hard_stop_100_in_block": stop,
                    "after_block_5": b5[f"cum_{lvl}"], "projected_after_block_5": proj, "projection_pauses": proj > BG.BUDGET_CAP_USD}
    return out


def totals(rows):
    return rows[-1]["cum_central"], rows[-1]["cum_high"]


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", default=None)
    ap.add_argument("--txt", default=None)
    a = ap.parse_args(argv)
    lines = RE.usage_lines(RE.read_t4_bytes())
    RE.T5_DATE = R1.T6_DATE
    est = RE.estimate(lines)
    gpt = R1.gpt62_proxy(lines)
    o = R1.opus_current_arm()
    L = [f"t6 price date {R1.T6_DATE[:10]}; judge reserve ${RESERVE:.2f}; Carbon/Argon ratio {RATIO_CENTRAL} central, "
         f"{RATIO_HIGH} high (v0.49 r4, search-off only; search-on unmeasured)",
         f"t4 raw re-priced on its own dates: ${est['checks']['recorded_calls_usd']:.4f} recorded, max line diff "
         f"{est['checks']['max_abs_recorded_minus_repriced_t4']:.2e}"]

    # r1 reproduction (Argon rates, 4x before block 5) and the v1.34 figures (Method A)
    b0 = R1.sums(gpt["blocks"], "123")
    ob = o["B S0 x3 (90 calls)"]
    r1c = est["totals"]["central_with_reserve"] + b0["central"] + ob["central"]
    r1h = est["totals"]["high_with_reserve"] + b0["high"] + ob["high"]
    L.append("\n== reproduction of the r1 estimate (Argon rates, 4x before block 5) and of study v1.34's Carbon figures")
    L.append(f"  r1 as drafted (Argon): ${r1c:.2f} central / ${r1h:.2f} high (r1 text: $77.62 / $161.45)")
    ma = build(est, gpt, o, "A", 1.0, order="r1")
    L.append(f"  Method A, ratio on the whole Google line, r1 order: ${totals(ma)[0]:.2f} / ${totals(ma)[1]:.2f} "
             f"(study v1.34 section 11: $82.91 / $170.15)")

    # r2 estimate, Method B, 4x last
    rows = build(est, gpt, o, "B")
    gd = guard(rows)
    L.append("\n== r2 estimate: Method B (token part x ratio, search fee unchanged), block 4x last; cumulative incl. reserve")
    for r in rows:
        L.append(f"  {r['block']:22s} {r['calls']:4d}  ${r['central']:6.2f} / ${r['high']:6.2f}   cum "
                 f"${r['cum_central']:6.2f} / ${r['cum_high']:6.2f}   (Google ${r['google_central']:.2f} / ${r['google_high']:.2f})")
    for lvl, v in gd.items():
        L.append(f"  {lvl}: total ${v['total']:.2f}; $80 pause in block {v['pause_80_in_block']}; $100 reached in block "
                 f"{v['hard_stop_100_in_block']}; after block 5 ${v['after_block_5']:.2f}, projected ${v['projected_after_block_5']:.2f} -> "
                 f"{'PAUSE' if v['projection_pauses'] else 'no pause'}")
    ga = build(est, gpt, o, "A")
    L.append(f"  Method A, block 4x last: ${totals(ga)[0]:.2f} / ${totals(ga)[1]:.2f} (same total as r1 order; only the order differs)")

    # Google lines
    gs = google_cells(est)
    s0 = sum(gs[k]["argon_central"] for k in gs if k[0] in "1234")
    s1 = sum(gs[k]["argon_central"] for k in gs if k[0] in "567")
    fee = sum(gs[k]["fee"] for k in gs)
    L.append(f"\n== Google line at Argon rates (r1): S0 ${s0:.2f}, S1 ${s1:.2f} (of which search fees ${fee:.2f}, "
             f"{sum(gs[k]['searches'] for k in gs)} grounding queries at ${SEARCH_FEE}); total ${s0 + s1:.2f}")
    for lab, v in gs.items():
        L.append(f"  {lab:14s} {v['calls']:3d} calls  Argon ${v['argon_central']:.2f} / ${v['argon_high']:.2f}  searches {v['searches']}  "
                 f"thinking tokens {v['thinking_tokens']:,}")
    car_c = sum(carbon_line(gs[k], "B")[0] for k in gs)
    car_h = sum(carbon_line(gs[k], "B")[1] for k in gs)
    L.append(f"  Carbon, Method B: ${car_c:.2f} / ${car_h:.2f}")

    # S1 ratio sensitivity (Method B, central)
    L.append("\n== search-on ratio sensitivity (Method B; S0 ratio held at the measured value)")
    sens = {}
    for f in (1.0, 1.5, 2.0):
        rr = build(est, gpt, o, "B", f)
        sens[f] = totals(rr)
        L.append(f"  S1 token ratio = {f} x measured: ${totals(rr)[0]:.2f} / ${totals(rr)[1]:.2f}; $80 pause in "
                 f"{guard(rr)['central']['pause_80_in_block']} (central)")

    # options
    opts = {
        "R2-A keep the design (pause $80, cap $100); block 4x last": ([], ""),
        "R2-B drop GPT-6.2 Astra's arm (keep Claude Opus 5.5's)": (["gpt62"], ""),
        "R2-C drop both extra arms (t5's design on the t6 panel)": (["gpt62", "opus"], ""),
        "R2-D drop Google's search-on calls (blocks 5-7, 90 Carbon calls)": (["google_s1"], ""),
        "R2-E R2-C and R2-D together": (["gpt62", "opus", "google_s1"], ""),
    }
    L.append("\n== options (Method B, block 4x last; central / high incl. reserve; first block reaching $80 at central)")
    results = {}
    for name, (drop, _) in opts.items():
        rr = build(est, gpt, o, "B", 1.0, drop)
        gg = guard(rr)
        results[name] = {"central": totals(rr)[0], "high": totals(rr)[1], "calls": sum(r["calls"] for r in rr),
                         "pause_central": gg["central"]["pause_80_in_block"], "pause_high": gg["high"]["pause_80_in_block"],
                         "stop_high": gg["high"]["hard_stop_100_in_block"], "drop": list(drop)}
        L.append(f"  {name:70s} {results[name]['calls']:5d} calls  ${totals(rr)[0]:7.2f} / ${totals(rr)[1]:7.2f}   pause: "
                 f"{gg['central']['pause_80_in_block']} (central), {gg['high']['pause_80_in_block']} (high); $100 at high in "
                 f"{gg['high']['hard_stop_100_in_block']}")
    L.append("  saved by dropping Google's search-on calls: "
             f"${totals(build(est, gpt, o, 'B'))[0] - totals(build(est, gpt, o, 'B', 1.0, ['google_s1']))[0]:.2f} central / "
             f"${totals(build(est, gpt, o, 'B'))[1] - totals(build(est, gpt, o, 'B', 1.0, ['google_s1']))[1]:.2f} high")
    text = "\n".join(L) + "\n"
    print(text, end="")   # r3 block is appended below
    rd = build(est, gpt, o, "B", 1.0, ["google_s1"])
    gd_d = guard(rd)
    L2 = ["\n== r3 DESIGN (decided 2026-12-12, R2-D): Google's search-on calls dropped, Google's S0 calls kept; block 4x last; Method B"]
    for r in rd:
        L2.append(f"  {r['block']:22s} {r['calls']:4d}  ${r['central']:6.2f} / ${r['high']:6.2f}   cum "
                  f"${r['cum_central']:6.2f} / ${r['cum_high']:6.2f}   (Google ${r['google_central']:.2f} / ${r['google_high']:.2f})")
    for lvl, v in gd_d.items():
        L2.append(f"  {lvl}: total ${v['total']:.2f}; $80 pause in block {v['pause_80_in_block']}; $100 reached in block "
                  f"{v['hard_stop_100_in_block']}; after block 5 ${v['after_block_5']:.2f}, projected ${v['projected_after_block_5']:.2f} -> "
                  f"{'PAUSE' if v['projection_pauses'] else 'no pause'}")
    L2.append(f"  calls {sum(r['calls'] for r in rd)}; the Carbon search-on ratio does not enter (no Carbon search-on call)")
    text = text + "\n".join(L2) + "\n"
    print("\n".join(L2))
    designs = {"D6 r3: N3 with Carbon S0 only (R2-D) + extra arms, 4x last, Method B": {"central": totals(rd)[0], "high": totals(rd)[1]},
               "D5 r2: N3 (Carbon) + extra arms, 4x last, Method B": {"central": totals(rows)[0], "high": totals(rows)[1]},
               "Method A (v1.34's method), whole Google line x ratio": {"central": totals(ga)[0], "high": totals(ga)[1]},
               "r1 as drafted (Argon)": {"central": r1c, "high": r1h}}
    res = {"t6_price_date": R1.T6_DATE, "judge_reserve_usd": RESERVE, "ratios": {"central": RATIO_CENTRAL, "high": RATIO_HIGH,
           "source": "osf/v49/prereg/cost_carbon_r4_out.txt at v0.49-prereg-r1 (commit 781d72ea); 12 search-off Carbon calls"},
           "search_on_ratio": "unmeasured; Method B carries the S0 ratio to the token part of S1 and keeps the search fee",
           "search_fee_per_query_usd": SEARCH_FEE, "designs": designs, "blocks_r2": rows, "guard_r2": gd, "blocks_r3": rd, "guard_r3": gd_d,
           "google_cells_argon": gs, "options": results,
           "s1_ratio_sensitivity": {str(k): {"central": v[0], "high": v[1]} for k, v in sens.items()},
           "source_scripts": ["osf/t6_draft/scripts/cost_t6_draft.py", "osf/v45/scripts/reestimate_t4_v0_45.py",
                              "osf/v45/scripts/cost_estimate_v0_45.py", "osf/v45/scripts/budget_v0_45.py"]}
    if a.json:
        Path(a.json).write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    if a.txt:
        Path(a.txt).write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
