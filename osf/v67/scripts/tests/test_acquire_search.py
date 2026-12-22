"""The search step on a simulated network. No request is sent."""
import csv
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
from unittest import mock

import numpy as np
from scipy.stats import spearmanr

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import acquire_search as A  # noqa: E402

UNITS = A.S.load_units()


def run(*argv):
    o = StringIO()
    with redirect_stdout(o), redirect_stderr(o):
        rc = A.main(list(argv))
    return rc, o.getvalue()


class Plan(unittest.TestCase):
    def test_counts(self):
        p = A.plan(UNITS)
        self.assertEqual(p["lookups"], 78)
        self.assertEqual(p["bundles_per_pull"], 25)
        self.assertEqual(list(p["requests"].values()), [178, 153, 128])

    def test_design_by_allowance(self):
        p = A.plan(UNITS)
        self.assertEqual(p["second_lookups_at_most"], 18)
        self.assertEqual([A.choose_design(n, p) for n in (250, 234, 233, 209, 208, 184, 183)], [3, 3, 2, 2, 1, 1, 0])
        self.assertEqual(A.choose_design(206, p, reserve_snapshot=False), 3)

    def test_range_is_52_whole_weeks_and_holds_every_wave(self):
        a, b = A.RANGE
        self.assertEqual((a.weekday(), b.weekday(), (b - a).days + 1), (6, 5, 364))
        first = A.tc.window_starts(A.WAVE_E)[0]
        for d in ("2026-11-11", "2026-11-24", "2026-12-03"):
            self.assertTrue(first <= A.dt.date.fromisoformat(d) <= A.WAVE_E)
        self.assertEqual(len({w for e in A.ALL_WINDOWS for w in A.tc.window_starts(e)}), 52)


class Terms(unittest.TestCase):
    def pick(self, brand, cat, suggestions, asked=None):
        s = [dict(mid=f"/m/{i}", title=a, type=b) for i, (a, b) in enumerate(suggestions)]
        return A.settle(brand, A.choose_topic(brand, asked or A.LOOKUP.get(brand, brand), s, cat))[:2]

    def test_ambiguous_names(self):
        for brand, cat, sg in (
                ("Mini", "CAR", [("Minivan", "Vehicle type"), ("Mini", "Car model"), ("MINI", "Automobile make")]),
                ("Lincoln", "CAR", [("Lincoln Navigator", "Sport utility vehicle"), ("Lincoln Financial", "Company"),
                                    ("Lincoln", "Automobile make")]),
                ("Genesis", "CAR", [("Genesis", "Cartoon series"), ("Genesis Healthcare", "Company"),
                                    ("Genesis Motor", "Automobile manufacturer")]),
                ("McLaren", "CAR", [("McLaren", "Formula One team"), ("McLaren", "Company"),
                                    ("McLaren Automotive", "Automotive manufacturer")]),
                ("Chipotle", "QSR", [("Chipotle", "Food"), ("Chipotle", "Brand"), ("Chipotle Mexican Grill", "Restaurant company")]),
                ("Sonic Drive-In", "QSR", [("Sonic", "Media franchise"), ("Sonic the Hedgehog", "Video game franchise"),
                                           ("Sonic Drive-In", "Fast food restaurant company")]),
                ("Checkers/Rally's", "QSR", [("Checkers", "Board game"), ("Checkers", "Company"),
                                             ("Checkers and Rally's", "Fast food restaurant")])):
            self.assertEqual(self.pick(brand, cat, sg), ("/m/2", "topic"), brand)
            self.assertEqual(self.pick(brand, cat, sg[:2]), (None, "none"), brand)

    def test_second_name_accepts_a_company(self):
        s = [("Lincoln Motor Company", "Company")]
        self.assertEqual(self.pick("Lincoln", "CAR", s, "Lincoln Motor Company"), ("/m/0", "topic"))

    def test_clear_names(self):
        self.assertEqual(self.pick("Kia", "CAR", [("Kia Sorento", "Sport utility vehicle"), ("Kia", "Company")]), ("/m/1", "topic"))
        self.assertEqual(self.pick("Kia", "CAR", [("Kia America", "Company"), ("Kia", "Automobile make")]), ("/m/1", "topic"))
        self.assertEqual(self.pick("Krispy Krunchy Chicken", "QSR", []), ("Krispy Krunchy Chicken", "plain"))
        self.assertEqual(self.pick("Church's Chicken", "QSR", []), ("Church's Chicken", "plain"))

    def test_locked_lists_name_real_units(self):
        names = {u["brand"] for u in UNITS}
        self.assertTrue(set(A.AMBIGUOUS) | set(A.LOOKUP) <= names)


class World:
    """96 units with invented volumes and a simulated network."""

    def __init__(self, d, zero=()):
        self.d = d = Path(d)
        (d / "net").mkdir()
        rng = np.random.default_rng(4)
        (d / "old.json").write_text(json.dumps({"chosen": {
            "v0.22|" + u["brand"]: {"term": "/m/old" + u["unit_id"], "kind": "topic"} for u in UNITS if A.archived(u)}}))
        self.vol, sim, h = {}, {}, lambda q: "/m/" + A.hashlib.sha1(q.encode()).hexdigest()[:6]
        for u in UNITS:
            b = u["brand"]
            v = 0.0 if u["unit_id"] in zero else float(np.exp(rng.uniform(np.log(30), np.log(3000))))
            for t in (["/m/old" + u["unit_id"]] if A.archived(u) else [h(A.LOOKUP.get(b, b)), h(A.AMBIGUOUS.get(b, b)), b]):
                sim[t] = v
            self.vol[u["unit_id"]] = v
        (d / "net/sim.json").write_text(json.dumps(sim))

    def fail(self, *q):
        (self.d / "net/fail.json").write_text(json.dumps(q))

    def run(self, cmd, day, *more, hour=12):
        return run(cmd, *more, "--mock", str(self.d / "net"), "--data", str(self.d / "data"), "--sleep", "0",
                   "--now", f"2026-12-{day}T{hour}:00:00+00:00")

    def terms(self):
        return self.run("terms", 24, "--archived-terms", str(self.d / "old.json"))

    def table(self, pulls=3):
        rc, msg = self.run("table", 27, "--pulls", str(pulls))
        assert rc == 0, msg
        with open(self.d / "data/search_interest.csv") as fh:
            return {r["unit_id"]: r for r in csv.DictReader(fh)}


class Pipeline(unittest.TestCase):
    def agree(self, w, rows, low):
        for cat in A.CATS:
            ids = [u["unit_id"] for u in UNITS if u["category"] == cat and rows[u["unit_id"]]["search_4w"]]
            for k in ("search_4w", "search_52w"):
                self.assertGreater(spearmanr([float(rows[i][k]) for i in ids], [w.vol[i] for i in ids])[0], low)

    def test_all_steps(self):
        with tempfile.TemporaryDirectory() as d:
            w = World(d)
            for r in (w.terms(), w.run("size", 24), w.run("pull", 24, "--n", "1")):
                self.assertEqual(r[0], 0, r[1])
            rc, msg = w.run("pull", 25, "--n", "2", hour=11)
            self.assertEqual(rc, 2)
            self.assertIn("24 hours", msg)
            self.assertEqual(w.run("size", 24)[0], 2)
            self.assertEqual(w.run("pull", 25, "--n", "2", hour=13)[0], 0)
            self.assertIn("closed", w.run("pull", 25, "--n", "1", hour=13)[1])
            self.assertEqual(w.run("pull", 26, "--n", "3", hour=14)[0], 0)
            log = (w.d / "net/log.txt").read_text().split()
            self.assertEqual((log.count("google_trends_autocomplete"), log.count("google_trends")), (78, 100))
            rows = w.table()
            self.assertEqual(len(rows), 96)
            self.agree(w, rows, 0.99)

    def test_failures_never_stop_the_study(self):
        with tempfile.TemporaryDirectory() as d:
            w = World(d)
            w.fail("*")
            self.assertEqual(w.terms()[0], 2)                       # nothing answered: run it again
            w.fail("Kia", "Mini", "MINI car make")
            self.assertEqual(w.terms()[0], 0)                       # second failed run: settled by the rule
            st = json.loads((w.d / "data/terms.json").read_text())
            name = {u["brand"]: u["unit_id"] for u in UNITS}
            self.assertEqual((st[name["Kia"]]["kind"], st[name["Mini"]]["kind"]), ("plain", "none"))
            rc, msg = w.run("remove", 24, "--unit", name["Fiat"], "--reason", "names a single model")
            self.assertEqual(rc, 0, msg)
            first = [i for i in sorted((u["unit_id"] for u in UNITS if u["category"] == "CAR" and u["brand"] not in ("Mini", "Fiat")),
                                       key=lambda i: next(u["brand"] for u in UNITS if u["unit_id"] == i).casefold())][:5]
            w.fail(",".join(json.loads((w.d / "data/terms.json").read_text())[i]["term"] for i in first))
            self.assertEqual(w.run("size", 24)[0], 2)
            self.assertEqual(w.run("size", 24)[0], 0)               # the first bundle fails twice and is passed over
            self.assertIn("removed any more", w.run("remove", 24, "--unit", name["Kia"], "--reason", "x")[1])
            b = json.loads((w.d / "data/bundles.json").read_text())
            self.assertEqual({i for x in b["CAR"] for i in x} | {name["Mini"], name["Fiat"]},
                             {u["unit_id"] for u in UNITS if u["category"] == "CAR"})
            q = json.loads((w.d / "data/terms.json").read_text())
            w.fail(",".join(q[i]["term"] for i in b["QSR"][3]))
            self.assertIn("1 missing", w.run("pull", 24, "--n", "1")[1])
            w.fail()
            self.assertIn("0 missing", w.run("pull", 24, "--n", "1")[1])
            self.assertEqual(len(json.loads((w.d / "data/raw/main1/QSR_b03.json").read_text())["tries"]), 4)
            w.fail(",".join(q[i]["term"] for i in b["QSR"][3]))     # pull 2 loses a bundle for good
            self.assertEqual(w.run("pull", 25, "--n", "2", hour=13)[0], 0)
            w.fail()
            self.assertEqual(w.run("pull", 26, "--n", "3", hour=14)[0], 0)
            rows = w.table()
            self.assertEqual({i for i, r in rows.items() if not r["search_4w"]}, {name["Mini"], name["Fiat"]})
            self.agree(w, rows, 0.95)

    def test_no_searches_is_an_answer(self):
        zero = [u["unit_id"] for u in UNITS if u["category"] == "QSR"][-14:]
        with tempfile.TemporaryDirectory() as d:
            w = World(d, zero)
            for r in (w.terms(), w.run("size", 24), w.run("pull", 24, "--n", "1")):
                self.assertEqual(r[0], 0, r[1])
            self.assertIn("0 missing", w.run("pull", 24, "--n", "1")[1])
            rows = w.table(1)
            self.assertTrue(all(float(rows[i]["index_4w"]) == 0 for i in zero))
            self.assertLess(max(float(rows[i]["search_4w"]) for i in zero),
                            min(float(r["search_4w"]) for i, r in rows.items() if r["category"] == "QSR" and i not in zero))


class Allowance(unittest.TestCase):
    def test_step_refused_when_too_little_is_left(self):
        a = mock.Mock(mock=None, no_snapshot_reserve=False)
        with mock.patch.object(A, "allowance", return_value={"total_searches_left": 52}):
            with self.assertRaises(A.Refused):
                A.check_left(a, 25)
            A.check_left(a, 24)


class Guards(unittest.TestCase):
    def test_real_steps_refused_before_the_lock(self):
        with mock.patch.object(A.S.subprocess, "run", return_value=mock.Mock(returncode=0, stdout="")), \
                mock.patch.object(A, "send", side_effect=AssertionError("a request was sent")):
            for cmd in ("terms", "size", "pull", "table"):
                with self.assertRaises(SystemExit):
                    run(cmd)


if __name__ == "__main__":
    unittest.main()
