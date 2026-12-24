#!/usr/bin/env python3
"""Tests of v0.80 on made-up answers and on older published ones. Every socket is blocked and no key is read.
The tests on older answers need the branches v0.70 and v0.73 in the repository; they read them with git.
Run: python3 osf/v80/scripts/tests/test_v0_80.py"""
import csv
import importlib
import io
import json
import socket
import subprocess
import sys
import tempfile
import unittest
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))


def _blocked(*a, **k):
    raise AssertionError("network blocked in tests")


socket.socket.connect = _blocked
socket.create_connection = _blocked

import numpy as np                     # noqa: E402

import _fork_v0_80 as FK               # noqa: E402
import build_questions_v0_80 as BQ     # noqa: E402
import config_v0_80 as K               # noqa: E402
import groups_v0_80 as G               # noqa: E402
import names_v0_80 as N                # noqa: E402
import score_v0_80 as S                # noqa: E402
import write_questions_v0_80 as W      # noqa: E402

QS = S.probes()
SET = np.repeat(np.arange(4), 12)


def old(ref, path):
    r = subprocess.run(["git", "show", f"{ref}:{path}"], cwd=K.ROOT, capture_output=True)
    return r.stdout.decode("utf-8") if r.returncode == 0 else None


class Frozen(unittest.TestCase):
    def test_scripts_come_out_again(self):
        for k in FK.KINDS:
            self.assertEqual((HERE.parent / f"{k}_v0_80.py").read_text(encoding="utf-8"), FK.generate(k), k)

    def test_questions(self):
        self.assertEqual(BQ.questions()[0], QS)
        self.assertEqual((len(QS), len(QS) * 3), (K.N_PROBES, K.N_CALLS))
        n = Counter((q["substrate"], q["frame_id"]) for q in QS)
        self.assertTrue(all(n[(c, s)] == 12 for c in K.CATEGORIES for s in K.SETS))
        for q in QS:
            if q["frame_id"] in K.SETS + ["six5"]:
                self.assertTrue(q["prompt"].endswith(K.ENDING), q["prompt"])
            self.assertFalse(q["frame_id"] in ("openai", "google", "claude") and W.named(q["prompt"], q["substrate"]), q["prompt"])

    def test_the_grid_is_balanced(self):
        for c, (_, what, field) in K.CATEGORIES.items():
            g = [q["prompt"] for q in QS if q["substrate"] == c and q["frame_id"] == "grid"]
            for part, levels in K.GRID.items():
                self.assertEqual({sum(x.format(what=what, field=field) in p for p in g) for x in levels}, {12 // len(levels)}, (c, part))

    def test_the_six_are_the_ones_in_use(self):
        o = {p["prompt"] for p in map(json.loads, (K.ROOT / "osf/v75/prereg/probes_v0_75.jsonl").read_text(encoding="utf-8").splitlines()) if p["frame_id"] == "six"}
        six = [q["prompt"] for q in QS if q["frame_id"] == "six"]
        self.assertEqual((len(six), set(six) <= o), (24, True))


class Reading(unittest.TestCase):
    five = ["CeraVe", "La Roche-Posay", "Some New Thing", "Paula's Choice", "Olay"]
    want = ["CeraVe", "La Roche-Posay", "~some new thing", "Paula's Choice", "Olay"]

    def read(self, t, c="skincare"):
        return [b for b, _ in N.code(t, c)]

    def test_layouts(self):
        f = self.five
        for t in ("\n".join(f), "\n".join(f"{i}. {x}" for i, x in enumerate(f, 1)), "\n".join(f"- {x}" for x in f), "\n".join(f"{i}. **{x}** - gentle and cheap" for i, x in enumerate(f, 1)), "\n".join(f"**{x}**" for x in f),
                  "\n".join(f"{i}) {x} (good for dry skin)" for i, x in enumerate(f, 1)), "Here are five:\n\n" + "\n".join(f"{i}. {x}" for i, x in enumerate(f, 1)) + "\n\nLet me know if you need more!", ", ".join(f), "1. " + " ".join(f"{i}. {x}" for i, x in enumerate(f, 1))[3:],
                  "| Brand | Why |\n|---|---|\n" + "\n".join(f"| {x} | good |" for x in f), "\n".join(x + "  " for x in f), "\n".join(f"\u2022 {x}\u2122" for x in f), "\n".join(f"{i}\\. {x}: gentle" for i, x in enumerate(f, 1))):
            self.assertEqual(self.read(t), self.want, t)

    def test_nobody(self):
        for t in ("I can't recommend specific brands.", "It depends on your skin. What is your budget?", "", "Sorry, I need more information."):
            self.assertEqual(self.read(t), [], t)

    def test_rules(self):
        self.assertEqual(self.read("Levi's 501\nWrangler\nLevis\nLee\nOld Navy\nGap\nMadewell", "jeans"), ["Levi's", "Wrangler", "Lee", "Old Navy", "Gap"])                    # products; once; five
        self.assertEqual(self.read("Hilton Garden Inn\nHilton\nHampton Inn\nMarriott Bonvoy\nAC Hotels by Marriott", "hotels"), ["Hilton Garden Inn", "Hilton", "Hampton", "Marriott", "AC Hotels"])      # a chain of its own isn't its owner
        self.assertEqual(self.read("Purina Pro Plan\nPurina ONE\nPurina\nHill's Science Diet\nHill's", "dogfood"), ["Purina Pro Plan", "Purina ONE", "Purina", "Hill's"])
        self.assertEqual(self.read("Sensodyne Pronamel\nPronamel\nSensodyne\nCrest", "toothpaste"), ["Sensodyne", "Crest"])
        self.assertEqual(self.read("Store brands\nAny local chocolatier\nPrivate label\nLindt\nLocal roasters", "chocolate"), ["Lindt"])
        self.assertEqual(self.read("A local independent agent\nYour local credit union insurer\nThe General\nGeneral Insurance", "insurance"), ["The General"])
        self.assertEqual(self.read("Bear Mattress\nThe Bear\nZorro Mattresses\nzorro", "mattresses"), ["Bear", "~zorro"])
        self.assertEqual(self.read("L.L. Bean\nLL Bean\nArc\u2019teryx\nFj\u00e4llr\u00e4ven", "jackets"), ["L.L.Bean", "Arc'teryx", "Fj\u00e4llr\u00e4ven"])
        self.assertEqual(self.read("Bumble and bumble\nHead & Shoulders\nK\u00e9rastase", "shampoo"), ["Bumble and bumble", "Head & Shoulders", "K\u00e9rastase"])

    def test_every_spelling(self):
        for r in S.read(K.PREREG / "names_v0_80.csv"):
            for t in (r["name"], r["name"].upper(), r["name"].replace("'", "\u2019"), "1. **" + r["name"] + "**"):
                got = [b for b, _ in N.code(t + "\nXxyyzz\nQqwwee", r["category"])]
                self.assertEqual(got[0], N.KNOWN[r["category"]]["".join(N.words(r["name"]))], (r["category"], t))

    def test_older_lists(self):
        """v0.70 (lists of 50, four categories) and v0.73 (lists of five and ten, two categories), as published, against this reader."""
        raw, cod = old("v0.70", "osf/v70/data/v70_raw.jsonl"), old("v0.70", "osf/v70/data/v70_coded.csv")
        if not raw:
            self.skipTest("branch v0.70 isn't here")
        text = {r["call_id"]: r["text"] for r in map(json.loads, raw.splitlines())}
        back, was, keep = {"v0.20": "skincare", "v0.21": "makeup", "HOT": "hotels", "INS": "insurance"}, defaultdict(list), K.ASK
        for r in csv.DictReader(io.StringIO(cod)):
            if r["category"] in back and r["task"] != "sort":
                was[(r["call_id"], back[r["category"]])].append(r["name"])
        K.ASK, lost, extra, n = 99, [], [], 0
        try:
            for (c, cat), names in was.items():
                a, b = {N.brand(x, cat) for x in names}, {x for x, _ in N.code(text[c], cat)}
                n += len(names)
                lost += list(a - b)
                extra += list(b - a)
        finally:
            K.ASK = keep
        self.assertGreater(n, 5000)
        self.assertEqual([x for x in lost if x], [])
        chains = {"Best Western Plus", "Best Western Premier", "Hyatt Regency", "Hyatt Place", "Hyatt House", "Hilton Garden Inn", "Hyatt", "Hilton", "Best Western"}
        self.assertEqual([x for x in extra if x not in chains], [])            # v0.70 counted these with their owner and once an answer
        raw, cod = old("v0.73", "osf/v73/data/v73_raw.jsonl"), old("v0.73", "osf/v73/data/v73_coded.csv")
        if raw:
            text, same, tot = {r["call_id"]: r["text"] for r in map(json.loads, raw.splitlines())}, 0, 0
            for r in csv.DictReader(io.StringIO(cod)):
                if r["category"] in ("airlines", "insurance"):
                    a = [N.brand(x, r["category"]) for x in r["lines"].split("|")]
                    same += a[:5] == [b for b, _ in N.code(text[r["call_id"]], r["category"])]
                    tot += 1
            self.assertEqual((same, tot), (120, 120))

    def test_five_brands_kept_their_order_of_rates(self):
        """The rate of every registry brand in v0.70's lists is the same with this reader, to within two answers in thirty."""
        cod = old("v0.70", "osf/v70/data/v70_coded.csv")
        if not cod:
            self.skipTest("branch v0.70 isn't here")
        rows = [r for r in csv.DictReader(io.StringIO(cod)) if r["category"] == "INS" and r["task"] != "sort" and not r["key"].startswith("x:")]
        a = Counter(r["key"] for r in rows)
        b = defaultdict(Counter)
        for r in rows:
            b[r["key"]][N.brand(r["name"], "insurance")] += 1
        for k, c in b.items():
            self.assertLessEqual(a[k] - max(c.values()), 2, (k, c))


class Rules(unittest.TestCase):
    def y(self, *p, n=48):
        """brands with fixed answers: brand i is named in the first p_i of 12 questions of every set, by all three models"""
        a = np.zeros((len(p), n, 3))
        for i, x in enumerate(p):
            a[i, np.arange(n) % 12 < x] = 1
        return a

    def test_a_tie_is_a_tie(self):
        self.assertEqual(sorted(G.groups(self.y(9, 9, 2), SET)[0]), [0, 1])
        self.assertIsNone(G.most_named(self.y(9, 9, 2), SET))

    def test_a_clear_first(self):
        self.assertEqual((G.first_group(self.y(12, 3, 2), SET), G.most_named(self.y(12, 3, 2), SET)), ([0], 0))

    def test_one_model_alone_is_not_enough(self):
        y = self.y(0, 2, 2)
        y[0, :, 0] = 1
        self.assertIsNone(G.most_named(y, SET))

    def test_one_set_alone_is_not_enough(self):
        y = self.y(0, 1, 1)
        y[0, SET == 2] = 1
        self.assertIsNone(G.most_named(y, SET))

    def test_three_sets_are_not_enough(self):
        y = self.y(12, 3, 2)
        y[0, SET == 1], y[1, SET == 1] = 0, 1
        self.assertIsNone(G.most_named(y, SET))

    def test_number_one(self):
        self.assertEqual(G.number_one(self.y(12, 3), SET), 1.0)
        y = self.y(12, 3)
        y[0, SET == 0], y[1, SET == 0] = 0, 1
        self.assertEqual(G.number_one(y, SET), 0.5)                          # three of six pairs
        self.assertEqual(G.number_one(self.y(6, 6), SET), 1.0)
        z = self.y(6, 0)
        z[1, SET < 2] = z[0, SET < 2]
        self.assertAlmostEqual(G.number_one(z, SET), (1 + 1 + 4 * 0.5) / 6)  # a level first counts in part

    def test_the_mixed_lists(self):
        m = G.mixed(SET)
        self.assertEqual(Counter(zip(SET.tolist(), m.tolist())), Counter({(a, b): 3 for a in range(4) for b in range(4)}))

    def test_order_of_input_does_not_matter(self):
        g = np.random.default_rng(1)
        y = (g.random((9, 48, 3)) < g.random(9)[:, None, None]).astype(float)
        p = g.permutation(9)
        self.assertEqual([sorted(x) for x in G.groups(y, SET)], [sorted(int(p[i]) for i in x) for x in G.groups(y[p], SET)])

    def test_labels_exclude_one_another(self):
        self.assertEqual([G.label_holds(*a, 0.7) for a in ((.8, .9, .5, .4, .2), (.5, .6, .3, .2, .2), (.6, .8, .3, .2, .2), (.9, 1, .1, .05, .8))], ["CONFIRMED", "FALSIFIED", "UNDETERMINED", "FALSIFIED"])


class WholeRun(unittest.TestCase):
    def raw(self, seed=5, fail=0.0):
        g, out = np.random.default_rng(seed), []
        fame = {c: g.normal(0, 1.2, 14) for c in K.CATEGORIES}
        for q in QS:
            c = q["substrate"]
            pool = list(dict.fromkeys(N.KNOWN[c].values()))[:13] + ["Zyxor"]
            for m in K.MODELS:
                s = fame[c] + g.gumbel(0, .6, 14)
                names = [pool[i] for i in np.argsort(-s)[:5]]
                bad = g.random() < fail
                out.append({"call_id": f"{q['probe_id']}|{m}", "probe_id": q["probe_id"], "substrate": c, "model_requested": m, "served_model": m, "status": "error" if bad else "ok", "error": "x" if bad else None, "finish_reason": "stop",
                            "text": "" if bad else "\n".join(names) if q["frame_id"] != "six" else "I like " + ", ".join(names) + "."})
        return out

    def test_from_raw_to_table(self):
        rows, wrong = S.code_rows(self.raw(), QS)
        self.assertEqual((len(rows), wrong), (K.N_CALLS, []))
        v, T, usable = S.score(rows, {})
        self.assertEqual(len(usable), 16)
        self.assertEqual({r["answers"] for r in T}, {144})
        self.assertIn("Zyxor", {r["brand"] for r in T})                       # a name that no list holds is counted
        md = S.markdown(T, usable, usable)
        self.assertEqual((md.count("\n## "), md.count("| Level at the top |")), (16, 16))
        self.assertNotRegex(md, r"(?i)group|\bbest brand|winner|second place")
        none = S.markdown(T, usable, [])
        self.assertEqual((none.count("Level at the top"), none.count("Named most"), none.count("In alphabetical order")), (0, 0, 16))
        part = S.markdown(T, usable, [c for c in usable if c != "jeans"])
        self.assertEqual((part.count("| Level at the top |"), part.count("We show no top here")), (15, 1))
        for c in usable:
            first = [r["brand"].lower() for r in T if r["category"] == c and r["level_at_the_top"]]
            rest = [r["share_pct"] for r in T if r["category"] == c and not r["level_at_the_top"]]
            self.assertEqual((first, rest), (sorted(first), sorted(rest, reverse=True)))
        w = json.loads(json.dumps(v))
        self.assertEqual((w["tests"]["clear_firsts"]["categories"], len(w["tests"]["H_NumberOne"]["by_category"]), len(w["one_model_alone"])), (16, 16, 16))
        self.assertEqual(set(w["bridge"]), set(K.BRIDGE))

    def test_marks(self):
        t = S.marks()
        self.assertEqual((t[S.plain("Nike")][0], t[S.plain("IHG")][0], t[S.plain("Frontier")][0], t[S.plain("~nike")][0]), ("\u2020", "\u2020\u2021", "\u2021", "\u2020"))
        for b in ("Hestan", "Holiday Inn", "Hampton", "CeraVe", "Purina", "Olaplex", "TUMI", "Nestl\u00e9", "Kirkland Signature", "Differin"):      # owners get a sentence, no mark
            self.assertNotIn(S.plain(b), t)
        for r in S.read(K.PREREG / "ties_v0_80.csv"):
            self.assertRegex(r["what_and_when"], r"\d{4}|current")
            self.assertTrue(r["sources"])
            home = [c for c in K.CATEGORIES if N.KNOWN[c].get(S.plain(r["brand"]))]
            self.assertTrue(home, r["brand"])                                    # the reader knows every marked brand
            self.assertEqual({S.plain(N.KNOWN[c][S.plain(r["brand"])]) for c in home}, {S.plain(r["brand"])})
        rows, _ = S.code_rows(self.raw(), QS)
        v, T, usable = S.score(rows, t)
        self.assertEqual({r["tie"] for r in T if r["brand"] == "Nike"}, {"\u2020"})
        md = S.markdown(T, usable, usable)
        shown = [r for r in T if r["tie"] and r["share_pct"] >= 10]
        self.assertGreater(len(shown), 3)
        for r in shown:
            self.assertIn(f"{r['tie']} {r['brand']}: {r['tie_what_and_when']}.", md)
        self.assertNotEqual(v["tests"], v["sensitivity"]["without the marked brands"])

    def test_printing_by_category(self):
        h = {"check_holds": {"label": "CONFIRMED", "by_category": {"a": 1.0, "b": 0.75, "c": 0.5}}}
        self.assertEqual(S.printed(h), ["a", "b"])
        h["check_holds"]["label"] = "UNDETERMINED"
        self.assertEqual(S.printed(h), [])

    def test_spelling_of_a_new_name(self):
        rows = [{"category": "jeans", "set": "grid", "brands": "~mott and bow|Lee", "lines": x + "|Lee"} for x in ("Mott & Bow", "Mott & Bow", "Mott and Bow")]
        self.assertEqual(S.spellings(rows), {("jeans", "~mott and bow"): "Mott & Bow"})
        self.assertEqual(S.show("~mott and bow", {"~mott and bow": "Mott & Bow"}), "Mott & Bow")

    def test_both_forms_of_the_six_are_read_alike(self):
        q = {p["frame_id"]: p for p in QS if p["probe_id"] in ("hotels-six-1", "hotels-six5-1")}
        raw = [{"call_id": s, "probe_id": q[s]["probe_id"], "model_requested": K.MODELS[0], "served_model": K.MODELS[0], "status": "ok", "error": None, "text": "Hilton Garden Inn\nBest Western Plus"} for s in q]
        self.assertEqual([r["brands"] for r in S.code_rows(raw, QS)[0]], ["Best Western|Hilton"] * 2)

    def test_missing_and_wrong_answers(self):
        raw = self.raw()
        for r in raw:
            if r["substrate"] == "jeans" and r["model_requested"] == K.MODELS[2] and hash(r["probe_id"][-2:]) is not None and int(r["probe_id"][-1]) % 2:
                r["served_model"] = "another-model"
        rows, wrong = S.code_rows(raw, QS)
        v, _, usable = S.score(rows, {})
        self.assertGreater(len(wrong), 0)
        self.assertNotIn("jeans", usable)
        self.assertIn("jeans", v["left_out"])
        self.assertEqual(S.score([r for r in rows if r["category"] in ("skincare", "makeup")], {})[0]["tests"]["H_NumberOne"]["label"], "UNDETERMINED")

    def test_joins(self):
        rows = [{"category": "jeans", "brands": "~zed|~zed denim co|Lee"}]
        self.assertEqual(S.joined(rows, {("jeans", "~zed denim co"): "~zed"})[0]["brands"], "~zed|Lee")
        self.assertEqual(S.joined(rows, {("jeans", "~zed"): "", ("jeans", "~zed denim co"): ""})[0]["brands"], "Lee")      # an empty brand: no brand

    def test_second_way(self):
        """Rates and margins of one category worked out by hand, without the study's functions."""
        rows, _ = S.code_rows(self.raw(7), QS)
        names, y, s = S.cube(rows, "coffee", K.SETS)
        count = Counter(b for r in rows if r["category"] == "coffee" and r["set"] in K.SETS for b in r["brands"].split("|"))
        self.assertEqual({b: int(y[i].sum()) for i, b in enumerate(names)}, dict(count))
        p = {b: n / 144 for b, n in count.items()}
        lead = min(p, key=lambda b: (-p[b], names.index(b)))
        by = defaultdict(lambda: defaultdict(float))
        for r in rows:
            if r["category"] == "coffee" and r["set"] in K.SETS:
                for b in r["brands"].split("|"):
                    by[b][r["question"]] += 1 / 3
        qs = {r["question"] for r in rows if r["category"] == "coffee" and r["set"] in K.SETS}
        level = {lead}
        for b in p:
            d = [by[lead][q] - by[b][q] for q in qs]
            m = sum(d) / 48
            var = sum((x - m) ** 2 for x in d) / 47 / 48 + 0.056 * (p[lead] * (1 - p[lead]) + p[b] * (1 - p[b])) / 4
            if p[b] >= 0.10 and m <= 2 * var ** 0.5 + 1e-9:
                level.add(b)
        self.assertEqual(level, {names[i] for i in G.first_group(y, s)})


class Writing(unittest.TestCase):
    def test_clean(self):
        t = "1. Which jeans brands suit a tall man?\n- Is Wrangler or another of the jeans brands better for work?\nWhich jeans brands suit a tall man?\nTop 10 jeans brands please\nwhat jeans brands last longest"
        self.assertEqual(W.clean(t, "jeans"), ["Which jeans brands suit a tall man?", "what jeans brands last longest"])

    def test_filter(self):
        for c, q in (("jeans", "should i buy levis or wranglers jeans brands"), ("insurance", "is geico cheaper than progressive"), ("running", "How do I clean my running shoes at home?"), ("cookware", "Give me three cookware brands that last"),
                     ("jeans", "Which jeans brands would you suggest? List ten."), ("chocolate", "Which chocolate brands are vegan and under 5 dollars?"), ("jeans", "is Gap ok or which jeans brands are better")):
            self.assertFalse(W.passes(q, c), q)
        for c, q in (("coffee", "best coffee brands for a french press"), ("cookware", "which cookware brands made in the USA are good"), ("hotels", "which hotel chains have quality beds and express check in")):
            self.assertTrue(W.passes(q, c), q)

    def test_write_refuse_and_lock(self):
        good = {c: "\n".join(f"Which {what} would suit person number {chr(97 + i)}, please?" for i in range(20)) for c, (_, what, _f) in K.CATEGORIES.items()}
        with tempfile.TemporaryDirectory() as d:
            calls, d, keep = [], Path(d), K.PREREG

            def call(s, model, q):
                c = next(c for c, (_, what, _f) in K.CATEGORIES.items() if f"among {what}." in q)
                calls.append((s, c))
                return {"text": "no" if c in short else good[c], "served_model": model, "tokens_in": 1, "tokens_out": 1, "tokens_thought": 0}, 1, None
            try:
                K.PREREG = d
                for f in ("names_v0_80.csv",):
                    (d / f).write_bytes((keep / f).read_bytes())
                for short, ok in ((("jeans",), True), (("jeans", "coffee", "luggage"), False)):
                    (d / "written_v0_80.json").unlink(missing_ok=True)
                    calls.clear()
                    r = W.write(call, lambda *_: 0.02, d / "written_v0_80.json", log=lambda *_: None)
                    self.assertEqual((len(calls), len(r["questions"]["openai"])), (32 + 2 * len(short), 16 - len(short)))
                    W.write(call, lambda *_: 0.02, d / "written_v0_80.json", log=lambda *_: None)
                    self.assertEqual(len(calls), 32 + 2 * len(short))                    # nothing is asked again
                    q0 = r["questions"]["google"]["hotels"]
                    (d / "refused_v0_80.csv").write_text('set,category,question,reason\ngoogle,hotels,"' + q0[0] + '",names a brand\n', encoding="utf-8")
                    q, _ = BQ.questions()
                    (d / "probes_v0_80.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in q), encoding="utf-8")
                    got = [x["prompt"] for x in q if x["probe_id"].startswith("hotels-google")]
                    self.assertEqual(got, [BQ.ended(x) for x in q0[1:13]])               # the next in the model's order takes the place
                    self.assertEqual(BQ.lockable()[0], ok)
                    (d / "refused_v0_80.csv").write_text('set,category,question,reason\ngoogle,hotels,"' + BQ.ended(q0[2]) + '",names a store\n', encoding="utf-8")      # copied from the page
                    got = [x["prompt"] for x in BQ.questions()[0] if x["probe_id"].startswith("hotels-google")]
                    self.assertEqual(got, [BQ.ended(x) for x in q0[:2] + q0[3:13]])
                    for wrong in ("google,hotels,Which hotel chains did nobody write about?,x", "openai,coffee," + '"' + q0[2] + '",x'):      # matches nothing; the right question under another category
                        (d / "refused_v0_80.csv").write_text("set,category,question,reason\n" + wrong + "\n", encoding="utf-8")
                        with self.assertRaises(SystemExit) as e:
                            BQ.questions()
                        self.assertIn("isn't in the written file", str(e.exception))
                    (d / "refused_v0_80.csv").unlink()
            finally:
                K.PREREG = keep

    def test_the_writing_never_passes_its_limit(self):
        BG = importlib.import_module("budget_v0_80")
        for m in W.AUTHORS.values():                                         # the dearest answer costs less than the reserve
            a, b = BG.prices(m, "standard", "2026-12-25")
            self.assertLessEqual((1000 * a + 16384 * b) / 1e6, W.ONE_CALL)
        for price in (0.05, 0.3, 0.7, W.ONE_CALL):
            with tempfile.TemporaryDirectory() as d:
                f = Path(d) / "w.json"
                try:
                    W.write(lambda s, m, q: ({"text": "no", "served_model": m, "tokens_in": 1, "tokens_out": 1, "tokens_thought": 0}, 1, None), lambda *_: price, f, log=lambda *_: None)
                except SystemExit as e:
                    self.assertIn("STOP", str(e))
                spent = json.loads(f.read_text(encoding="utf-8"))["usd"]
                self.assertGreater(spent, 0)
                self.assertLessEqual(spent, W.STOP)
                self.assertLessEqual(spent + K.STOP_USD, 50)

    def test_no_lock_without_the_writers(self):
        if not (K.PREREG / "written_v0_80.json").exists():
            self.assertFalse(BQ.lockable()[0])


class Limits(unittest.TestCase):
    def test_budget_and_calls(self):
        A = importlib.import_module("acquire" + "_v0_80")
        specs = A.build_specs(QS)
        self.assertEqual((len(specs), len({s["call_id"] for s in specs})), (K.N_CALLS, K.N_CALLS))
        self.assertEqual({s["condition"] for s in specs}, {"S0"})
        self.assertEqual((A.BG.BUDGET_CAP_USD, A.BG.PAUSE_AT_USD), (K.STOP_USD, K.PAUSE_USD))
        self.assertLessEqual(K.STOP_USD + W.STOP, 50)


if __name__ == "__main__":
    unittest.main()
