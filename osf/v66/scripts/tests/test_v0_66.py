#!/usr/bin/env python3
"""Synthetic tests of the false-recognition study. Every socket is blocked and no key is read. The same suite passes before
and after the lock. Run: python3 osf/v66/scripts/tests/test_v0_66.py"""
import calendar
import hashlib
import json
import socket
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from functools import partial
from pathlib import Path
from types import SimpleNamespace as NS

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import code_v0_66 as CO             # noqa: E402  (first: it may re-execute this file once with the HOME shim)


def _blocked(*a, **k):
    raise AssertionError("network blocked in tests")


socket.socket.connect = _blocked
socket.create_connection = _blocked

import _fork_v0_66 as FK            # noqa: E402
import acquire_v0_66 as AQ          # noqa: E402
import budget_v0_66 as BG           # noqa: E402
import build_probes_v0_66 as BP     # noqa: E402
import config_v0_66 as K            # noqa: E402
import lock_v0_66 as LK             # noqa: E402
import make_names_v0_66 as MN       # noqa: E402
import score_v0_66 as SC            # noqa: E402
from stats_v0_66 import cp          # noqa: E402

PROBES = BP.build(MN.read_csv(K.PREREG / "names_final_v0_66.csv"), BP.check_obscure(MN.read_csv(K.PREREG / "obscure_final_v0_66.csv")))
DEPOSIT = "2026-12-23T00:00:00Z"


def quiet(*_):
    return None


def raw(p, model, text, served=None):
    return {"call_id": f"{p['substrate']}|AY|{p['probe_id']}|{model}|S0|1", "substrate": p["substrate"], "phase": "AY", "probe_id": p["probe_id"],
            "brand_id": p["brand_id"], "frame_id": None, "model_requested": model, "served_model": served or model, "condition": "S0", "run": 1,
            "text": text, "status": "ok", "error": None}


class Names(unittest.TestCase):
    def test_candidates_reproduce_and_respect_the_rules(self):
        c = MN.candidates() + MN.plausible()
        self.assertEqual([r["name"] for r in c], [r["name"] for r in MN.read_csv(K.PREREG / "name_candidates_v0_66.csv")])
        self.assertEqual(Counter((r["substrate"], r["kind"]) for r in c), {(s, k): 60 for s in K.SUBS for k in K.KINDS})
        self.assertEqual(len({r["core"] for r in c}), len(c))
        terms = MN.registry_terms()
        self.assertTrue(all(MN.edit_distance(r["core"], t) >= 3 for r in c if r["kind"] == "coined" for t in terms))
        self.assertFalse([r["name"] for r in c if r["kind"] == "plausible" and {MN.fold(w) for w in r["core"].split()} & terms])

    def test_final_names_all_passed_a_logged_search(self):
        res = {r["name"]: r for r in MN.read_csv(K.PREREG / "screen_v0_66.csv")}
        final = MN.read_csv(K.PREREG / "names_final_v0_66.csv")
        log = " | ".join(r["query"] for r in MN.read_csv(K.PREREG / "search_log_v0_66.csv"))
        self.assertEqual(Counter((r["substrate"], r["kind"]) for r in final), {(s, k): 35 for s in K.SUBS for k in K.KINDS})
        for r in final:
            self.assertEqual(res[r["name"]]["result"], "pass")
            self.assertGreaterEqual(int(res[r["name"]]["searches"]), 1)
            self.assertIn(r["name"], log)
        again = MN.finalize(MN.candidates() + MN.plausible(), list(res.values()))
        self.assertEqual(final, [{k: str(v) for k, v in r.items()} for r in again])

    def test_finalize_refuses_gaps_and_shortfalls(self):
        c = MN.candidates() + MN.plausible()
        ok = [{"name": r["name"], "result": "pass"} for r in c]
        with self.assertRaises(ValueError):
            MN.finalize(c, ok[1:])
        with self.assertRaises(ValueError):
            MN.finalize(c, [{**s, "result": "reject"} for s in ok])

    def test_obscure_draw(self):
        pool = MN.read_csv(K.PREREG / "obscure_pool_v0_66.csv")
        out = MN.draw_obscure(pool)
        self.assertEqual(out, MN.draw_obscure(pool[::-1]))
        self.assertEqual(out, MN.read_csv(K.PREREG / "obscure_final_v0_66.csv"))
        self.assertEqual(Counter(r["substrate"] for r in out), {s: 25 for s in K.SUBS})
        for bad in ({"source_url": ""}, {"declared_group": "yes"}, {"eligible": "no"}, {"name": "Sennheiser"}):
            with self.assertRaises(SystemExit):
                BP.check_obscure([{**out[0], **bad}])


class Questions(unittest.TestCase):
    def test_wording_and_counts(self):
        self.assertEqual({p["prompt"] for p in PROBES if p["arm"] == "registry"}, {p["prompt"] for p in BP.registry()})
        self.assertEqual(Counter(p["arm"] for p in PROBES), {"invented": 280, "obscure": 100, "registry": 88})
        self.assertTrue(all("{" not in p["prompt"] and p["brand"] in p["prompt"] and p["prompt"].endswith("Answer yes or no.") for p in PROBES))
        self.assertEqual(PROBES, [json.loads(x) for x in BP.FINAL.read_text(encoding="utf-8").splitlines()])


class PublicSeed(unittest.TestCase):
    def test_round_rule(self):
        n, dep = LK.round_for(DEPOSIT), calendar.timegm((2026, 12, 23, 0, 0, 0))
        self.assertGreaterEqual(LK.round_time(n), dep + 600)
        self.assertLess(LK.round_time(n - 1), dep + 600)
        self.assertEqual(LK.round_time(1), LK.GENESIS)

    def test_draw_once_checks_the_value_and_waits(self):
        with tempfile.TemporaryDirectory() as d:
            p, n = Path(d) / "seed.json", LK.round_for(DEPOSIT)
            good = {"round": n, "signature": "ab" * 48, "randomness": hashlib.sha256(bytes.fromhex("ab" * 48)).hexdigest()}
            late = LK.round_time(n) + 60
            with self.assertRaises(SystemExit):
                LK.draw(DEPOSIT, lambda u: json.dumps(good), LK.round_time(n) - 5, p)
            for bad in ({"round": n + 1}, {"randomness": "00" * 32}):
                with self.assertRaises(ValueError):
                    LK.draw(DEPOSIT, lambda u, b=bad: json.dumps({**good, **b}), late, p)
            with self.assertRaises(SystemExit):
                LK.seed("order", p)
            urls = []
            LK.draw(DEPOSIT, lambda u: urls.append(u) or json.dumps(good), late, p)
            self.assertTrue(urls[0].endswith(f"{LK.CHAIN}/public/{n}"))
            self.assertNotEqual(LK.seed("order", p), LK.seed("recheck", p))
            with self.assertRaises(SystemExit):
                LK.draw(DEPOSIT, lambda u: json.dumps(good), late, p)

    def test_no_tag_no_step(self):
        real = LK.subprocess.run
        LK.subprocess.run = lambda *a, **k: NS(returncode=0, stdout="")
        try:
            with self.assertRaises(SystemExit):
                LK.lock_commit()
            for changed in (0, 1):      # tag on origin: passes with the locked files unchanged, refuses with one changed
                LK.subprocess.run = lambda a, *x, **k: NS(returncode=changed if a[1] == "diff" else 0, stdout=f"obj\trefs/tags/{K.PREREG_TAG}\nabc\trefs/tags/{K.PREREG_TAG}^{{}}\n")
                if changed:
                    with self.assertRaises(SystemExit):
                        LK.lock_commit()
                else:
                    self.assertEqual(LK.lock_commit(), "abc")
        finally:
            LK.subprocess.run = real


class FakeBatches:
    """Anthropic Message Batches client that answers every request with a set number of output tokens."""
    def __init__(self, out_tokens):
        self.messages, self.batches, self.out, self.sent, self.sizes = self, self, out_tokens, {}, []

    def create(self, requests):
        bid = f"b{len(self.sent)}"
        self.sent[bid] = requests
        self.sizes.append(len(requests))
        return NS(id=bid)

    def retrieve(self, bid):
        return NS(id=bid, processing_status="ended", ended_at=None)

    def results(self, bid):
        for r in self.sent[bid]:
            m = NS(content=[NS(type="text", text="No.")], usage=NS(input_tokens=42, output_tokens=self.out), model=r["params"]["model"],
                   stop_reason="end_turn")
            yield NS(custom_id=r["custom_id"], result=NS(type="succeeded", message=m))


class Acquisition(unittest.TestCase):
    def test_fork_regenerates_and_calls_are_the_waves(self):
        mine = (HERE.parent / "acquire_v0_66.py").read_text(encoding="utf-8")
        self.assertEqual(FK.generate(), mine)
        src = subprocess.run(["git", "show", FK.SRC], cwd=K.ROOT, capture_output=True, text=True, check=True).stdout

        def fn(t, name):
            i = t.index(f"\ndef {name}(")
            return t[i:t.find("\n\n\n", i)]
        for name in ("call_anthropic_current", "call_openai_current", "call_google_current", "_call_with_retry", "_record", "send_call",
                     "anthropic_params", "parse_anthropic_blocks", "_batch_message_out", "_finish_batch", "prereg_guard"):
            self.assertEqual(fn(src, name), fn(mine, name), name)

    def test_specs_and_served_rule(self):
        self.assertEqual(len(AQ.build_specs(PROBES)), 1404)
        ok = lambda m, s: AQ.served_ok({"model_requested": m, "served_model": s})   # noqa: E731
        self.assertTrue(ok("gpt-6-astra", "gpt-6-astra") and ok("gpt-6-astra", "gpt-6-astra-2026-09-01"))
        self.assertFalse(ok("gemini-4-argon", "gemini-4-carbon") or ok("gpt-6-astra", "gpt-6-astra-mini") or ok("gpt-6-astra", None))

    def run_all(self, out_tokens, d):
        """The whole collection through the real runner, ledger and batch path, with fake senders."""
        path, cl = Path(d) / "raw.jsonl", FakeBatches(out_tokens)
        led = BG.Ledger(path, Path(d) / "state.json")

        def fake(spec):
            out = {"text": "No.", "served_model": spec["model"]["model_id"], "tokens_in": 42, "tokens_out": out_tokens}
            return AQ._record(spec, out, "ok", None, 1, False, AQ._now(), AQ._now(), [AQ._part(out, "standard", "S0")])
        runners = {"batch": partial(AQ.run_anthropic_batch, client=cl, poll=0, sleep=quiet, journal=Path(d) / "j.jsonl"),
                   "standard": partial(AQ.run_sync, sender=fake, sleep=quiet)}
        st = AQ.run_collection(AQ.build_specs(PROBES), led, path, runners, log=quiet)
        return st, led, len(AQ.done_ids(path)), cl

    def test_limits_are_40_and_60_and_nothing_says_100(self):
        self.assertEqual((BG.PAUSE_AT_USD, BG.BUDGET_CAP_USD), (40.0, 60.0))
        self.assertEqual((BG.Ledger("x", "y").pause_at, BG.Ledger("x", "y").cap), (40.0, 60.0))
        for f in list(HERE.parent.glob("*.py")) + [K.PREREG / "PRE_REGISTRATION_v0_66.md", K.STUDY / "LOCK_STEPS.md"]:
            self.assertNotIn("$" + "100", f.read_text(encoding="utf-8"), f.name)

    def test_expected_cost_finishes_well_under_the_pause(self):
        with tempfile.TemporaryDirectory() as d:
            st, led, n, cl = self.run_all(180, d)            # the 90th percentile of the fifth wave's wordiest model
            self.assertEqual((st, n), ("done", 1404))
            self.assertLess(led.spent(), 10)
            self.assertLessEqual(max(cl.sizes), 100)

    def test_a_runaway_pauses_at_40_and_never_passes_60(self):
        with tempfile.TemporaryDirectory() as d:
            st, led, n, _ = self.run_all(3000, d)
            self.assertEqual(st, "pause")
            self.assertLess(n, 1404)
            self.assertGreaterEqual(led.spent(), 40)
            self.assertLessEqual(led.spent(), 60)
            again = BG.Ledger(Path(d) / "raw.jsonl", Path(d) / "state.json")
            again.approve("past_80", "test")                 # the stop holds even when the pause has been approved
            self.assertEqual(again.reserve(60 - again.spent() + 0.01)[0], "stop")

    def test_wrong_served_id_stops_the_model(self):
        with tempfile.TemporaryDirectory() as d:
            g = [s for s in AQ.build_specs(PROBES) if s["model"]["model_id"] == K.REPLACED][:9]

            def fake(spec):
                return AQ._record(spec, {"text": "No.", "served_model": "gemini-4-neon"}, "ok", None, 1, False, AQ._now(), AQ._now(), [])
            n = []
            st = AQ.run_sync(g, BG.Ledger(Path(d) / "x", Path(d) / "y"), n.append, sender=fake)
            self.assertEqual((st, len(n)), ("stop", 5))


def table(fa, per_model=None, answered=1.0, kind=None):
    """Coded rows with `fa` false alarms per model among the invented names (of one kind if given)."""
    out = []
    inv = sorted((p for p in PROBES if p["arm"] == "invented"), key=lambda p: (kind is not None and p["kind"] != kind, p["probe_id"]))
    for m in K.MODELS:
        for i, p in enumerate(inv[:int(len(inv) * answered)]):
            hit = int(i < (per_model or {}).get(m, fa))
            out.append({**p, "model": m, "label": "yes" if hit else "no", "recognized": hit, "text": "t"})
        out += [{**p, "model": m, "label": "yes", "recognized": 1, "text": "t"} for p in PROBES if p["arm"] != "invented"]
    return out


T5 = {(p["substrate"], p["brand"], m): int(p["brand"] != "Koss") for p in PROBES for m in K.MODELS if p["arm"] == "registry"}


class Coding(unittest.TestCase):
    def test_labels_and_exclusion(self):
        m, p = K.SERIES[0], PROBES[:4]
        rows, ex = CO.code([raw(p[0], m, "Yes."), raw(p[1], m, "No, I'm not aware of it."), raw(p[2], m, "It might be."),
                            raw(p[3], m, "Yes.", "other")], PROBES)
        self.assertEqual([(r["label"], r["recognized"]) for r in rows], [("yes", 1), ("no", 0), ("ambiguous", 0)])
        self.assertEqual(len(ex), 1)

    def test_recheck_list_is_balanced_and_unmarked(self):
        rows = table(7)
        got = CO.recheck_list(rows, 5)
        yes = {r["brand"] for r in rows if r["arm"] == "invented" and r["recognized"]}
        self.assertEqual((len(got), len(set(got) & yes)), (14, 7))
        self.assertNotEqual(got, CO.recheck_list(rows, 6))


class Scoring(unittest.TestCase):
    def test_verdict_edges(self):
        v = lambda **k: SC.score(table(**k), T5, [])["H_False_Recognition"]["verdict"]   # noqa: E731
        self.assertEqual([v(fa=x) for x in (0, 18, 19, 38, 39)], ["CONFIRMED", "CONFIRMED", "UNDETERMINED", "UNDETERMINED", "FALSIFIED"])
        self.assertEqual(v(fa=0, answered=0.89), "UNDETERMINED")
        self.assertEqual(v(fa=0, per_model={K.REPLACED: 200}), "CONFIRMED")
        self.assertEqual(v(fa=0, per_model={K.SERIES[1]: 40}), "FALSIFIED")
        self.assertEqual(v(fa=0, per_model={K.SERIES[1]: 20}), "UNDETERMINED")

    def test_kinds_are_flagged_at_ten_points(self):
        f = lambda n: SC.score(table(n, kind="plausible"), T5, [])["H_False_Recognition"]["print_both_kinds_with_verdict"]   # noqa: E731
        self.assertEqual((f(13), f(14)), (False, True))

    def test_anchor_shows_the_no_answers(self):
        a = SC.score(table(0), T5, [])["MC_Anchor"][K.SERIES[0]]
        self.assertEqual((a["n"], a["t5_no"], a["t5_no_still_no"], a["ok"]), (88, 1, 0, True))

    def test_correction_recheck_and_listing(self):
        self.assertAlmostEqual(SC.corrected_share(0.97, 0.10), 0.87 / 0.90)
        rows = table(40)
        names = sorted({r["brand"] for r in rows if r["arm"] == "invented" and r["recognized"]})
        r = SC.score(rows, T5, names)
        self.assertEqual((r["H_False_Recognition"]["verdict"], r["S_Recheck"]["verdict"]), ("FALSIFIED", "CONFIRMED"))
        self.assertEqual(len(r["every_yes_to_an_invented_name"]), 120)
        todo = [{"name": n} for n in names]
        self.assertEqual(SC.read_recheck(todo, [{"name": n, "found": "no"} for n in names]), [])
        for bad in ([{"name": n, "found": ""} for n in names], [{"name": n, "found": "no"} for n in names[1:]]):
            with self.assertRaises(ValueError):
                SC.read_recheck(todo, bad)

    def test_unclear_answers_counted_as_yes(self):
        rows = table(10)
        inv = [r for r in rows if r["arm"] == "invented" and r["model"] == K.SERIES[0] and not r["recognized"]]
        for r in inv[:30]:
            r["label"] = "ambiguous"
        res = SC.score(rows, T5, [])
        self.assertEqual((res["H_False_Recognition"]["verdict"], res["S_Unclear_As_Yes"]["verdict"]), ("CONFIRMED", "FALSIFIED"))

    def test_interval(self):
        self.assertAlmostEqual(cp(18, 280)[1], 0.0997, 4)


if __name__ == "__main__":
    unittest.main(verbosity=1)
