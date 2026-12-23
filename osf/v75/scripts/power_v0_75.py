#!/usr/bin/env python3
"""power_v0_75.py -- what the registered rules say in made-up worlds, through the locked scorer, on the real list of brands and questions.

A brand is named when a hidden score passes zero. The score adds the brand's own standing, what the brand has with a question, with a
model and with both, and new noise of size 1 for each answer. In some worlds the current six questions share a taste of their own that the
bank doesn't have, and in some another author's 28 questions do. The sizes were set so that the first world looks like archived answers to situation questions (section 6).
Usage: power_v0_75.py [WORLDS] [DRAWS]
"""
import json
import sys

import numpy as np

import config_v0_75 as K
import score_v0_75 as S

BR = S.read(K.PREREG / "brands_v0_75.csv")
QS = [json.loads(x) for x in (K.PREREG / "probes_v0_75.jsonl").read_text(encoding="utf-8").splitlines()]
# name, mean standing, spread of brands, of brand x question, of brand x model, of brand x question x model, the six's own taste, uneven categories, the other author's own taste
WORLDS = [("Like the archive; the six are typical", -4.0, 4.0, 3.0, 1.7, 1.7, 0.0, False, 0.0), ("Like the archive; the six lean a little their own way", -4.0, 4.0, 3.0, 1.7, 1.7, 1.2, False, 0.0),
          ("Like the archive; the six lean more", -4.0, 4.0, 3.0, 1.7, 1.7, 2.0, False, 0.0), ("Like the archive; the six ask for other brands", -4.0, 4.0, 3.0, 1.7, 1.7, 3.5, False, 0.0),
          ("Like the archive; the other author leans a little", -4.0, 4.0, 3.0, 1.7, 1.7, 0.0, False, 1.2), ("Like the archive; the other author leans more", -4.0, 4.0, 3.0, 1.7, 1.7, 0.0, False, 2.0),
          ("Like the archive; the other author asks for other brands", -4.0, 4.0, 3.0, 1.7, 1.7, 0.0, False, 3.5),
          ("The question matters more", -4.0, 2.6, 4.2, 1.7, 1.7, 0.0, False, 0.0), ("The question decides most of it", -4.0, 1.8, 4.6, 1.7, 1.7, 0.0, False, 0.0),
          ("Two categories where the question matters far more", -4.0, 4.0, 3.0, 1.7, 1.7, 0.0, True, 0.0)]
N_OTHER = 28


def world(mean, sb, sq, sm, sqm, taste, uneven, style, rng):
    """The made-up answers to the study's questions, and the made-up rates under another author's questions."""
    rows, other = [], {}
    for i, c in enumerate(K.CATEGORIES):
        us, qs = [b["unit"] for b in BR if b["category"] == c], [q for q in QS if q["substrate"] == c]
        n, k, m = len(us), len(qs), len(K.MODELS)
        f = 2.5 if uneven and i < 2 else 1.0
        base = mean + rng.normal(0, sb, (n, 1, 1)) + rng.normal(0, sm, (n, 1, m))
        z = base + rng.normal(0, sq * f, (n, k, 1)) + rng.normal(0, sqm, (n, k, m))
        if c in K.CONSUMER:
            o = base + rng.normal(0, sq * f, (n, N_OTHER, 1)) + rng.normal(0, sqm, (n, N_OTHER, m)) + rng.normal(0, 1, (n, 1, 1)) * style
            other[c] = dict(zip(us, (o[..., None] + rng.normal(0, 1, (n, N_OTHER, m, K.RUNS)) > 0).mean(3)))
        z = z + rng.normal(0, 1, (n, 1, 1)) * taste * np.array([q["frame_id"] == "six" for q in qs])[None, :, None]
        x = z[..., None] + rng.normal(0, 1, (n, k, m, K.RUNS)) > 0
        for j, q in enumerate(qs):
            for h, mo in enumerate(K.MODELS):
                for r in range(K.RUNS):
                    rows.append({"category": c, "kind": q["frame_id"], "question": q["probe_id"], "model": mo, "run": r + 1, "named": "|".join(u for u, y in zip(us, x[:, j, h, r]) if y)})
    return rows, other


def truth(mean, sb, sq, sm, sqm, taste, uneven, style, rng, n=4000):
    """Reliability of six questions and kappa in the world itself, from many more brands and questions."""
    out = []
    for f in ((2.5, 1.0) if uneven else (1.0,)):
        z = mean + rng.normal(0, sb, (n, 1, 1)) + rng.normal(0, sq * f, (n, 60, 1)) + rng.normal(0, sm, (n, 1, 3)) + rng.normal(0, sqm, (n, 60, 3))
        a = (z[..., None] + rng.normal(0, 1, (n, 60, 3, K.RUNS)) > 0).astype(float)
        out.append((S.reliability(S.components(a), 6), *S.spread(a)[:2]))
    w = (0.4, 0.6) if uneven else (1.0,)
    return sum(p * x[0] for p, x in zip(w, out)), sum(p * x[1] for p, x in zip(w, out)) / sum(p * x[2] for p, x in zip(w, out))


if __name__ == "__main__":
    def one(w, seed, draws):
        rows, other = world(*w, np.random.default_rng(seed))
        return S.score(rows, BR, QS, other, draws, full=False)[0]
    n, draws = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (100, 400)
    out = []
    for i, (name, *w) in enumerate(WORLDS):
        g6, kap = truth(*w, np.random.default_rng(297900 + i))
        R = [one(w, 297100 + 1000 * i + j, draws) for j in range(n)]
        g = lambda f: round(float(np.mean([f(r) for r in R])), 3)      # noqa: E731
        t = lambda h: {v: round(sum(r[h]["verdict"] == v for r in R) / n, 3) for v in ("CONFIRMED", "MARGINAL", "FALSIFIED")}      # noqa: E731
        out.append({"world": name, "true_reliability_6": round(g6, 3), "true_kappa": round(kap, 3), "reliability_6": g(lambda r: r["H_Six"]["value"]), "kappa": g(lambda r: r["R_Kappa"]["value"]),
                    "interval_holds_reliability": g(lambda r: r["H_Six"]["lo"] <= g6 <= r["H_Six"]["hi"]), "interval_holds_kappa": g(lambda r: r["R_Kappa"]["lo"] <= kap <= r["R_Kappa"]["hi"]),
                    "loss": g(lambda r: r["H_Typical"]["loss"]), "held_other_author": g(lambda r: r["H_Transfer"]["held"]), **{h: t(h) for h in S.HYPOTHESES}})
        print(json.dumps(out[-1]), flush=True)
    (K.PREREG / "power_v0_75.json").write_text(json.dumps({"worlds_per_row": n, "draws": draws, "rows": out}, indent=1) + "\n", encoding="utf-8")
