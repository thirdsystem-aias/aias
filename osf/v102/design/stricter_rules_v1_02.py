"""What stricter rules do to a "yes" of v1.02, on the made-up worlds of section 5 with the same seeds. Percent of worlds that end CONFIRMED:
first_draft: the gap in each half of the questions and in each model is above 0 by its figure alone. halves_95, halves_90: each half has a whole interval above 0
(the rule is halves_90). halves_and_models_95, _90: each model too.
python stricter_rules_v1_02.py [worlds] --write"""
import json
import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
import made_up_ais_v1_02 as W  # noqa: E402

R = W.R
figures, seen = R.figures, {}


def keep(kinds):
    """The figures as they are, and beside them the lower ends for the halves and the models at both levels."""
    f, r = figures(kinds), [R.rival(k) for k in kinds]
    halves = [[R.mean(x[:, 1] - x[:, 0]) for x in (R.two_sorts(k, y, h) for k, y in zip(kinds, r))] for h in R.HALVES]
    s = [R.two_sorts(k, y) for k, y in zip(kinds, r)]
    models = [[x[m, 1] - x[m, 0] for x in s] for m in range(3)]
    seen.update(f=f, **{f"{n}{lv}": min(R.interval(v, lv / 100)[1] for v in p) > 0 for n, p in (("h", halves), ("m", models)) for lv in (95, 90)})
    return f


NAMES = ("first_draft", "halves_95", "halves_and_models_95", "halves_90", "halves_and_models_90")


def row(name, kw, seed, worlds):
    g, c = np.random.default_rng(seed), dict.fromkeys(NAMES, 0)
    for _ in range(worlds):
        lab = W.world(g, **kw)["label"]
        f = seen["f"]
        if lab != "NOTHING TO COMPARE" and f["gap"][1] > 0 and min(*f["by_model"], *f["by_half"]) > 0 and f["same_pool"][1] > 0:
            for n, ok in zip(NAMES, (True, seen["h95"], seen["h95"] and seen["m95"], seen["h90"], seen["h90"] and seen["m90"])):
                c[n] += bool(ok)
    return {"world": name, **{n: round(100 * x / worlds, 1) for n, x in c.items()}}


if __name__ == "__main__":
    R.figures = keep
    n, out = int(next((a for a in sys.argv[1:] if a.isdigit()), 60)), []
    jobs = [(name, kw, [1020002, i]) for i, (name, kw) in enumerate(W.ROWS)]
    jobs += [(f"curve, base {b}, slope {s}", dict(base=b, slope=s), [1020003, j, i]) for j, b in enumerate((-2.5, -1.2)) for i, s in enumerate((0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0))]
    for j in jobs:
        out.append(row(*j, n))
        print(out[-1], flush=True)
    if "--write" in sys.argv:
        (HERE / "stricter_rules_v1_02.json").write_text(json.dumps({"worlds": n, "rows": out}, indent=1) + "\n", encoding="utf-8")
