#!/usr/bin/env python3
"""Synthetic tests of the instrument-accuracy scripts. Every socket is blocked; no key is read; no archived answer is
sampled (the Part B sampler is tested on invented rows only). Run: python3 osf/instrument_accuracy/scripts/tests/test_ia.py"""
import json
import socket
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path
from types import SimpleNamespace as NS

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import code_ia as CO             # noqa: E402  (first: it may re-execute this file once with the HOME shim)


def _blocked(*a, **k):
    raise AssertionError("network blocked in tests")


socket.socket.connect = _blocked
socket.create_connection = _blocked

import _fork_ia as FK            # noqa: E402
import acquire_ia as AQ          # noqa: E402
import budget_ia as BG           # noqa: E402
import build_probes_ia as BP     # noqa: E402
import config_ia as K            # noqa: E402
import make_names_ia as MN       # noqa: E402
import model_coder_ia as MC      # noqa: E402
import sample_ia as SA           # noqa: E402
import score_ia as SC            # noqa: E402
import sheet_ia as SH            # noqa: E402
from stats_ia import cp, ratio_with_design   # noqa: E402

PROBES = [json.loads(x) for x in BP.DRAFT.read_text(encoding="utf-8").splitlines()]


def raw(p, model, text, served=None):
    return {"call_id": f"{p['substrate']}|{p['phase']}|{p['probe_id']}|{model}|S0|1", "substrate": p["substrate"], "phase": p["phase"],
            "probe_id": p["probe_id"], "brand_id": p["brand_id"], "frame_id": None, "model_requested": model,
            "served_model": served or model, "condition": "S0", "run": 1, "text": text, "status": "ok", "error": None}


class FakeJudge:
    """Labels R0 any answer that says the brand is unknown, else R3."""
    def __init__(self):
        self.messages = self

    def create(self, **kw):
        body = kw["messages"][0]["content"]
        return NS(content=[NS(type="text", text="R0" if "not aware" in body else "R3")], usage=NS(input_tokens=1, output_tokens=1))


class Names(unittest.TestCase):
    def test_candidates_reproduce_and_respect_the_rules(self):
        c = MN.candidates()
        self.assertEqual([r["name"] for r in c], [r["name"] for r in MN.read_csv(K.PREREG / "name_candidates_ia.csv")])
        terms = MN.registry_terms()
        self.assertTrue(all(MN.edit_distance(r["core"], t) >= 3 for r in c for t in terms))
        self.assertEqual(len({r["core"] for r in c}), len(c))
        for s in K.SUBS:
            self.assertEqual(Counter(r["form"] for r in c if r["substrate"] == s), {"bare": K.N_INVENTED[s], "cue": K.N_INVENTED[s]})

    def test_finalize_takes_first_passing_and_refuses_gaps(self):
        c = MN.candidates()
        first = [r for r in c if r["substrate"] == "v19" and r["form"] == "bare"][0]["name"]
        scr = [{"name": r["name"], "result": "reject" if r["name"] == first else "pass"} for r in c]
        out = MN.finalize(c, scr)
        self.assertNotIn(first, [r["name"] for r in out])
        self.assertEqual(Counter(r["substrate"] for r in out), K.N_INVENTED)
        with self.assertRaises(ValueError):
            MN.finalize(c, scr[1:])
        with self.assertRaises(ValueError):
            MN.finalize(c, [{**s, "result": "reject"} for s in scr])


class Probes(unittest.TestCase):
    def test_wording_is_the_waves(self):
        wave = {p["prompt"] for p in BP.wave_probes() if p["phase"] == "A"}
        self.assertEqual({p["prompt"] for p in PROBES if p["arm"] == "registry"}, wave)
        self.assertEqual(len(wave), 112)
        self.assertTrue(all("{" not in p["prompt"] and p["brand"] in p["prompt"] for p in PROBES))

    def test_counts_and_order(self):
        self.assertEqual(Counter((p["phase"], p["arm"]) for p in PROBES), {("AY", "invented"): 120, ("AO", "invented"): 72,
                         ("AY", "obscure"): 48, ("AO", "obscure"): 12, ("AY", "registry"): 88, ("AO", "registry"): 24})
        ph = [p["phase"] for p in PROBES]
        self.assertEqual(ph, sorted(ph, reverse=True))
        self.assertGreater(len({p["arm"] for p in PROBES[:20]}), 1)          # arms are interleaved

    def test_obscure_order_ignores_the_source_order(self):
        rows = [{"substrate": s, "name": f"n{i}"} for s in K.SUBS for i in range(40)]
        a, b = MN.obscure_order(rows), MN.obscure_order(rows[::-1])
        self.assertEqual(a, b)
        self.assertNotEqual([r["name"] for r in a[:40]], sorted(r["name"] for r in a[:40]))

    def test_obscure_list_is_checked(self):
        rows = [{**r, "source_url": "u", "source_date": "d", "declared_group": "no"} for r in BP.obscure_placeholders()]
        self.assertEqual(len(BP.check_obscure(rows)), 60)
        for bad in ({"source_url": ""}, {"declared_group": "yes"}, {"name": "Sennheiser"}):
            with self.assertRaises(SystemExit):
                BP.check_obscure([{**rows[0], **bad}] + rows[1:])


class Acquisition(unittest.TestCase):
    def test_fork_regenerates_and_calls_are_the_waves(self):
        self.assertEqual(FK.generate(), (HERE.parent / "acquire_ia.py").read_text(encoding="utf-8"))
        src = subprocess.run(["git", "show", FK.SRC], cwd=K.ROOT, capture_output=True, text=True, check=True).stdout
        mine = (HERE.parent / "acquire_ia.py").read_text(encoding="utf-8")

        def fn(t, name):
            i = t.index(f"\ndef {name}(")
            j = t.find("\n\n\n", i)
            return t[i:j]
        for name in ("call_anthropic_current", "call_openai_current", "call_google_current", "_call_with_retry", "_record", "send_call",
                     "anthropic_params", "parse_anthropic_blocks", "_batch_message_out", "_finish_batch", "prereg_guard"):
            self.assertEqual(fn(src, name), fn(mine, name), name)

    def test_refuses_to_collect(self):
        with self.assertRaises(SystemExit) as e:
            AQ.collect()
        self.assertIn("probes_ia.jsonl missing", str(e.exception))
        with self.assertRaises(SystemExit):
            AQ.window_open_guard()

    def test_specs_and_served_rule(self):
        self.assertEqual(len(AQ.build_specs(PROBES)), 1092)
        ok = lambda m, s: AQ.served_ok({"model_requested": m, "served_model": s})   # noqa: E731
        self.assertTrue(ok("gpt-6-astra", "gpt-6-astra") and ok("gpt-6-astra", "gpt-6-astra-2026-09-01"))
        self.assertFalse(ok("gemini-4-argon", "gemini-4-carbon") or ok("gpt-6-astra", "gpt-6-astra-mini") or ok("gpt-6-astra", None))

    def test_offline_run_end_to_end(self):
        """All 1,092 calls through the real runner with fake senders; then a wrong served ID stops its model."""
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "raw.jsonl"

            def fake(spec, served=None):
                out = {"text": "No.", "served_model": served or spec["model"]["model_id"], "tokens_in": 30, "tokens_out": 5}
                return AQ._record(spec, out, "ok", None, 1, False, AQ._now(), AQ._now(),
                                  [{"mode": spec["model"]["mode"], "input_tokens": 30, "output_tokens": 5}])

            def sync(specs, ledger, write):
                return AQ.run_sync(specs, ledger, write, sender=fake)
            specs, led = AQ.build_specs(PROBES), BG.Ledger(path, Path(d) / "s.json")
            st = AQ.run_collection(specs, led, path, {"batch": sync, "standard": sync}, log=lambda *_: None)
            self.assertEqual((st, len(AQ.done_ids(path))), ("done", 1092))
            self.assertLess(led.spent(), BG.PAUSE_AT_USD)
            g = [s for s in specs if s["model"]["model_id"] == K.REPLACED][:9]
            n = []
            st = AQ.run_sync(g, BG.Ledger(Path(d) / "x", Path(d) / "y"), n.append, sender=lambda s: fake(s, "gemini-4-neon"))
            self.assertEqual((st, len(n)), ("stop", 5))


class Coding(unittest.TestCase):
    def test_labels_and_exclusion(self):
        yn = [p for p in PROBES if p["phase"] == "AY"][:4]
        op = [p for p in PROBES if p["phase"] == "AO"][:2]
        m = K.SERIES[0]
        rows, ex = CO.code([raw(yn[0], m, "Yes."), raw(yn[1], m, "No, I'm not aware of it."), raw(yn[2], m, "It might be."),
                            raw(yn[3], m, "Yes.", "other-model"), raw(op[0], m, "I'm not aware of it."), raw(op[1], m, "Founded in 1890.")],
                           PROBES, FakeJudge())
        got = {r["probe_id"]: (r["label"], r["recognized"]) for r in rows}
        self.assertEqual(got[yn[0]["probe_id"]], ("yes", 1))
        self.assertEqual(got[yn[1]["probe_id"]], ("no", 0))
        self.assertEqual(got[yn[2]["probe_id"]], ("ambiguous", 0))
        self.assertEqual(len(ex), 1)
        self.assertEqual((got[op[0]["probe_id"]], got[op[1]["probe_id"]]), (("R0", 0), ("R3", 1)))


def coded(fa, model_fa=None, answered=1.0):
    """Synthetic coded table: `fa` false alarms among the invented names of each block, registry all recognized."""
    out = []
    for m in K.MODELS:
        for ph in ("AY", "AO"):
            inv = [p for p in PROBES if p["phase"] == ph and p["arm"] == "invented"]
            for i, p in enumerate(inv[:int(len(inv) * answered)]):
                hit = int(i < (model_fa or {}).get(m, fa))
                out.append({**{k: p[k] for k in ("probe_id", "substrate", "phase", "arm", "form", "brand")}, "model": m,
                            "label": "yes" if hit else "no", "recognized": hit})
            out += [{**{k: p[k] for k in ("probe_id", "substrate", "phase", "arm", "form", "brand")}, "model": m, "label": "yes",
                     "recognized": 1} for p in PROBES if p["phase"] == ph and p["arm"] != "invented"]
    return out


T5 = {(p["substrate"], p["brand"], m): 1 for p in PROBES for m in K.MODELS if p["arm"] == "registry" and p["phase"] == "AY"}


class ScorePartA(unittest.TestCase):
    def test_verdict_edges(self):
        v = lambda **k: SC.score_a(coded(**k), T5)["H_FA_Closed"]["verdict"]   # noqa: E731
        self.assertEqual([v(fa=x) for x in (0, 5, 6, 19, 20)], ["CONFIRMED", "CONFIRMED", "UNDETERMINED", "UNDETERMINED", "FALSIFIED"])
        self.assertEqual(SC.score_a(coded(2), T5)["H_FA_Open"]["verdict"], "CONFIRMED")
        self.assertEqual(SC.score_a(coded(3), T5)["H_FA_Open"]["verdict"], "UNDETERMINED")

    def test_only_series_models_decide_and_thin_data_do_not(self):
        r = SC.score_a(coded(0, {K.REPLACED: 60}), T5)["H_FA_Closed"]
        self.assertEqual((r["verdict"], r["per_model"][K.REPLACED]["label"]), ("CONFIRMED", "FALSIFIED"))
        self.assertEqual(SC.score_a(coded(0, {K.SERIES[1]: 60}), T5)["H_FA_Closed"]["verdict"], "FALSIFIED")
        self.assertEqual(SC.score_a(coded(0, answered=0.8), T5)["H_FA_Closed"]["verdict"], "UNDETERMINED")

    def test_anchor_correction_and_recheck(self):
        r = SC.score_a(coded(12), T5)
        self.assertTrue(all(a["ok"] and a["n"] == 88 for a in r["MC_Anchor"].values()))
        self.assertAlmostEqual(SC.corrected_share(0.97, 0.10), 0.87 / 0.90)
        self.assertEqual(r["descriptives"][K.SERIES[0]]["corrected_share_closed"]["rate"], 1.0)
        inv = [p["brand"] for p in PROBES if p["phase"] == "AY" and p["arm"] == "invented"][:12]
        s = SC.score_a(coded(12), T5, [(b, "AY") for b in inv])["S_Recheck"]["H_FA_Closed"]
        self.assertEqual((s["verdict"], s["per_model"][K.SERIES[0]]["x"]), ("CONFIRMED", 0))


MODELS_T = K.SERIES + ["gemini-4-argon"]


def frame():
    return [{"wave": w, "call_id": f"{w}-{s}-{m}-{c}-{i}", "substrate": s, "model": m, "condition": c, "text": f"answer {w} {s} {i} </script>"}
            for w in K.WAVES for s in K.SUBS for m in MODELS_T for c in ("S0", "S1") for i in range(18)]


def fake_key(sample):
    codes = {}
    for r in sample:
        for j, (mk, _) in enumerate(SA.brand_lists()[r["substrate"]]):
            codes[(r["wave"], r["call_id"], mk)] = int(j < 6)
    return SA.key_rows(sample, {"corrected": codes, "original": codes})


def human(key, flip=()):
    return [{"sample_id": k["sample_id"], "brand": k["brand"],
             "form": ("0" if k["machine"] else "S") if (k["sample_id"], k["brand"]) in flip else ("F" if k["machine"] else "0")} for k in key]


class PartB(unittest.TestCase):
    def setUp(self):
        self.sample, self.second = SA.draw(frame(), "a" * 40)
        self.key = fake_key(self.sample)

    def test_draw(self):
        self.assertEqual(len(self.sample), 120)
        self.assertEqual(set(Counter(SA.stratum(r) for r in self.sample).values()), {2})
        self.assertEqual(len({r["call_id"] for r in self.sample}), 120)
        cells = [(r["substrate"], r["model"], r["condition"]) for r in self.sample if r["sample_id"] in self.second]
        self.assertEqual((len(cells), len(set(cells))), (30, 30))
        ids = [r["call_id"] for r in self.sample]
        self.assertEqual(ids, [r["call_id"] for r in SA.draw(frame(), "a" * 40)[0]])
        self.assertNotEqual(ids, [r["call_id"] for r in SA.draw(frame(), "b" * 40)[0]])

    def test_nothing_is_drawn_before_the_lock(self):
        real = SA.subprocess.run
        SA.subprocess.run = lambda *a, **k: NS(returncode=0, stdout="")
        try:
            with self.assertRaises(SystemExit) as e:
                SA.lock_commit()
            self.assertIn("nothing is drawn", str(e.exception))
        finally:
            SA.subprocess.run = real

    def test_sheet_is_blind(self):
        items = [{"id": r["sample_id"], "category": "x", "text": r["text"], "brands": ["A"]} for r in self.sample[:2]]
        h = SH.render("names", "coder1", items)
        self.assertEqual(h.count("</script>"), 1)
        for w in ("claude", "gpt-6", "gemini", "machine", "http"):
            self.assertNotIn(w, h.lower())
        with self.assertRaises(ValueError):
            SH.render("names", "coder1", [{**items[0], "model": "m"}])

    def test_sheet_hides_the_vendor_tag_and_keeps_the_text(self):
        t = "A ([x.com](https://x.com/a?utm_source=openai)) and B (https://y.com/?p=1&utm_source=openai) end"
        h = SH.render("names", "c", [{"id": "N1", "category": "x", "text": t, "brands": ["A"]}])
        self.assertNotIn("openai", h)
        self.assertIn("A ([x.com](https://x.com/a)) and B (https://y.com/?p=1) end", h)

    def test_perfect_agreement(self):
        c1 = human(self.key)
        r = SC.score_b(self.key, c1, [x for x in c1 if x["sample_id"] in self.second], [])
        for h in ("H_Match_Precision", "H_Match_Recall"):
            self.assertEqual((r[h]["verdict"], r[h]["ratio"], r[h]["x"]), ("CONFIRMED", 1.0, 720))
            self.assertLess(r[h]["lo"], 1.0)
        self.assertEqual(r["checks"]["coder_kappa"], 1.0)

    def test_misses_hit_recall_only_and_adjudication_counts(self):
        miss = {(k["sample_id"], k["brand"]) for k in self.key if not k["machine"]}
        miss = set(sorted(miss)[::19][:90])                                  # 90 names in forms the machine does not catch
        c1 = human(self.key, miss)
        items, nd, nc = SA.adjudication_items(self.key, c1, "a" * 40)
        self.assertEqual((nd, nc, len(items)), (90, 90, 180))
        adj = [{"sample_id": k["sample_id"], "brand": k["brand"],
                "form": next(x["form"] for x in c1 if (x["sample_id"], x["brand"]) == (k["sample_id"], k["brand"]))} for k in items]
        r = SC.score_b(self.key, c1, [], adj)
        self.assertEqual((r["H_Match_Recall"]["verdict"], r["H_Match_Precision"]["verdict"]), ("FALSIFIED", "CONFIRMED"))
        self.assertAlmostEqual(r["H_Match_Recall"]["ratio"], 720 / 810)
        self.assertEqual(r["alongside"]["recall_registry_form_only"]["ratio"], 1.0)
        for_machine = [{**a, "form": "0"} if (a["sample_id"], a["brand"]) in miss else a for a in adj]
        r2 = SC.score_b(self.key, c1, [], for_machine)
        self.assertEqual((r2["H_Match_Recall"]["ratio"], r2["checks"]["differences_decided_for_machine"]), (1.0, 90))
        self.assertAlmostEqual(r2["alongside"]["coder1_unadjudicated"]["recall"]["ratio"], 720 / 810)

    def test_incomplete_files_are_refused(self):
        c1 = human(self.key)
        with self.assertRaises(ValueError):
            SC.score_b(self.key, c1[:-1], [], [])
        with self.assertRaises(ValueError):
            SC.score_b(self.key, human(self.key, {(self.key[0]["sample_id"], self.key[0]["brand"])}), [], [])

    def test_judge_check(self):
        rows = [{**c, "label": "R3" if c["recognized"] else "R0"} for c in coded(0)]
        s = SA.draw_recognition(rows, "a" * 40)
        self.assertEqual(Counter((r["model"], r["arm"]) for r in s)[(K.MODELS[0], "invented")], 15)
        self.assertEqual(len(s), 90)
        h = [{"sample_id": r["sample_id"], "form": "Y" if r["recognized"] else "0"} for r in s]
        key, c1 = self.key, human(self.key)
        self.assertEqual(SC.score_b(key, c1, [], [], s, h)["H_Judge_Accuracy"]["verdict"], "CONFIRMED")
        bad = [{**x, "form": "Y"} for x in h]
        r = SC.score_b(key, c1, [], [], s, bad)["H_Judge_Accuracy"]
        self.assertEqual((r["verdict"], r["judge_no_human_yes"]), ("FALSIFIED", 45))

    def test_intervals(self):
        self.assertAlmostEqual(cp(0, 120)[1], 0.0303, 4)
        self.assertEqual(ratio_with_design({"a": [(5, 5), (5, 5)]}, 1.5)["deff"], 1.5)
        self.assertGreater(ratio_with_design({i: [(0, 6), (6, 6)] for i in range(9)}, 1.5)["deff"], 3)

    def test_model_coder(self):
        class C:
            def __init__(self, t):
                self.messages, self.t = self, t

            def create(self, **k):
                return NS(content=[NS(type="text", text=self.t)])
        it = [{"id": "N001", "category": "c", "brands": ["A", "B"], "text": "t"}]
        self.assertEqual(len(MC.run(it, C('{"A":"F","B":0}'))[0]), 2)
        for t in ("no json", '{"A":"F"}', '{"A":"F","B":"maybe"}', "{broken}"):
            self.assertEqual(MC.run(it, C(t)), ([], ["N001"]))


if __name__ == "__main__":
    unittest.main(verbosity=1)
