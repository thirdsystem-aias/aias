#!/usr/bin/env python3
"""cost_estimate_ia.py -- cost from the fifth wave's recorded usage (usage fields only; no answer text is read).

Central: mean recorded cost per call, by model and question form, x this study's calls. High: 90th percentile x 1.10.
Google: the fifth wave's Argon usage x the Carbon-to-Argon cost ratio measured on 12 search-off calls of v0.49's length
check (central 1.827, high 1.895; t6 draft section 4.5). Judge and model coder: recorded judge tokens per answer (J1).
"""
import json
import subprocess
from collections import defaultdict

import budget_ia as BG
import config_ia as K

CARBON = {"central": 1.827, "high": 1.895}
CODER_TOKENS_IN, CODER_TOKENS_OUT = 2500, 400     # assumption for the optional model coder, per answer (prompt + answer)


def p90(v):
    v = sorted(v)
    return v[min(len(v) - 1, int(0.9 * len(v)))]


def main():
    ref, path, _ = K.RAW_PINS["t5"]
    raw = subprocess.run(["git", "show", f"{ref}:{path}"], cwd=K.ROOT, capture_output=True, text=True, check=True).stdout
    g = defaultdict(list)
    for line in raw.splitlines():
        r = json.loads(line)
        if r["phase"] == "A":
            g[("AO" if r["substrate"] == "v23" else "AY", r["model_requested"])].append(BG.record_cost(r))
    ny = sum(K.N_INVENTED[s] for s in K.YN_SUBS)
    arms = {"invented": (ny, K.N_INVENTED["v23"]), "obscure": (4 * K.N_OBSCURE, K.N_OBSCURE), "registry": (88, 24)}
    lines, tot = [], {"central": 0.0, "high": 0.0}
    per = {}
    for (ph, m), c in sorted(g.items()):
        carbon = m == "gemini-4-argon"
        per[(ph, m)] = {"central": sum(c) / len(c) * (CARBON["central"] if carbon else 1),
                        "high": p90(c) * 1.10 * (CARBON["high"] if carbon else 1)}
        lines.append(f"per call {ph} {'gemini-4-carbon (from Argon)' if carbon else m:30s} n={len(c):3d} "
                     f"central ${per[(ph, m)]['central']:.5f} high ${per[(ph, m)]['high']:.5f}")
    out = {"arms": {}}
    for arm, (a, o) in arms.items():
        d = {k: sum(v[k] * (a if ph == "AY" else o) for (ph, _), v in per.items()) for k in tot}
        out["arms"][arm] = {"closed_names": a, "open_names": o, "calls": 3 * (a + o), **{k: round(v, 4) for k, v in d.items()}}
        lines.append(f"{arm:9s} {a:3d} closed + {o:3d} open names, {3 * (a + o):4d} calls: ${d['central']:.2f} / ${d['high']:.2f}")
        for k in tot:
            tot[k] += d[k]
    n_open = 3 * sum(o for _, o in arms.values())
    judge = n_open * 0.625662 / 216                     # J1: 216 requests, $0.625662
    coder = 60 * K.PER_STRATUM * (CODER_TOKENS_IN * 2 + CODER_TOKENS_OUT * 10) / 1e6
    out["part_a_calls"] = {k: round(v, 4) for k, v in tot.items()}
    out["judge"] = {"answers": n_open, "central": round(judge, 4), "high": round(judge * 1.5, 4)}
    out["model_coder_optional"] = {"answers": 60 * K.PER_STRATUM, "central": round(coder, 4), "high": round(coder * 2, 4)}
    out["total"] = {"central": round(tot["central"] + judge + coder, 2), "high": round(tot["high"] + 1.5 * judge + 2 * coder, 2)}
    lines += [f"Part A calls ${tot['central']:.2f} / ${tot['high']:.2f}", f"recognition judge, {n_open} answers: ${judge:.2f} / ${1.5 * judge:.2f}",
              f"optional model coder, {60 * K.PER_STRATUM} answers: ${coder:.2f} / ${2 * coder:.2f}",
              f"TOTAL central ${out['total']['central']:.2f}, high ${out['total']['high']:.2f}; pause ${BG.PAUSE_AT_USD:.0f}, stop ${BG.BUDGET_CAP_USD:.0f}"]
    (K.PREREG / "cost_estimate_ia.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    (K.PREREG / "cost_estimate_ia.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
