"""power_v0_94.py -- made-up AIs that name five brands a question, through the study's own functions. Opens no answer.

An AI names the five brands with the highest: fame of the brand + what the question asks for (the same for the three AIs) + the AI's own habit
+ the AI's habit with this writer's questions + luck.
The truth of a line is the average over its studies; "covered" is how often the 95% interval holds it."""
import json
from collections import Counter

import numpy as np

import config_v0_94 as K
import favorites_v0_94 as F

SETS = np.repeat(np.arange(4), 12)
WORLDS = [  # name, habit, habit by writer, share of brands with a habit, need, luck, fame, one AI apart
    ("Only fame and luck", 0, 0, 1, 0.8, 1.0, 1.5, None),
    ("Only fame, more luck", 0, 0, 1, 0.8, 2.0, 1.5, None),
    ("Habits that change with the writer of the questions", 0, 1.0, 1, 0.8, 1.0, 1.5, None),
    ("Weak habits on every brand", 0.4, 0, 1, 0.8, 1.0, 1.5, None),
    ("Middling habits on every brand", 0.7, 0, 1, 0.8, 1.0, 1.5, None),
    ("Strong habits on every brand", 1.2, 0, 1, 0.8, 1.0, 1.5, None),
    ("Middling habits, half of them tied to the writer", 0.5, 0.5, 1, 0.8, 1.0, 1.5, None),
    ("Few brands with a strong habit", 2.5, 0, 0.05, 0.8, 1.0, 1.5, None),
    ("No habits, one AI answers with more luck", 0, 0, 1, 0.8, 1.0, 1.5, "loose"),
    ("No habits, one AI keeps to the famous", 0, 0, 1, 0.8, 1.0, 1.5, "narrow"),
    ("No habits, one AI keeps to the famous even more", 0, 0, 1, 0.8, 1.0, 1.5, "narrower"),
    ("No habits, one AI looks past the famous", 0, 0, 1, 0.8, 1.0, 1.5, "wide"),
    ("Strong habits in half of the categories, only fame in the others", (0, 1.2), 0, 1, 0.8, 1.0, 1.5, None)]
N, BRANDS, CATS = 200, 40, 16


def category(rng, habit, by_writer, some, need, luck, fame, apart):
    f = np.sort(rng.normal(0, fame, BRANDS))[::-1]
    x = np.repeat((f[:, None] + rng.normal(0, need, (BRANDS, 48)))[:, :, None], 3, axis=2)
    x += (rng.normal(0, 1, (BRANDS, 3)) * habit * (rng.random((BRANDS, 3)) < some))[:, None, :]
    x += (rng.normal(0, 1, (BRANDS, 4, 3)) * by_writer)[:, SETS, :]
    z = np.full(3, luck)
    if apart == "loose":
        z[0] = 3 * luck
    x[:, :, 0] += {"narrow": 1, "narrower": 3, "wide": -0.5}.get(apart, 0) * f[:, None]
    x += rng.gumbel(0, 1, x.shape) * z
    y = np.zeros(x.shape)
    np.put_along_axis(y, np.argsort(-x, axis=0)[:5], 1, axis=0)
    return y, SETS


def main():
    out = []
    for i, (name, *w) in enumerate(WORLDS):
        rng, n, left, found, cats, right, own, fav, back, spans = np.random.default_rng(940001 + i), Counter(), [], [], [], [], [], 0, Counter(), []
        for _ in range(N):
            r, f, _ = F.study({c: category(rng, *([w[0][c % 2]] if isinstance(w[0], tuple) else w[:1]), *w[1:]) for c in range(CATS)})
            own += [r["own_order"]["share"]] if r["own_order"]["share"] is not None else []
            fav += r["own_order"]["may_be_called_favorites"]
            back[r["behind"]["word"]] += 1
            spans += [(r["low"], r["high"])] if r["categories"] >= K.MIN_CATEGORIES else []
            n[r["word"]] += 1
            allf = [x for v in f.values() for x in v]
            cats.append(r["categories"])
            found.append(len(allf) / 6 / CATS)
            left += [r["lead_left"]] if r["lead_left"] is not None else []
            right += [np.mean([x[4] >= K.BAR for x in allf])] if allf else []
        out.append({"world": name, "finds_a_category_and_split": round(float(np.mean(found)), 2), "categories": round(float(np.mean(cats)), 1),
                    "lead_left_points": round(100 * float(np.mean(left)), 1) if left else None, "tip_right": round(100 * float(np.mean(right))) if right else None,
                    **{k: round(100 * n[k] / N) for k in ("THEY REPEAT", "CAN'T TELL", "THEY DON'T REPEAT")},
                    "higher_in_own_order": round(100 * float(np.mean(own))) if own else None, "may_be_called_favorites": round(100 * fav / N), "behind": {k: round(100 * v / N) for k, v in back.items()},
                    "covered": round(100 * float(np.mean([a <= np.mean(left) <= b for a, b in spans]))) if spans else None})
        print(out[-1], flush=True)
    (K.PREREG / "power_v0_94.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
