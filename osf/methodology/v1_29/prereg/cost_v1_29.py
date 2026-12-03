"""v1.29 (proposed) cost estimate: Coverage situation-set sensitivity, #32b. DRAFT r1 (r0 at commit 44291c5).

Every number is an estimate. It is built from v1.26's locked cost record
(prereg/cost_v1_26.json at tag v1.26-prereg-r1), which measured Paper A's
recorded usage on the same 75 probes per model and priced it at the vendor
prices read on 2026-12-03. Nothing here calls a model or the network.

Design priced (section 6 of the draft):
  panel N3 = claude-fable-5-2, gpt-6-astra, gemini-4-argon (Paper A's primary panel)
  per model and run: 70 CEP probes of Paper A's set (arm P0) + 70 CEP probes of
  the parallel set (arm P1) + 5 situation-free controls (C0, shared) = 145 probes
  3 runs -> 435 calls per model, 1,305 calls in all
  set building (after the lock tag and the OSF anchor, before any collection call; section 3.1): author model
  gpt-6.2-sol and checker claude-sonnet-5-5, at most 3 rounds per category of one author call and one checker call
  (15 + 15 calls at most), then at most 5 same-situation calls by the checker model: 35 calls at most (r1, B2)

Usage: python3 -I cost_v1_29.py <cost_v1_26.json> <out.json>
"""
import json
import sys

PANEL = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-argon"]
PROBES_PER_RUN = 70 + 70 + 5
RUNS = 3
CALLS_PER_MODEL = PROBES_PER_RUN * RUNS          # 435
RESEND_FACTOR_HIGH = 1.10                         # v0.45 section 4.5 rule, as v1.26
PRICES = {                                        # US$ per 1M tokens (in, out), read 2026-12-03 (v1.26 record)
    "claude-fable-5-2": (8.0, 40.0),
    "gpt-6-astra": (10.0, 50.0),
    "gemini-4-argon": (4.0, 20.0),
}
WORST_IN, WORST_OUT = 200, 16384                  # v1.26's worst case per request
# Set construction (assumptions, labelled): GPT-6.2 Sol $2/$10 (v1.26 model_verification
# record, OpenAI pricing page read 2026-12-03); Claude Sonnet 5.5 $2/$10 (CLAUDE.md price
# list of 2026-11-10; to re-read at r1).
CONSTRUCTION = {
    "author_gpt-6.2-sol": {"price": (2.0, 10.0), "calls_central": 5, "calls_max": 15,
                           "tokens_in": 2500, "tokens_out_central": 2500},
    "checker_claude-sonnet-5-5": {"price": (2.0, 10.0), "calls_central": 5, "calls_max": 15,
                                  "tokens_in": 3000, "tokens_out_central": 1500},
    "same_situation_claude-sonnet-5-5": {"price": (2.0, 10.0), "calls_central": 5, "calls_max": 5,
                                         "tokens_in": 2000, "tokens_out_central": 1000},
}
CONSTRUCTION_WORST_IN = 4000                      # the set builder's guard reserve per request (r1)
CAP_USD = 50.0
PAUSE_USD = 48.0                                  # r1 (review S9): above the high estimate, below the hard stop


def usd(price, tin, tout):
    return (tin * price[0] + tout * price[1]) / 1e6


def main(src, out_path):
    v126 = json.load(open(src))
    rows = {r["model"]: r for r in v126["table"]}
    table = []
    for m in PANEL:
        r = rows[m]
        central = r["mean_usd_per_call"] * CALLS_PER_MODEL
        high = r["p90_usd_per_call"] * CALLS_PER_MODEL * RESEND_FACTOR_HIGH
        worst = usd(PRICES[m], WORST_IN, WORST_OUT) * CALLS_PER_MODEL
        table.append({"model": m, "calls": CALLS_PER_MODEL,
                      "mean_usd_per_call_v126": r["mean_usd_per_call"],
                      "p90_usd_per_call_v126": r["p90_usd_per_call"],
                      "central_usd": round(central, 2), "high_usd": round(high, 2),
                      "worst_usd": round(worst, 2)})
    cons = []
    for name, c in CONSTRUCTION.items():
        central = c["calls_central"] * usd(c["price"], c["tokens_in"], c["tokens_out_central"])
        worst = c["calls_max"] * usd(c["price"], CONSTRUCTION_WORST_IN, WORST_OUT)
        cons.append({"step": name, "central_usd": round(central, 2), "worst_usd": round(worst, 2),
                     "assumption": c})
    coll_c = sum(t["central_usd"] for t in table)
    coll_h = sum(t["high_usd"] for t in table)
    coll_w = sum(t["worst_usd"] for t in table)
    cons_c = sum(c["central_usd"] for c in cons)
    cons_w = sum(c["worst_usd"] for c in cons)
    # Guard if every request ended at the cap: construction at its worst, then the
    # collection's calls sent round-robin over the 3 models.
    spent, n, pause_after, stop_after = cons_w, 0, None, None
    while True:
        nxt = usd(PRICES[PANEL[n % 3]], WORST_IN, WORST_OUT)
        if pause_after is None and spent + nxt > PAUSE_USD:
            pause_after = n
        if spent + nxt > CAP_USD:
            stop_after = n
            break
        spent += nxt
        n += 1
    # Not chosen (choice 5): a newest-flagship arm, GPT-6.2 Astra on the same 435 calls,
    # priced as v1.26 priced it (GPT-6 Astra tokens; high doubled) and scaled to 435 calls.
    nf = rows["gpt-6.2-astra"]
    nf_arm = {"model": "gpt-6.2-astra", "calls": CALLS_PER_MODEL,
              "central_usd": round(nf["central_usd"] * CALLS_PER_MODEL / v126["calls_per_model"], 2),
              "high_usd": round(nf["high_usd"] * CALLS_PER_MODEL / v126["calls_per_model"], 2)}
    # Not chosen (choice 4, alternative): drop arm P0 and use v1.26's W0 answers instead;
    # per model 70 P1 + 5 C0 probes x 3 runs = 225 calls.
    calls_no_p0 = (70 + 5) * RUNS
    no_p0 = {"calls_per_model": calls_no_p0,
             "central_usd": round(sum(rows[m]["mean_usd_per_call"] * calls_no_p0 for m in PANEL) + cons_c, 2),
             "high_usd": round(sum(rows[m]["p90_usd_per_call"] * calls_no_p0 * RESEND_FACTOR_HIGH for m in PANEL) + cons_w, 2)}
    out = {"phase": "v1.29 (proposed)", "draft": "r1", "label": "ESTIMATE",
           "pause_minus_high_usd": round(PAUSE_USD - (coll_h + cons_w), 2),
           "construction_calls_max": sum(c["calls_max"] for c in CONSTRUCTION.values()),
           "nf_arm_not_chosen": nf_arm,
           "variant_without_P0_not_chosen": no_p0,
           "runtime_hours_estimate": round(1.36 * CALLS_PER_MODEL / 225, 2),
           "runtime_basis": "Paper A's slowest model: 1.36 hours for 225 calls (v1.26 section 6.2)",
           "basis": "v1.26 cost_v1_26.json (Paper A usage on the same 75 probes, prices read 2026-12-03)",
           "calls_per_model": CALLS_PER_MODEL, "calls_total": CALLS_PER_MODEL * len(PANEL),
           "collection": table, "construction": cons,
           "total": {"central_usd": round(coll_c + cons_c, 2), "high_usd": round(coll_h + cons_w, 2),
                     "worst_usd": round(coll_w + cons_w, 2),
                     "note": "high = collection high + construction worst (every construction call at the output cap)"},
           "cap_usd": CAP_USD, "pause_usd": PAUSE_USD,
           "worst_usd_per_call": {m: round(usd(PRICES[m], WORST_IN, WORST_OUT), 4) for m in PANEL},
           "guard_if_every_call_at_cap": {"construction_reserved_usd": round(cons_w, 2),
                                          "pause_after_calls": pause_after, "stop_after_calls": stop_after}}
    with open(out_path, "w") as fh:
        json.dump(out, fh, indent=1)
        fh.write("\n")
    print(json.dumps(out["total"]))
    print("per model:", [(t["model"], t["central_usd"], t["high_usd"], t["worst_usd"]) for t in table])
    print("construction:", [(c["step"], c["central_usd"], c["worst_usd"]) for c in cons])
    print("guard:", out["guard_if_every_call_at_cap"], "worst per call:", out["worst_usd_per_call"])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
