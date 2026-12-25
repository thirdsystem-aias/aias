"""Tests of v0.95. All correlations here are made up; of the real inputs only published totals and counts are looked at."""
import csv
import json
import sys
import unittest
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import config_v0_95 as K      # noqa: E402
import made_up_v0_95 as M      # noqa: E402
import pool_v0_95 as P      # noqa: E402
import recognition_v0_95 as R      # noqa: E402
import score2_v0_95 as S2      # noqa: E402
import score_v0_95 as S      # noqa: E402

FEW = 25


def made_up(rng, mean, between, within):
    """Inputs of the real shape with made-up naming and size."""
    n = defaultdict(int)
    y = defaultdict(int)
    for r in csv.DictReader((K.INPUTS / "brands_v0_95.csv").open(encoding="utf-8")):
        n[r["set"]] += 1
        y[r["set"]] += float(r["named"]) > 0
    st = defaultdict(lambda: rng.normal(0, between))
    rows = []
    for s in n:
        c = np.tanh(np.arctanh(mean) + st[K.SETS[s][0]] + rng.normal(0, within))
        x = rng.normal(size=n[s])
        a = c * x + np.sqrt(1 - c * c) * rng.normal(size=n[s])
        a = np.where(a >= np.sort(a)[n[s] - y[s]], np.round(a - a.min() + .1, 1), 0)
        rows += [{"set": s, "brand": str(i), "named": str(p), "size": str(q)} for i, (p, q) in enumerate(zip(a, x))]
    pr = [{**r, "rho": str(np.tanh(np.arctanh(mean) + st[K.SETS[r["set"]][0]] + rng.normal(0, .2)))} for r in csv.DictReader((K.INPUTS / "printed_v0_95.csv").open(encoding="utf-8"))]
    b = defaultdict(list)
    for r in rows:
        b[r["set"]].append((float(r["named"]), float(r["size"])))
    return rows, pr, b, {r["set"]: (float(r["rho"]), int(r["brands"]), int(r["ever_named"])) for r in pr}


class T(unittest.TestCase):
    def test_pool_by_hand(self):
        # equal sets with no spread beyond chance: the plain mean, and the variance isn't scaled down
        q = P.pool([.4] * 12, [23] * 12)
        self.assertAlmostEqual(q["average"], .4, 6)
        half = 2.200985 * np.sqrt((1 + .08) / 20 / 12)
        self.assertAlmostEqual(np.arctanh(q["high"]) - np.arctanh(.4), half, 5)
        self.assertAlmostEqual(q["spread"], 0, 4)

    def test_known_reml(self):
        # equal variances: REML is the plain variance between sets minus the sampling variance
        z = np.array([0, .3, .5, .9, 1.1])
        y, v = z, np.full(5, .05)
        t2, _ = P._fit(y, v, [np.eye(5)])
        self.assertAlmostEqual(t2[0], z.var(ddof=1) - .05, 4)

    def test_labels(self):
        x = lambda lo, hi, a=.1, b=.8: {"low": lo, "high": hi, "next_low": a, "next_high": b, "sets": 21, "studies": 6}      # noqa: E731
        self.assertEqual(P.reading(x(.31, .5), x(.31, .6)), ("ABOVE ZERO", "ABOVE ZERO"))
        self.assertEqual(P.reading(x(.31, .5), x(.30, .6, -.1)), ("ABOVE ZERO", "ZERO IS INSIDE"))
        self.assertEqual(P.reading(x(.0, .29), x(-.1, .29))[0], "ZERO IS INSIDE")
        self.assertEqual(P.reading(x(-.3, -.1), x(-.4, -.01))[0], "BELOW ZERO")
        self.assertEqual(P.reading({**x(.4, .5), "sets": 9}, x(.4, .5)), ("NOT READ", "NOT READ"))

    def test_next_category_in_studies(self):
        r, g = [.1, .3, .5, .7, .2, .6] * 2, list("aabbccddeeff")
        q = P.pool(r, [40] * 12, g)
        t2 = q["spread"] ** 2
        m = np.arctanh(q["average"])
        var = ((np.arctanh(q["high"]) - m) / 2.570582) ** 2
        self.assertAlmostEqual(np.arctanh(q["next_high"]) - m, 2.776445 * np.sqrt(var + t2), 5)

    def test_recognition_repeat(self):
        _, _, b, p = made_up(np.random.default_rng(4), .5, .1, .1)
        st = S.sets(b, p)
        rows = [{"set": s, "rho": "0", "brands": "15", "source": "https://osf.io/ec6wh"} for s in R.THREE]
        x = R.repeat(st, rows)
        self.assertEqual((x["sets_alone"]["sets"], x["sets_in_studies"]["studies"]), (20, 6))
        self.assertEqual(json.dumps(x), json.dumps(R.repeat(st, rows[::-1])))
        for bad in (rows[:2], [{**r, "source": ""} for r in rows]):
            with self.assertRaises(SystemExit):
                R.repeat(st, bad)

    def test_missing_set_is_refused(self):
        rows, pr, b, p = made_up(np.random.default_rng(3), .5, .1, .1)
        b.pop("gin")
        with self.assertRaises(SystemExit):
            S.sets(b, p)

    def test_two_scorers(self):
        rng = np.random.default_rng(1)
        seen = set()
        for i in range(FEW):
            rows, pr, b, p = made_up(rng, [0, .3, .5, .65, .75][i % 5], [0, .1, .25][i % 3], [0, .1, .25][i // 3 % 3])
            res = S.analyse(S.sets(b, p))
            w = S2.words(S2.rows_of(rows, pr))
            self.assertTrue(S2.same(*w, res["result"]), (i, w, res["result"]))
            self.assertIsNone(res["verdict"])
            seen.add(w[0])
        self.assertEqual(seen, {"ABOVE ZERO", "ZERO IS INSIDE"})

    def test_order_of_rows_is_nothing(self):
        rows, pr, b, p = made_up(np.random.default_rng(2), .5, .1, .1)
        a = S.analyse(S.sets(b, p))
        c = S.analyse(S.sets({s: v[::-1] for s, v in reversed(list(b.items()))}, p))
        self.assertEqual(json.dumps(a), json.dumps(c))

    def test_shape(self):
        sh = M.shape()
        self.assertEqual((len(sh), len({x[0] for x in sh}), sum(x[1] for x in sh)), (21, 6, 444))

    def test_inputs_give_the_published_totals(self):
        """The pooled figures of v0.72 and v0.73, and the set figures of v0.44, are public. The inputs must return them; no set of v0.72 or v0.73 is printed."""
        b, _ = S.read()

        def total(names):
            x, y = [], []
            for s in names:
                r = [(np.asarray(S2.order(v)) - (len(v) + 1) / 2) / len(v) for v in zip(*b[s])]
                x += list(r[0])
                y += list(r[1])
            return float(np.corrcoef(x, y)[0, 1])
        self.assertAlmostEqual(total([s for s in K.SETS if K.SETS[s][0] == "v0.72"]), .3851, 3)
        self.assertAlmostEqual(total([s for s in K.SETS if K.SETS[s][0] == "v0.73"]), .4893, 3)
        for s, r in (("car insurance", .6414), ("grocery", .7135), ("hotels", .7739), ("fast food (v0.44)", .5735), ("convenience stores", .5773), ("fashion", .4785), ("clothing and department stores (v0.44)", .6029)):
            self.assertAlmostEqual(P.rho(*zip(*b[s])), r, 3)


if __name__ == "__main__":
    unittest.main()
