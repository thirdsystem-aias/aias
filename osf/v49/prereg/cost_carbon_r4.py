"""v0.49 DRAFT r4: Google line re-estimated for Gemini 4 Carbon. No network, no model call.

Why: Gemini 4 Argon is deprecated (vendor read 2026-12-08, prices_read_2026-12-08.json and
osf/v49/DEVIATIONS.md model note); the Google model of v0.49 becomes gemini-4-carbon. Argon's
v0.40 usage no longer describes the Google line, so this script re-estimates it from the 12
Carbon records of the pre-lock length check (journal of 2026-12-08), scaled to the MAIN design
exactly as cost_v0_49.py scales a model's per-call costs (central = mean per-call cost x calls;
high = 90th percentile per-call cost x calls x 1.10). Fable 5.2 and GPT-6.2 Astra lines are
taken unchanged from cost_v0_49.json (pinned; cost_v0_49.py is not edited).

OPT_S1 has no Carbon search-on record. Its Google line is v0.40's Argon search-on records,
re-priced by cost_v0_49.repriced(), with the token part (search fees unchanged) multiplied by
the Carbon/Argon ratio observed at S0: central ratio for central, high ratio for high.

Usage: python3 -I cost_carbon_r4.py <v40_raw.jsonl> > cost_carbon_r4_out.txt
(run from this directory; v40_raw.jsonl = git show v0.40-acquisition-locked:osf/v40/data/v40_raw.jsonl)
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cost_v0_49 as base  # noqa: E402  (pinned module; only p90, repriced, FEE are used)

JOURNAL = os.path.join(HERE, "length_check", "out", "length_check_journal_2026-12-08.jsonl")
PRICES = os.path.join(HERE, "length_check", "prices_read_2026-12-08.json")
COSTJ = os.path.join(HERE, "cost_v0_49.json")
SUMMARY = os.path.join(HERE, "length_check", "out", "length_check_summary_2026-12-08.json")
N_MAIN = 32 * 5 + 5 * 12 * 5  # 460 calls per model, as cost_v0_49.py MAIN_S0
N_S1 = 32
CAP = 16384
PAUSE, HARD = 80.0, 100.0


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def main(v40_raw):
    prices = json.load(open(PRICES))["models"]
    pin = prices["gemini-4-carbon"]["input_usd_per_m"] / 1e6
    pout = prices["gemini-4-carbon"]["output_usd_per_m"] / 1e6
    recs = [json.loads(l) for l in open(JOURNAL)]
    recs = [r for r in recs if r.get("type") == "record"]
    print("journal", os.path.relpath(JOURNAL, HERE), "sha256", sha(JOURNAL), "records", len(recs))
    print("prices", os.path.relpath(PRICES, HERE), "sha256", sha(PRICES),
          "carbon $/1M in/out", prices["gemini-4-carbon"]["input_usd_per_m"], prices["gemini-4-carbon"]["output_usd_per_m"])
    print("summary", os.path.relpath(SUMMARY, HERE), "sha256", sha(SUMMARY))
    print("v40_raw sha256", sha(v40_raw))

    # 1. Token maxima per model (length evidence)
    for m in ("claude-fable-5-2", "gpt-6.2-astra", "gemini-4-carbon"):
        rs = [r for r in recs if r["model"] == m]
        outs = [r["usage"]["output_tokens"] for r in rs]
        ths = [r["usage"]["thinking_tokens"] or 0 for r in rs]
        sums = [o + t for o, t in zip(outs, ths)]
        fin = sorted(set(r["finish_reason"] for r in rs))
        print(f"tokens {m}: n={len(rs)} max_output={max(outs)} max_thinking={max(ths)} "
              f"max_output_plus_thinking={max(sums)} share_of_16384={max(sums) / CAP:.3f} finish={fin}")

    # 2. Carbon per-call cost from tokens (thinking billed as output); check against journal
    carbon = [r for r in recs if r["model"] == "gemini-4-carbon"]
    costs = []
    for r in carbon:
        u = r["usage"]
        c = u["input_tokens"] * pin + (u["output_tokens"] + (u["thinking_tokens"] or 0)) * pout
        assert abs(c - r["cost_usd"]) < 1e-6, (r["call_id"], c, r["cost_usd"])
        costs.append(c)
    c_central = sum(costs) / len(costs)
    c_high = base.p90(costs)
    print(f"carbon 12 records: sum ${sum(costs):.4f} (journal check ok); per-call mean ${c_central:.5f}; per-call p90 ${c_high:.5f}")

    # 3. Argon S0 baseline from v0.40 (reproduces cost_v0_49.json) and the ratio
    raw = [json.loads(l) for l in open(v40_raw)]

    def argon(cond):
        rs = [r for r in raw if r.get("arm") == "C" and r.get("kind") == "recommendation"
              and r.get("status") == "ok" and r["model_requested"] == "gemini-4-argon" and r["condition"] == cond]
        return rs, [base.repriced(r, "gemini-4-argon") for r in rs]

    _, a0 = argon("S0")
    a_central, a_high = sum(a0) / len(a0), base.p90(a0)
    r_c, r_h = c_central / a_central, c_high / a_high
    print(f"argon S0 (v0.40, {len(a0)} records): per-call mean ${a_central:.5f}; p90 ${a_high:.5f}")
    print(f"carbon/argon ratio: central {r_c:.3f}; high {r_h:.3f}")

    # 4. MAIN
    g_c, g_h = c_central * N_MAIN, c_high * N_MAIN * 1.10
    g_w = (200 * pin + CAP * pout) * N_MAIN
    cj = json.load(open(COSTJ))["designs"]
    other = [r for r in cj["MAIN_S0"]["rows"] if r["model"] != "gemini-4-argon"]
    m_c = sum(r["central"] for r in other) + g_c
    m_h = sum(r["high"] for r in other) + g_h
    m_w = sum(r["worst_at_cap"] for r in other) + g_w
    for r in other:
        print(f"MAIN {r['model']}: {r['calls']} calls, central ${r['central']:.2f}, high ${r['high']:.2f} (cost_v0_49.json, unchanged)")
    print(f"MAIN gemini-4-carbon: {N_MAIN} calls, central ${g_c:.2f}, high ${g_h:.2f}, worst ${g_w:.2f}")
    print(f"MAIN total: {3 * N_MAIN} calls, central ${m_c:.2f}, high ${m_h:.2f}, worst ${m_w:.2f}")
    print(f"MAIN high margin under ${HARD:.0f} cap: ${HARD - m_h:.2f}; under ${PAUSE:.0f} pause: ${PAUSE - m_h:.2f}")

    # 5. OPT_S1
    rs1, _ = argon("S1")
    s_c_list, s_h_list = [], []
    for r in rs1:
        n_s = (r.get("search") or {}).get("n_searches") or 0
        fee = n_s * base.FEE["gemini-4-argon"]
        tok = base.repriced(r, "gemini-4-argon") - fee
        s_c_list.append(tok * r_c + fee)
        s_h_list.append(tok * r_h + fee)
    s_c = sum(s_c_list) / len(s_c_list) * N_S1
    s_h = base.p90(s_h_list) * N_S1 * 1.10
    other1 = [r for r in cj["OPT_S1"]["rows"] if r["model"] != "gemini-4-argon"]
    o_c = sum(r["central"] for r in other1) + s_c
    o_h = sum(r["high"] for r in other1) + s_h
    print(f"OPT_S1 gemini-4-carbon (Argon S1 records x ratio, {len(rs1)} records): central ${s_c:.2f}, high ${s_h:.2f}")
    print(f"OPT_S1 total: {3 * N_S1} calls, central ${o_c:.2f}, high ${o_h:.2f}")
    print(f"MAIN + OPT_S1: {3 * (N_MAIN + N_S1)} calls, central ${m_c + o_c:.2f}, high ${m_h + o_h:.2f}; "
          f"under ${PAUSE:.0f} pause: {m_h + o_h < PAUSE}; under ${HARD:.0f} cap: {m_h + o_h < HARD}")

    # 6. Length check actual spend (summary file)
    s = json.load(open(SUMMARY))
    print("length check spend", s["spend_usd"], {m: v["spend_usd"] for m, v in s["per_model"].items()}, s["gate"])
    lc = s["spend_usd"]
    print(f"MAIN high + length check spend: ${m_h + lc:.2f}; margin under ${HARD:.0f} cap ${HARD - m_h - lc:.2f}; "
          f"under ${PAUSE:.0f} pause ${PAUSE - m_h - lc:.2f}")
    th = [r["usage"]["thinking_tokens"] for r in carbon]
    pos = [t for t in th if t]
    print(f"carbon thinking tokens recorded in {len(pos)} of {len(th)} answers, range {min(pos)} to {max(pos)}")
    est = json.load(open(os.path.join(HERE, "length_check", "out", "estimate_2026-12-08.json")))
    ec = [m["central"] for m in est["models"] if m["model"] == "gemini-4-carbon"][0]
    print(f"carbon length-check spend / Argon-based central of the estimate ({ec}, estimate_2026-12-08.json): "
          f"{s['per_model']['gemini-4-carbon']['spend_usd'] / ec:.3f}")


if __name__ == "__main__":
    main(sys.argv[1])
