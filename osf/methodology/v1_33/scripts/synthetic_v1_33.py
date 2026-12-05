"""v1.33 DRAFT r0: synthetic worlds for the tests and the dry run (no real data).

Each world has, per category, n_brands brands with a latent level and a latent lean; every answer of a
channel names `per_answer` brands, and a named brand's valence is clip(round(level + lean/2 (C) or
- lean/2 (Q) + noise), -2, 2). Rows are in v1.21's canonical row format, so v1.21's own Comps and
cat_values fit TONE on them unchanged.
"""
import numpy as np

import score_v1_33 as M

CATS = ["v0.19", "v0.20", "v0.21", "v0.22", "v0.23"]


def brand_params(seed, n_brands=8, scale=1.0):
    rng = np.random.default_rng(seed)
    return {(c, f"b{b}"): float(scale * rng.standard_normal()) for c in CATS for b in range(n_brands)}


def synthetic_wave(seed, wave, lean_of, level_of, n_brands=8, per_answer=5, noise=0.7, answers_per_channel=27):
    T = M._v121()
    rng = np.random.default_rng(seed)
    rows, ach = [], {}
    for cat in CATS:
        for ch in M.CHANNELS:
            for a in range(answers_per_channel):
                aid = f"{wave}|{cat}|{ch}|{a}"
                ach[aid] = ch
                for b in sorted(rng.choice(n_brands, per_answer, replace=False)):
                    brand = f"b{b}"
                    sgn = 0.5 if ch == "C" else -0.5
                    x = level_of[(cat, brand)] + sgn * lean_of[(cat, brand)] + noise * rng.standard_normal()
                    val = int(np.clip(np.rint(x), -2, 2))
                    rows.append({"unit_id": f"{aid}|{brand}", "wave": wave, "category": cat, "brand": brand,
                                 "answer_id": aid, "model": "m", "provider": "p",
                                 "J1": {"status": T.VALID, "valence": val, "evaluative": True, "refers": True}})
    return rows, ach


def world(kind, seed, n_brands=8, noise=0.7, level_scale=1.0, lean_scale=1.2):
    """kind: 'lean' (same continuous lean at both waves), 'types' (three discrete lean types, same at both
    waves), 'null' (independent leans), 'noisy' (weak level, much noise)."""
    if kind == "noisy":
        level_scale, noise = 0.1, 3.0
    level = brand_params(seed, n_brands, level_scale)
    lean4 = brand_params(seed + 1, n_brands, lean_scale)
    if kind == "types":                                   # three discrete lean types, small level spread
        level = brand_params(seed, n_brands, 0.3)
        rng = np.random.default_rng(seed + 1)
        lean4 = {k: float(rng.choice([-2.4, 0.0, 2.4])) for k in sorted(level)}
    lean5 = lean4 if kind in ("lean", "types") else brand_params(seed + 2, n_brands, lean_scale)
    r4, a4 = synthetic_wave(seed + 10, "t4", lean4, level, n_brands, noise=noise)
    r5, a5 = synthetic_wave(seed + 11, "t5", lean5, level, n_brands, noise=noise)
    return r4, a4, r5, a5, level
