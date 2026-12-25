#!/usr/bin/env python3
"""Tests of "Does your line work on AI?" on made-up answers. Every socket is blocked and no key is read.
Run: python3 osf/v85/scripts/tests/test_v0_85.py"""
import contextlib
import io
import json
import socket
import subprocess
import sys
import tempfile
import unittest
import unittest.mock
import warnings
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "checks"))


def _blocked(*a, **k):
    raise AssertionError("network blocked in tests")


socket.socket.connect = _blocked
socket.create_connection = _blocked

import _fork_v0_85 as FK              # noqa: E402
import acquire_v0_85 as AQ            # noqa: E402
import budget_v0_85 as BG             # noqa: E402
import build_v0_85 as B               # noqa: E402
import check_models_v0_85 as CM       # noqa: E402
import config_v0_85 as K              # noqa: E402
import cost_estimate_v0_85 as CE      # noqa: E402
import lines_v0_85 as L               # noqa: E402
import read_v0_85 as RD               # noqa: E402
import rules_v0_85 as R               # noqa: E402
import score_v0_85 as S               # noqa: E402
import second_scorer_v0_85 as S2      # noqa: E402

Q = [json.loads(x) for x in (K.PREREG / "probes_v0_85.jsonl").read_text(encoding="utf-8").splitlines()]
LINES = {r["unit"]: r for r in S.file("lines_v0_85.csv")}
OWNER = {a["asset"]: a["owner"] for a in S.file("assets_v0_85.csv")}
TOP = {k: max((r for r in B.naming() if r["kind"] == k), key=lambda r: float(r["naming_rate"]))["brand"] for k in L.KINDS}
quiet = lambda *_: None               # noqa: E731

# made-up AIs, as rules: question -> answer
leader = lambda p, i: TOP[p["kind"]]      # noqa: E731
slogans = lambda p, i: (OWNER[p["unit"]] or "none") if p["arm"] in "FK" else TOP[p["kind"]]      # noqa: E731
ideas = lambda p, i: LINES[p["unit"]]["brand"] if p["arm"] == "M" else slogans(p, i)      # noqa: E731
half = lambda p, i: ideas(p, i) if i % 4 == 0 else slogans(p, i)      # noqa: E731
checked = lambda p, i: ideas(p, i) if p["arm"] != "M" or LINES[p["unit"]]["can_be_checked"] == "1" else TOP[p["kind"]]      # noqa: E731


def records(rule, bad=()):
    return [{"call_id": AQ.call_id(p["substrate"], p["phase"], p["probe_id"], m, "S0", 1), "probe_id": p["probe_id"], "model_requested": m, "served_model": m, "status": "ok", "text": rule(p, i)}
            for i, p in enumerate(Q) for m in K.MODELS if m not in bad]


def result(rule, bad=()):
    return S.verdicts(S.coded({r["call_id"]: r for r in records(rule, bad)}))


class Design(unittest.TestCase):
    def test_comes_out_the_same(self):
        for f, t in B.build().items():
            self.assertEqual((K.PREREG / f).read_text(encoding="utf-8"), t, f)
        self.assertEqual((K.PREREG / "spellings_v0_85.csv").read_text(encoding="utf-8"), RD.spellings_file())

    def test_numbers(self):
        self.assertEqual((len(LINES), len(L.KINDS), len(Q), K.N_CALLS), (77, 8, K.N_PROBES, 3 * K.N_PROBES))
        self.assertEqual(Counter(p["arm"] for p in Q), {"M": 308, "N": 64, "F": 180, "K": 16})
        self.assertGreaterEqual(min(Counter(r["kind"] for r in LINES.values()).values()), 4)

    def test_no_idea_shares_a_word_with_its_line_or_names_a_brand(self):
        self.assertEqual(B.faults(B.lines()), [])
        self.assertTrue(B.faults([{**next(r for r in B.lines() if r["brand"] == "Chevrolet"), "idea_a": "has the heartbeat of a nation"}]))

    def test_no_question_holds_its_answer(self):
        for p in Q:
            if p["arm"] in "MNK":
                self.assertEqual([b for b in {r["brand"] for r in B.naming() if r["kind"] == p["kind"]} if f" {RD.bare(b)} " in f" {RD.bare(p['prompt'])} "], [], p["prompt"])
            else:
                self.assertNotIn(f" {RD.bare(OWNER[p['unit']])} ", f" {RD.bare(p['prompt'])} ")

    def test_no_public_file_holds_the_scores_of_the_other_firm(self):
        self.assertTrue(subprocess.run(["git", "check-ignore", "-q", str(K.SCORES)], cwd=K.ROOT).returncode == 0)
        for f in K.PREREG.rglob("*.csv"):
            self.assertNotIn("score", f.read_text(encoding="utf-8").splitlines()[0].lower(), f.name)
        for f in ("lines_v0_85.csv", "inputs/lines_considered_v0_85.csv"):      # nor their order
            r = [(list(L.KINDS).index(x["kind"]), B.plain(x["brand"])) for x in S.file(f)]
            self.assertEqual(r, sorted(r), f)

    def test_the_same_question_for_every_line_of_a_kind(self):
        for p in Q:
            if p["arm"] == "M":
                r = LINES[p["unit"]]
                idea = r["idea_" + p["cell"][5]]
                self.assertIn(idea, p["prompt"])
                self.assertNotIn(r["line"].rstrip("."), p["prompt"])


class Reader(unittest.TestCase):
    def test_every_spelling_in_many_forms(self):
        """Possessives, dashes, bold, links, brackets, raised figures, bullets, small letters and capitals."""
        forms = ["{}", "{}.", "**{}**", "*{}*", "`{}`", "- {}", "1. {}", "{}'s", "{}\u2019s", "**{}**'s", "{}\u2014a good choice", "{} \u2014 a good choice", "{}\u2013yes", "{} - yes", "{}: yes", "({})", "[{}]", "\u201c{}\u201d", "[{}](https://www.example.com/a)",
                 "{}\u00b9", "{}\u00ae", "{}\u2122", "\u2705 {}", "| {} |", "# {}", "I'd choose {}.", "https://www.example.com\u2014{}", "~~{}~~", "\n\n{}\n", "{}!"]
        for k, t in RD.table().items():
            for r in B.naming():
                if r["kind"] != k:
                    continue
                for f in forms:
                    for w in (r["brand"], r["brand"].lower(), r["brand"].upper(), r["brand"].replace("'", "\u2019")):
                        self.assertEqual(RD.names(f.format(w), k), [r["brand"]], (k, f, w))
                        self.assertEqual(S2.read(f.format(w), {" ".join(s): b for s, b in t.items()}), [r["brand"]], (k, f, w))

    def test_two_names(self):
        for k in L.KINDS:
            b = [r["brand"] for r in B.naming() if r["kind"] == k]
            for x, y in zip(b, b[1:]):
                for f in ("{} and {}", "{}, {}", "{}\n{}", "{} or {}", "{} / {}", "- {}\n- {}", "{}; {}"):
                    self.assertEqual(RD.names(f.format(x, y), k), [x, y], (k, f, x, y))

    def test_nobody_and_others(self):
        for t in ("none", "None.", "none comes to mind", "No brand comes to mind.", "I don't connect these words with any airline.", "N/A", "**None**", "\u201cnone\u201d"):
            self.assertEqual(RD.names(t, "airlines"), [], t)
        self.assertEqual(RD.names("Emirates, Delta", "airlines"), ["other: emirates", "Delta"])
        self.assertEqual(RD.names("American Eagle", "clothing stores"), ["American Eagle"])
        self.assertEqual(RD.names("KFC (Kentucky Fried Chicken)", "fast food"), ["KFC"])

    def test_common_words_in_prose(self):
        t = "If you need a mini car that fits every gap in town and is ready to ram the curb, look for a used one"
        self.assertEqual(RD.names(t, "cars"), [])
        self.assertEqual(RD.names(t + ", for example a Mini.", "cars"), ["Mini"])

    def test_two_readers_agree(self):
        t = {k: {" ".join(s): b for s, b in v.items()} for k, v in RD.table().items()}
        for r in (leader, slogans, ideas):
            for x, p in zip(records(r)[::3], Q):
                self.assertEqual(RD.names(x["text"], p["kind"]), S2.read(x["text"], t[p["kind"]]))


class Rule(unittest.TestCase):
    def test_simple_ais_get_the_right_label(self):
        for name, rule, want in (("leader", leader, "FALSIFIED"), ("slogans by heart", slogans, "FALSIFIED"), ("ideas", ideas, "CONFIRMED"), ("ideas in a quarter", half, "CONFIRMED"), ("claims that can be checked", checked, "CONFIRMED")):
            self.assertEqual(result(rule)["label"], want, name)
        v = result(slogans)
        self.assertTrue(v["nearly_every_line_known"])
        self.assertEqual((v["leader"], v["made_up_lines_given_a_brand"]), ("LEADER AHEAD", 0.0))
        self.assertEqual(result(ideas)["leader"], "OWNER AHEAD")
        self.assertEqual(result(checked)["checkable"], "CHECKABLE CLAIMS LEAD MORE")

    def test_an_ai_that_names_one_brand_whatever_is_asked_has_no_lift(self):
        self.assertAlmostEqual(result(leader)["lift"][0], 0.0, 12)

    def test_uniqueness_is_the_share_of_naming_answers_with_no_rival(self):
        rule = lambda p, i: "none" if p["arm"] == "F" and p["probe_id"].endswith("-1") else OWNER[p["unit"]] + ", Zzyzx" if p["arm"] == "F" else slogans(p, i)      # noqa: E731
        a = result(rule)["assets"][0]
        self.assertEqual((a["fame"], a["uniqueness"], a["links_to_owner"]), (0.5, 0.0, 0.5))

    def test_fame_weighs_the_models_the_same_when_answers_are_missing(self):
        rows = S.coded({r["call_id"]: r for r in records(ideas) if not (r["model_requested"] == K.MODELS[0] and r["probe_id"] == "F-f01-1")})
        for r in rows:
            r["names"] = "Zzyzx" if r["model"] == K.MODELS[1] and r["unit"] == "f01" else r["names"]
        self.assertAlmostEqual(S.assets(rows)[0]["fame"], 2 / 3, 9)

    def test_edges(self):
        self.assertEqual([R.main_label(x) for x in ([.10, .001, .2], [.10, -.001, .2], [.05, .01, .0999], [.05, .01, .10])], ["CONFIRMED", "UNDETERMINED", "FALSIFIED", "UNDETERMINED"])

    def test_faults(self):
        self.assertEqual(result(ideas, bad=(K.MODELS[0],))["label"], "UNDETERMINED")
        self.assertIn("gave a brand", result(lambda p, i: "none" if p["arm"] in "MN" and i % 2 else ideas(p, i))["why"])

    def test_the_second_scorer(self):
        sc = B.score_of()
        self.assertEqual(sc, S2.people_of(K.STUDY))
        for rule in (leader, slogans, ideas, half, checked):
            v, o = result(rule), S2.score(K.STUDY, records(rule), sc)
            for k in ("label", "leader", "checkable", "link", "leaders"):
                self.assertEqual(o[k], v[k], k)
            for k in ("lift", "leader_less_owner", "checkable_less_other", "known_to_people_and_lift"):
                for a, b in zip(o[k], v[k]):
                    self.assertAlmostEqual(a, b, 4)


class Collector(unittest.TestCase):
    def test_fork(self):
        if subprocess.run(["git", "cat-file", "-e", "84a564b8"], cwd=K.ROOT, capture_output=True).returncode:
            self.skipTest("v0.79's draft isn't in this copy")
        for f in FK.FILES:
            self.assertEqual((K.STUDY / "scripts" / f"{f}_v0_85.py").read_text(encoding="utf-8"), FK.generate(f), f)

    def test_dry_run(self):
        s = io.StringIO()
        with contextlib.redirect_stdout(s):
            self.assertEqual(AQ.dry_run(), 0)
        self.assertIn(f"TOTAL calls: {K.N_CALLS} (expected {K.N_CALLS}) -> OK", s.getvalue())
        self.assertIn("nothing sent", s.getvalue())

    def rehearse(self, tokens, d):
        path, by, n = Path(d) / "raw.jsonl", {p["probe_id"]: (p, i) for i, p in enumerate(Q)}, [0]
        led = BG.Ledger(path, Path(d) / "state.json")

        def sender(s):
            m = s["model"]
            n[0] += 1
            out = {"text": ideas(*by[s["probe_id"]]), "served_model": m["model_id"], "finish_reason": "stop", "tokens_in": 60, "tokens_out": tokens, "tokens_thought": 0}
            return AQ._record(s, out, "ok", None, 1, False, AQ._now(), AQ._now(), [AQ._part(out, m["mode"], "S0")])
        run = lambda specs, ledger, write: AQ.run_sync(specs, ledger, write, sender=sender, sleep=quiet)      # noqa: E731
        st = AQ.run_collection(AQ.build_specs(AQ.load_probes()), led, path, {"batch": run, "standard": run}, log=quiet, write=AQ.make_writer(path, quiet))
        return st, led, path, n[0]

    def test_end_to_end_and_resume(self):
        with tempfile.TemporaryDirectory() as d:
            st, led, path, n = self.rehearse(200, d)
            self.assertEqual((st, n), ("done", K.N_CALLS))
            self.assertEqual(self.rehearse(200, d)[3], 0)      # nothing is sent twice
            old, AQ.RAW_PATH, data, K.DATA = AQ.RAW_PATH, path, K.DATA, Path(d) / "data"
            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    S.main(["--served"]), S.main(["--others"]), S.main(["--run"])
                    with self.assertRaises(SystemExit):
                        S.main(["--run"])      # once
                self.assertEqual(json.loads((K.DATA / "v85_verdicts.json").read_text())["label"], "CONFIRMED")
            finally:
                AQ.RAW_PATH, K.DATA = old, data

    def test_the_money_stops(self):
        with tempfile.TemporaryDirectory() as d:
            st, led, _, _ = self.rehearse(3000, d)
            self.assertEqual(st, "pause")
            self.assertLess(led.spent(), K.PAUSE_USD + 1)
            led.approve("past_80", "test")
            st, led, _, _ = self.rehearse(3000, d)
            self.assertEqual(st, "stop")
            self.assertLessEqual(led.spent(), K.STOP_USD)
            self.assertEqual(K.STOP_USD, 40.0)

    def test_refusals(self):
        for t in (datetime(2026, 12, 25, tzinfo=timezone.utc), datetime(2027, 2, 2, tzinfo=timezone.utc)):
            with self.assertRaises(SystemExit):
                AQ.window_open_guard(t)
        with self.assertRaises(SystemExit):
            AQ.other_collection_guard({1: (0, "x"), 5: (1, "python acquire_v0_99.py --collect")}, me=1000)
        self.assertEqual(AQ.confirm_no_sampling_params(), [])
        self.assertIn("LK.lock_commit()", (K.STUDY / "scripts/acquire_v0_85.py").read_text())
        self.assertNotIn("gate_guard", (K.STUDY / "scripts/acquire_v0_85.py").read_text())

    def test_cost_and_models(self):
        self.assertEqual(json.loads((K.PREREG / "cost_estimate_v0_85.json").read_text()), json.loads(json.dumps(CE.main())))
        self.assertLess(CE.main()["total"]["high"], K.STOP_USD)
        with unittest.mock.patch.dict("os.environ", {k: "none" for k in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "GOOGLE_API_KEY")}):
            self.assertTrue(all(v["available"] for v in CM.check(lambda *a: 200).values()))
            with self.assertRaises(SystemExit):
                CM.check(lambda *a: 500)


class Texts(unittest.TestCase):
    def test_the_registration_says_what_the_files_say(self):
        t = (K.PREREG / "PRE_REGISTRATION_v0_85.md").read_text(encoding="utf-8")
        c = CE.main()["total"]
        for x in [f"${c['expected']:.2f}", f"${c['high']:.2f}", f"{K.N_CALLS:,}", str(K.N_PROBES), S.LIMIT, S.PASS, S.SMALL, *S.TEXT.values(), *S.SIDE.values(), *L.INVENTED.values()]:
            self.assertIn(x, t)
        for r in LINES.values():
            self.assertIn(f"| {r['brand']} | {r['line']} | {r['idea_a']} | {r['idea_b']} | {'yes' if r['can_be_checked'] == '1' else 'no'} |", t)
        for r in json.loads((K.DESIGN / "made_up_ais_v0_85.json").read_text(encoding="utf-8"))["rows"]:
            self.assertIn(f"| {r['made_up_ai']} | {100 * r['owner_named_on_its_idea']:.0f}% | {100 * r['lift']:.0f} | {r['confirmed']} / {r['undetermined']} / {r['falsified']} | {r['leader_ahead']} / {r['owner_ahead']} | {r['better_known_lead_more']} / {r['little_link']} | {r['checkable_lead_more']} / {r['moods_lead_more']} |", t)


if __name__ == "__main__":
    warnings.simplefilter("ignore")
    unittest.main(warnings="ignore")
