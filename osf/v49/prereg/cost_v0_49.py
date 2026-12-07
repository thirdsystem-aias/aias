"""v0.49 (Full study list #63) cost estimate, DRAFT r1. No network, no model call.

Basis: v0.40's recorded usage on its 32 recommendation probes, current arm
(v40_raw.jsonl at tag v0.40-acquisition-locked), re-priced at the prices the
program read on 2026-12-03 (v1.26 prereg section 6.1) and its Nov 10 batch list.

Usage: python3 -I cost_v0_49.py <v40_raw.jsonl> <out.json>

Central = mean recorded per-call cost, re-priced, x calls.
High    = 90th percentile per-call cost, re-priced, x calls x 1.10 (re-sends,
          v0.45 section 4.5 rule as used by v1.26); GPT-6.2 Astra has no record,
          so it uses GPT-6 Astra's tokens and doubles them in the high case (v1.26).
Worst   = every call at the 16,384-token output cap (search fees excluded).
"""
import hashlib
import json
import sys

# US$ per token. v0.40 collection prices (used to re-price recorded costs) and
# the prices for v0.49 (read 2026-12-03 in v1.26 section 6.1; Fable batch from
# CLAUDE.md "Collection budget", prices read Nov 10, 2026). Re-read at the lock.
V40 = {"claude-fable-5-2": (4e-6, 20e-6), "gpt-6-astra": (10e-6, 50e-6), "gemini-4-argon": (2e-6, 10e-6)}
NOW = {"claude-fable-5-2": (4e-6, 20e-6), "gpt-6.2-astra": (8e-6, 40e-6), "gemini-4-argon": (4e-6, 20e-6)}
FEE = {"claude-fable-5-2": 0.010, "gpt-6-astra": 0.010, "gemini-4-argon": 0.014}  # per search
PROXY = {"claude-fable-5-2": "claude-fable-5-2", "gpt-6.2-astra": "gpt-6-astra", "gemini-4-argon": "gemini-4-argon"}
CAP = 16384
# r1: a repository-relative label, never the path the file was read from (R13 S8). The hash is the identity.
INPUT_LABEL = "osf/v40/data/v40_raw.jsonl @ tag v0.40-acquisition-locked"


def p90(xs):
    xs = sorted(xs)
    k = 0.9 * (len(xs) - 1)
    f = int(k)
    c = min(f + 1, len(xs) - 1)
    return xs[f] + (xs[c] - xs[f]) * (k - f)


def repriced(rec, new_model):
    """Re-price one recorded call: token part scaled to the new prices, search fees unchanged."""
    old = rec["model_requested"]
    n_s = ((rec.get("search") or {}).get("n_searches") or 0) if rec["condition"] == "S1" else 0
    fee = n_s * FEE[old]
    token_part = max(rec["cost_usd"] - fee, 0.0)
    pin_o, pout_o = V40[old]
    pin_n, pout_n = NOW[new_model]
    # recorded token part is in*pin_o + out*pout_o (+ thinking for Argon); both prices scale
    # by the same factor for every model here (ratio in:out = 1:5 before and after)
    factor = pout_n / pout_o
    return token_part * factor + fee


def main(raw, out):
    sha = hashlib.sha256(open(raw, "rb").read()).hexdigest()
    recs = [json.loads(l) for l in open(raw)]
    base = {}
    for m_new, m_old in PROXY.items():
        for cond in ("S0", "S1"):
            rs = [r for r in recs if r.get("arm") == "C" and r.get("kind") == "recommendation"
                  and r.get("status") == "ok" and r["model_requested"] == m_old and r["condition"] == cond]
            costs = [repriced(r, m_new) for r in rs]
            central = sum(costs) / len(costs)
            high = p90(costs) * (2.0 if m_new == "gpt-6.2-astra" else 1.0)
            base[(m_new, cond)] = {"n_records": len(rs), "central": central, "high": high}
    designs = {
        "MAIN_S0": {"desc": "P0: 32 v0.40 recommendation probes x 5 runs; neutral preamble Q0 + 4 personas: 5 x 12 generic probes x 5 runs; search off",
                    "calls_per_model": 32 * 5 + 5 * 12 * 5, "cond": "S0"},
        "OPT_S1": {"desc": "option: P0 32 probes x 1 run with each provider's own search on",
                   "calls_per_model": 32, "cond": "S1"},
        "OPT_CEP": {"desc": "option (only with the survey): 28 CEP probes (14 per category) x 5 runs, search off",
                    "calls_per_model": 28 * 5, "cond": "S0"},
    }
    result = {"input": INPUT_LABEL, "input_sha256": sha, "prices_per_token": NOW, "search_fee": FEE, "designs": {}}
    for name, d in designs.items():
        rows, tc, th, tw = [], 0.0, 0.0, 0.0
        for m in NOW:
            b = base[(m, d["cond"])]
            n = d["calls_per_model"]
            c = b["central"] * n
            h = b["high"] * n * 1.10
            w = (200 * NOW[m][0] + CAP * NOW[m][1]) * n
            rows.append({"model": m, "calls": n, "usage_records": b["n_records"],
                         "per_call_central": round(b["central"], 5), "per_call_high": round(b["high"], 5),
                         "central": round(c, 2), "high": round(h, 2), "worst_at_cap": round(w, 2)})
            tc, th, tw = tc + c, th + h, tw + w
        result["designs"][name] = {"desc": d["desc"], "calls": 3 * d["calls_per_model"], "rows": rows,
                                   "central": round(tc, 2), "high": round(th, 2), "worst_at_cap": round(tw, 2)}
        print(f"{name}: {3 * d['calls_per_model']} calls, central ${tc:.2f}, high ${th:.2f}, worst ${tw:.2f}")
        for r in rows:
            print("   ", r)
    json.dump(result, open(out, "w"), indent=2)
    print("input sha256", sha)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
