#!/usr/bin/env python3
"""Made-up answers for every ending of v1.46, scored by the study's own scorer, to test the texts. Written on December 25, 2026. No model is asked, and no real answer is
opened: the answers are drawn here. Usage: made_up_texts_v1_46.py OUT      writes one folder a case, each with a MADE_UP file"""
import json
import random
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "osf/methodology/v1_46/scripts"))
import config_v1_46 as K  # noqa: E402
import score_v1_46 as S  # noqa: E402

# extra: how much shorter the lists of the second set are (one number, or the smallest and the largest over the categories); own: how far each set favors its own brands;
# few: this many categories have too few brands; famous: the second set drops the lesser brands only
CASES = {
    "confirmed": (dict(extra=(.1, .4), own=.08), 1), "confirmed_strong": (dict(extra=.4, own=.03), 2), "falsified": (dict(extra=0, own=.25), 3), "falsified_no_difference": (dict(extra=0, own=.12), 4),
    "undetermined_open": (dict(extra=(0, .3), own=.15), 20), "undetermined_short": (dict(extra=(0, .3), own=.15), 21), "undetermined_pairs": (dict(extra=.75, own=.03), 2), "six_categories": (dict(extra=.4, own=.05, few=2), 7),
    "too_few_categories": (dict(extra=.5, own=.05, few=4), 8), "one_category": (dict(extra=.5, own=.05, few=7), 9),
}


def data(seed, extra, own, few=0):
    r, out = random.Random(seed), {}
    for i, c in enumerate([*K.SERVICES, *K.PRODUCTS]):
        bs = [f"b{j:02d}" for j in range(18)]
        less = extra if not isinstance(extra, tuple) else extra[0] + (extra[1] - extra[0]) * r.random()
        fame = {b: (r.uniform(.03, .85) if i >= few or j < 3 else 0.0) for j, b in enumerate(bs)}
        sets = []
        for s, q in enumerate((6, 14) if c in K.SERVICES else (14, 14)):
            lean, st = {b: r.gauss(0, own) for b in bs}, []
            for _ in range(q):
                p = {b: 0 if not fame[b] else min(max((fame[b] + lean[b] + r.gauss(0, .1)) * (1 - s * less), 0), 1) for b in bs}
                st.append([[r.sample(x, len(x)) for x in ([b for b in bs if r.random() < p[b]] for _ in range(3))] for _ in range(3)])
            sets.append(st)
        out[c] = (bs, sets)
    return out


def write(out, name):
    d = Path(out) / name
    d.mkdir(parents=True, exist_ok=True)
    world, seed = CASES[name]
    v = json.loads(json.dumps({"study": "v1.46", "commit": "0" * 40, **S.everything(data(seed, **world))}, default=float))
    (d / "MADE_UP").write_text("Made-up answers. Nothing here is a result.\n", encoding="utf-8")
    (d / "v146_verdict.json").write_text(json.dumps(v, indent=1) + "\n", encoding="utf-8")
    return v


if __name__ == "__main__":
    for n in CASES:
        m = write(sys.argv[1], n)["main"]
        print(n, m["word"], m["categories"], [round(m[k], 3) for k in ("ratio", "low", "high") if k in m], [round(x, 2) for x in m.get("separates", {}).values()])
