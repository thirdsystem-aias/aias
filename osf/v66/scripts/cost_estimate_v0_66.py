#!/usr/bin/env python3
"""cost_estimate_v0_66.py -- cost from the fifth wave's recorded usage (usage fields only; no answer text is read).

Central: mean recorded cost of a closed recognition call, by model, x this study's calls. High: 90th percentile x 1.10.
Google: the fifth wave's Argon usage x the Carbon-to-Argon cost ratio measured on 12 search-off calls of another study
(central 1.827, high 1.895; t6 draft section 4.5). Stress: 1,000 more output tokens on every call of every model.
"""
import json
from collections import defaultdict

import budget_v0_66 as BG
import config_v0_66 as K
from lock_v0_66 import git_bytes

CARBON = {"central": 1.827, "high": 1.895}


def main():
    g = defaultdict(list)
    for line in git_bytes(*K.T5_RAW).decode("utf-8").splitlines():
        r = json.loads(line)
        if r["phase"] == "A" and r["substrate"] in K.SUBS:
            g[r["model_requested"]].append(BG.record_cost(r))
    lines, tot, per = [], {"central": 0.0, "high": 0.0, "stress": 0.0}, {}
    for m, c in sorted(g.items()):
        x = m == "gemini-4-argon"
        name, mode = (K.REPLACED, "standard") if x else (m, "batch" if "claude" in m else "standard")
        c = sorted(c)
        v = {"central": sum(c) / len(c) * (CARBON["central"] if x else 1),
             "high": c[int(0.9 * len(c))] * 1.10 * (CARBON["high"] if x else 1)}
        v["stress"] = v["high"] + 1000 * BG.prices(name, mode)[1] / 1e6
        per[name] = v
        lines.append(f"{name:17s} per call ${v['central']:.5f} / ${v['high']:.5f} / ${v['stress']:.5f} (central / high / stress; n={len(c)})")
        for k in tot:
            tot[k] += v[k] * K.N_PROBES
    for a, n in {"invented": K.N_INVENTED, "obscure": len(K.SUBS) * K.N_OBSCURE, "registry": K.N_REGISTRY}.items():
        lines.append(f"{a:9s} {n:3d} names, {3 * n:4d} calls: ${sum(v['central'] for v in per.values()) * n:.2f} / "
                     f"${sum(v['high'] for v in per.values()) * n:.2f}")
    hold = 100 * BG.worst_case("claude-fable-5-2", "S0", "batch") + 2 * sum(BG.worst_case(m, "S0") for m in K.MODELS[1:])
    lines += [f"TOTAL {K.N_PROBES} names, {3 * K.N_PROBES} calls: central ${tot['central']:.2f}, high ${tot['high']:.2f}, stress ${tot['stress']:.2f}",
              f"pause ${BG.PAUSE_AT_USD:.0f}, hard stop ${BG.BUDGET_CAP_USD:.0f}; the most the guard holds at once is ${hold:.2f}, "
              f"so nothing is held back while spend is under ${BG.BUDGET_CAP_USD - hold:.2f}"]
    (K.PREREG / "cost_estimate_v0_66.json").write_text(json.dumps({"per_call": per, "total": {k: round(v, 2) for k, v in tot.items()},
                                                               "guard_hold_max": round(hold, 2)}, indent=1), encoding="utf-8")
    (K.PREREG / "cost_estimate_v0_66.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
