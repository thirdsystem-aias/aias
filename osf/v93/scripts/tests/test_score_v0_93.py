"""Scorer on made-up codes. python3 -B test_score_v0_93.py"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import config_v0_93 as K
import read_v0_93 as R
import score2_v0_93 as S2
import score_v0_93 as S


def row(q, a, b, x=(), model="m", study="v0.75", how="entries"):
    return {"study": study, "part": S.part(study), "category": "HOT", "question": q, "model": model, "run": 1, "how": how, "listed": list(a), "unlisted": list(b), "unknown": list(x)}


class Score(unittest.TestCase):
    def test_cover_and_second_scorer(self):
        import random
        g = random.Random(4)
        for _ in range(50):
            rows = [row(q, "ABCDEF"[:g.randint(0, 6)], "uvwx"[:g.randint(0, 4)]) for q in range(20) for _ in range(9)]
            x = S.cover(rows)
            d = {}
            for r in rows:
                p = d.setdefault(r["question"], [0, 0])
                p[0] += len(r["listed"])
                p[1] += len(r["listed"]) + len(r["unlisted"])
            for u, v in zip(S2.share(list(d.values())), (x["cover"], x["low"], x["high"])):
                self.assertAlmostEqual(u, v, places=10)
            self.assertEqual(S.word(x), S2.label(x["cover"], x["low"], x["high"]))

    def test_words(self):
        w = lambda lo, hi, u=0: S.word({"cover": (lo + hi) / 2, "low": lo, "high": hi}, u)
        self.assertEqual([w(.9, 1), w(.8, .8999), w(.85, .95), w(.89, .9), w(.95, .99, .03)], ["COVERS", "MISSES", "CAN'T TELL", "CAN'T TELL", "CAN'T TELL"])
        self.assertEqual(S.word(S.cover([row(q, "AB", "") for q in range(5)])), "COVERS")

    def test_verdict(self):
        v = lambda a, b: S.verdict(["COVERS"] * a + ["MISSES"] * b + ["CAN'T TELL"] * (8 - a - b))
        self.assertEqual([v(6, 2), v(5, 2), v(5, 3), v(8, 0), v(0, 0)], ["CONFIRMED", "UNDETERMINED", "FALSIFIED", "CONFIRMED", "UNDETERMINED"])

    def test_places_and_owners(self):
        rows = [row(1, "A", "xy"), row(2, "A", "x"), row(3, "AB", "x"), row(4, "B", "x")]
        P = {p["brand"]: p for p in S.places(rows)}
        self.assertEqual((P["A"]["place_on_list"], P["A"]["place_open"], P["B"]["place_on_list"], P["B"]["place_open"], P["x"]["place_open"], P["y"]["place_open"]), (1, 2, 2, 3, 1, 4))
        v, _ = S.one_category(rows, {"x": "A"})
        self.assertAlmostEqual(v["cover"], 5 / 10)
        self.assertAlmostEqual(v["with_the_owners_smaller_brands"]["cover"], 9 / 10)
        self.assertEqual((v["unlisted_in_open_top_5"], v["places_lost_by_listed_top_10_median"]), (2, 1))

    def test_later_answers_stay_out(self):
        rows = [row(1, "A", "x"), row(2, "A", ""), row(1, "", "xyz", study="v1.44"), row(2, "", "xyz", study="v1.44")]
        v, _ = S.one_category(rows, {})
        self.assertAlmostEqual(v["cover"], 2 / 3)
        self.assertEqual(v["v1.44_by_ai"]["m"]["cover"], 0)

    def test_files(self):
        nm = R.load(K.PREREG, K.CATEGORIES)
        self.assertEqual(set(nm), set(K.CATEGORIES))
        for c, x in nm.items():
            self.assertFalse([k for k in x.no if x.is_listed.get(k)], c)      # no listed name is thrown out
        own = {o for d in S.owners().values() for o in d.values()}
        self.assertTrue(own <= {b for b, on, _ in nm["HOT"].any if on}, own)
        self.assertEqual(nm["HOT"].one("Hampton by Hilton"), ("Hilton", True))
        self.assertEqual(nm["HOT"].one("Holiday Inn Express")[1], False)


if __name__ == "__main__":
    unittest.main()
