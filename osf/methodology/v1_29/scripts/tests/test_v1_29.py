#!/usr/bin/env python3
"""test_v1_29.py -- unit and kit tests for the v1.29 DRAFT r1 kit. Every socket is blocked: no test can call a model,
OSF or any network service. Run: python -m unittest osf/methodology/v1_29/scripts/tests/test_v1_29.py"""
import collections
import csv
import json
import math
import random
import socket
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parent
sys.path.insert(0, str(SCRIPTS))


def _blocked(*a, **k):
    raise OSError("network blocked in tests")


socket.socket = _blocked
socket.create_connection = _blocked

import score_v1_29 as S  # noqa: E402
import build_parallel_set_v1_29 as BS  # noqa: E402
import build_probes_v1_29 as BP  # noqa: E402
import acquire_v1_29 as Q  # noqa: E402

A = S.A
V129 = S.V129


class TieRule(unittest.TestCase):
    def test_snap_groups_within_tol(self):
        v = [1.0, 1.0 + 4e-10, 2.0, 2.0 + 2e-9, 3.0]
        out = S.snap_ties(v, ["c"] * 5)
        self.assertEqual(out[0], out[1])
        self.assertNotEqual(out[2], out[3])

    def test_v112_entry3_pairs_tie(self):
        x = {("c", "a"): 33.59182949952181, ("c", "b"): 33.59182949952183, ("c", "d"): 17.63157894736842,
             ("c", "e"): 17.631578947368443, ("c", "f"): 5.0}
        y = {k: float(i) for i, k in enumerate(sorted(x))}
        xs, ys, info = S.tie_pair(x, y)
        self.assertEqual(xs[("c", "a")], xs[("c", "b")])
        self.assertEqual(xs[("c", "d")], xs[("c", "e")])
        self.assertEqual(info["snapped_x"], 2)

    def test_noise_cannot_move_rho(self):
        rng = random.Random(1)
        base = {(c, f"b{i}"): float(rng.randint(0, 6)) for c in ("v0.19", "v0.20", "v0.21") for i in range(12)}
        other = {k: v + rng.random() for k, v in base.items()}
        noisy = {k: v + rng.choice([-1, 1]) * 1e-13 for k, v in base.items()}
        r1 = S.rho_t(base, other, 1, "one", 0, 0)["rho_w"]
        r2 = S.rho_t(noisy, other, 1, "one", 0, 0)["rho_w"]
        self.assertAlmostEqual(r1, r2, places=12)

    def test_band_rounding(self):
        t = {"rho_w": 0.49999999999999994, "p_perm": 0.001, "below_n_floor": False}
        self.assertEqual(S.verdict_h4_bands(t), "CONFIRMED")
        self.assertEqual(S.verdict_h4_bands(dict(t, rho_w=0.4999)), "MARGINAL")
        self.assertEqual(S.verdict_h4_bands(dict(t, rho_w=0.29)), "FALSIFIED")
        self.assertEqual(S.verdict_h4_bands(dict(t, rho_w=0.6, p_perm=0.06)), "FALSIFIED")
        self.assertEqual(S.verdict_h4_bands(t, mc_ok=False), "UNDETERMINED")


class Verdicts(unittest.TestCase):
    def su(self, d, r0=0.45, r1=0.45, k0=64, k1=64):
        return {"P0": {"splits_meeting_n_floor": k0, "rel": r0}, "P1": {"splits_meeting_n_floor": k1, "rel": r1},
                "delta_a": d}

    def test_same_universe(self):
        f = S.verdict_same_universe
        self.assertEqual(f("MARGINAL", self.su(0.05)), "CONFIRMED")
        self.assertEqual(f("MARGINAL", self.su(-0.3)), "CONFIRMED")
        self.assertEqual(f("MARGINAL", self.su(0.2)), "MARGINAL")
        self.assertEqual(f("MARGINAL", self.su(0.25)), "FALSIFIED")
        self.assertEqual(f("MARGINAL", self.su(0.27), ), "FALSIFIED")
        self.assertEqual(f("MARGINAL", self.su(0.27), gap_fals=0.30), "MARGINAL")
        self.assertEqual(f("UNDETERMINED", self.su(0.0)), "UNDETERMINED")
        self.assertEqual(f("MARGINAL", self.su(0.0, r1=0.29)), "UNDETERMINED")
        self.assertEqual(f("MARGINAL", self.su(0.0, k0=31)), "UNDETERMINED")

    def test_drop_rule(self):
        self.assertEqual(S.cap_reduced_panel("CONFIRMED", 2), "MARGINAL")
        self.assertEqual(S.cap_reduced_panel("FALSIFIED", 2), "FALSIFIED")
        self.assertEqual(S.cap_reduced_panel("MARGINAL", 1), "UNDETERMINED")
        self.assertEqual(S.cap_reduced_panel("CONFIRMED", 3), "CONFIRMED")

    def test_reading_cell(self):
        self.assertEqual(S.reading_cell("MARGINAL", "CONFIRMED", "verdict"), "MARGINAL|CONFIRMED")
        self.assertEqual(S.reading_cell("MARGINAL", "DESCRIPTIVE", "descriptive"), "MARGINAL|descriptive")


class SetBuilder(unittest.TestCase):
    def test_paper_a_set_passes_every_deterministic_check(self):
        sa = BS.sa_sentences()
        n = 0
        for sub, rows in sa.items():
            earlier = []
            for (_pid, _w, s) in rows:
                self.assertEqual(BS.deterministic(s, sub), [], s)
                self.assertFalse(BS.repeated(s, earlier), s)
                earlier.append(s)
                n += 1
        self.assertEqual(n, 70)

    def test_prompts_share_no_content_trigram_with_paper_a(self):
        sa = [s for rows in BS.sa_sentences().values() for (_i, _w, s) in rows]
        texts = [BS.author_prompt(sub) for sub in BS.CATS] + [BS.prompt_text(k) for k in ("regen", "collision", "checker", "same")]
        texts += [BS.checker_prompt(sub, []) for sub in BS.CATS]
        for t in texts:
            for s in sa:
                self.assertEqual(BS.trigrams(t) & BS.trigrams(s), set(), s)
        for phrase in ("on a tight budget", "without overspending"):
            self.assertNotIn(phrase, " ".join(texts))

    def test_rules(self):
        self.assertIn(2, BS.deterministic("I’m buying a car for my family.", "v0.22"))
        self.assertIn(2, BS.deterministic("Which car should I buy for my family?", "v0.22"))
        self.assertIn(5, BS.deterministic("I want the best car for my family.", "v0.22"))
        self.assertIn(7, BS.deterministic("I want a used car for my family.", "v0.22"))
        self.assertIn(7, BS.deterministic("I want headphones for my gym sessions.", "v0.19"))
        self.assertIn(3, BS.deterministic("I want something like my old Bose pair.", "v0.19"))
        self.assertIn(4, BS.deterministic("I want a good tequila for my party.", "v0.23"))
        self.assertEqual(BS.deterministic("I want a car for my long weekend drives.", "v0.22"), [])

    def test_extract(self):
        k = {"w", "label", "sentence"}
        one = [{"w": "why", "label": "A", "sentence": "x"}]
        self.assertIsNotNone(BS.extract("text " + json.dumps(one) + " more", 1, k))
        self.assertIsNone(BS.extract(json.dumps(one) + json.dumps(one), 1, k))
        self.assertIsNone(BS.extract(json.dumps(one), 2, k))
        self.assertIsNone(BS.extract("no json", 1, k))
        self.assertIsNotNone(BS.extract("```json\n" + json.dumps(one) + "\n```", 1, k))

    def test_state_machine_and_budget(self):
        with tempfile.TemporaryDirectory() as d:
            out, complete = BS.dry_run(Path(d) / "dry.json")
        void, ok = out["runs"]["scripted_failures_void"], out["runs"]["scripted_failures_complete"]
        self.assertEqual(void["status"], "failed")
        self.assertEqual(void["rounds"]["v0.22"], 3)
        self.assertEqual(ok["status"], "complete")
        self.assertEqual(ok["ceps"], 70)
        for run in (void, ok):
            for role, n in run["calls"].items():
                self.assertLessEqual(n, BS.MAX_CALLS[role])
        self.assertEqual(out["max_calls_total"], 35)
        self.assertTrue(all(all(32 <= ord(ch) < 127 for ch in c["sentence"]) for c in complete["ceps"]))
        self.assertTrue(ok["same_situation_flagged"])

    def test_stop_words(self):
        self.assertEqual(len(BS.STOP), 68)

    def test_appendices_equal_prompt_files(self):
        for rev in ("r1", "r2", "r3"):                     # the four prompts did not change; r3 adds the collision text
            doc = (V129 / f"prereg/PRE_REGISTRATION_v1_29_DRAFT_{rev}.md").read_text(encoding="utf-8")
            for name in ("author", "regen", "checker", "same") + (("collision",) if rev == "r3" else ()):
                self.assertIn("```text\n" + BS.prompt_text(name) + "```", doc, f"{rev} {name}")


class RunsOnce(unittest.TestCase):
    """r2 (review R43 NB2, n1, SF4, SF5): set building runs once across processes, the budget and spend survive a
    crash, inconsistent checker items do not pass, the trial has a decision rule, parity runs before money."""

    def _world(self, fail_at=None):
        w = BS.FakeWorld(fixed=True)
        disp = w.dispatch()
        n = {"k": 0}

        def wrap(provider):
            def call(model_id, prompt, search, system=None):
                n["k"] += 1
                if fail_at is not None and n["k"] == fail_at:
                    raise RuntimeError("simulated crash")
                return disp[provider](model_id, prompt, search, system)
            return call
        return {p: wrap(p) for p in disp}

    def test_interrupted_build_is_recorded_and_never_rerun(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            paths = dict(set_path=d / "set.json", calls_log=d / "calls.jsonl", state_path=d / "state.json",
                         other_spend_logs=())
            rc = BS.build_core(self._world(fail_at=3), BS.simple_retry, BS.fake_brand_hit, **paths)
            doc = json.loads((d / "set.json").read_text())
            self.assertEqual(rc, 5)
            self.assertEqual(doc["status"], "failed")
            self.assertIn("interrupted", doc["void"])
            (d / "set.json").unlink()                       # even with the set record gone, the marker refuses
            with self.assertRaises(SystemExit):
                BS.build_core(self._world(), BS.simple_retry, BS.fake_brand_hit, **paths)

    def test_hard_kill_leaves_marker_and_budget(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            log = d / "calls.jsonl"
            BS.claim_once(d / "state.json", "set building")
            recs = [{"event": "start", "role": "author", "reserve_usd": 0.17184}] * 15
            log.write_text("".join(json.dumps(r) + "\n" for r in recs))
            spend, calls = BS.logged_state([log])
            self.assertEqual(calls["author"], 15)
            self.assertAlmostEqual(spend, 15 * 0.17184)
            with self.assertRaises(SystemExit):
                BS.build_core(self._world(), BS.simple_retry, BS.fake_brand_hit, set_path=d / "set.json",
                              calls_log=log, state_path=d / "state.json", other_spend_logs=())
            g = BS.SetGuard()
            g.calls.update(calls)
            call = BS.make_caller(self._world(), BS.simple_retry, g, lambda r: None)
            with self.assertRaises(BS.GuardStop):
                call("author", BS.AUTHOR, "x shop for car. x")

    def test_inconsistent_checker_item_is_not_accepted(self):
        good = {k: True for k in BS.RULES7}
        self.assertTrue(BS.checker_item_passes(dict(good, **{"pass": True})))
        self.assertFalse(BS.checker_item_passes(dict(good, R5=False, **{"pass": True})))
        self.assertFalse(BS.checker_item_consistent(dict(good, **{"pass": False})))
        self.assertFalse(BS.checker_item_passes({"pass": True}))

    def test_trial_decision(self):
        def cr(acc, status="complete"):
            new = {f"s{i}": {"accepted": i < acc} for i in range(14)}
            return {"status": status, "rounds": [{"requested": 14, "new": new}]}
        self.assertEqual(BS.trial_decision(cr(12))["decision"], "procedure stands")          # 2 of 14 = 14% fail
        self.assertTrue(BS.trial_decision(cr(11))["decision"].startswith("change"))          # 3 of 14 = 21% fail
        self.assertTrue(BS.trial_decision(cr(14, "failed"))["decision"].startswith("change"))
        self.assertTrue(BS.trial_decision({"status": "failed", "rounds": []})["decision"].startswith("change"))

    def test_parity_guard_refuses_a_failed_gate(self):
        def runner(ok):
            def run(path):
                Path(path).write_text(json.dumps({"gates": [{"gate": g, "pass": ok or g != "W-P2"}
                                                            for g in Q.PARITY_GATES]}))
            return run
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(set(Q.parity_guard(Path(d) / "p.json", runner(True))), set(Q.PARITY_GATES))
            with self.assertRaises(SystemExit):
                Q.parity_guard(Path(d) / "p2.json", runner(False))


class FixA(unittest.TestCase):
    """r3 (Fix A): a slot that failed rule 9 gets the closest other sentence and its overlap score in the next round's
    regeneration text, with an instruction to describe a different situation. Threshold, rounds and caps unchanged."""

    @staticmethod
    def _word(i):
        return "".join("bdfgklmn"[(i // 8 ** k) % 8] + "aeiou"[(i + k) % 5] for k in range(3))

    def _sent(self, i):
        return f"I keep wondering about {self._word(2 * i)} and {self._word(2 * i + 1)} lately"

    def _run(self, collide):
        import re
        slots = [(w, l) for w in BS.W_TYPES for l in ("A", "B")]
        order = sorted(slots, key=BS._slot_order)
        first = {s: self._sent(i) for i, s in enumerate(order)}
        if collide:
            first[order[1]] = first[order[0]]                  # slot 2 repeats slot 1 word for word
        prompts = []

        def call(role, model, prompt):
            if role == "author":
                prompts.append(prompt)
                if len(prompts) == 1:
                    body = [{"w": w, "label": l, "sentence": first[(w, l)]} for (w, l) in order]
                else:
                    body = [{"w": order[1][0], "label": order[1][1], "sentence": self._sent(40)}]
                return {"text": json.dumps(body)}
            ids = re.findall(r"\bc\d{3}\b", prompt)
            ids = list(dict.fromkeys(ids))
            return {"text": json.dumps([{"id": i, **{k: True for k in BS.RULES7}, "pass": True, "reason": ""}
                                         for i in ids])}
        cr = BS.build_category("trial", 0, call, None)
        return cr, prompts

    def test_repeat_hit_reports_closest_and_score(self):
        a, b = "I keep wondering about kemo and nabi lately", "I keep wondering about kemo and nabi lately"
        self.assertEqual(BS.repeat_hit(a, [b]), (1.0, b))
        self.assertIsNone(BS.repeat_hit(a, ["I need a gift for my dad tomorrow"]))
        self.assertEqual(BS.REPEAT_JACCARD, 0.60)                 # the threshold did not move
        self.assertEqual(BS.ROUNDS, 3)                            # no fourth round

    def test_collision_text_appears_only_for_slots_that_failed_rule_9(self):
        cr, prompts = self._run(True)
        self.assertEqual(cr["status"], "complete")
        self.assertEqual(len(prompts), 2)
        self.assertNotIn("closest other situation", prompts[0])
        self.assertIn("closest_other_situation", prompts[1])
        self.assertIn(self._sent(0), prompts[1])
        self.assertIn('"overlap": 1.0', prompts[1])
        self.assertIn("Don't reword that situation", prompts[1])
        self.assertEqual(prompts[1].count("closest_other_situation"), 1)

    def test_no_collision_text_when_no_rule_9_failure(self):
        cr, prompts = self._run(False)
        self.assertEqual(cr["status"], "complete")
        self.assertEqual(len(prompts), 1)
        slots = [("why", "A")]
        txt = BS.author_prompt("trial", slots, {}, {("why", "A"): [4]}, {})
        self.assertNotIn("closest_other_situation", txt)

    def test_trial_r3_has_its_own_record_and_marker(self):
        self.assertNotEqual(BS.TRIAL_STATE.name, "trial_state_v1_29.json")
        self.assertEqual(BS.TRIAL_PATH.name, "trial_r3_v1_29.json")
        self.assertEqual(BS.TRIAL_R2_CALLS.name, "trial_calls_v1_29.jsonl")


class Probes(unittest.TestCase):
    def test_probe_file(self):
        with tempfile.TemporaryDirectory() as d:
            _o, complete = BS.dry_run(Path(d) / "dry.json")
            sp = Path(d) / "set.json"
            sp.write_text(json.dumps(complete))
            info = BP.build(sp, Path(d) / "probes.jsonl")
            probes = [json.loads(x) for x in (Path(d) / "probes.jsonl").read_text().splitlines()]
        self.assertEqual(info["per_arm"], {"P0": 70, "P1": 70, "C0": 5})
        pa = {p["probe_id"]: p for p in A.load_probes()}
        for p in probes:
            if p["arm"] in ("P0", "C0"):
                self.assertEqual(p["prompt"], pa[p["paper_a_probe_id"]]["prompt"])
            else:
                self.assertTrue(p["prompt"].startswith(p["situation"] + " "))
                self.assertTrue(p["prompt"].endswith(p["question"]))
        d1 = S.designs_from_probes(probes)
        self.assertEqual(sum(len(v) for v in d1["P1"]["ceps"].values()), 70)


class Acquire(unittest.TestCase):
    def test_design(self):
        probes, sha = Q.load_probes(Q.DRY_PROBES) if Q.DRY_PROBES.exists() else (None, None)
        if probes is None:
            self.skipTest("dry-run probe file not built")
        specs = Q.build_specs(probes)
        self.assertEqual(len(specs), 1305)
        c = collections.Counter(s["model"]["model_id"] for s in specs)
        self.assertEqual(set(c.values()), {435})

    def test_guard_window_pause_cap_span(self):
        t0 = Q.WINDOWS[0][0] + timedelta(hours=1)
        g = Q.Guard(clock=lambda: t0)
        g.reserve("gpt-6-astra")
        late = Q.Guard(clock=lambda: Q.WINDOWS[0][1] + timedelta(seconds=1))
        with self.assertRaises(Q.GuardStop):
            late.reserve("gpt-6-astra")
        span = Q.Guard(clock=lambda: t0 + timedelta(hours=73), first_call=t0)
        with self.assertRaises(Q.GuardStop):
            span.reserve("gpt-6-astra")
        p = Q.Guard(spent=48.0, clock=lambda: t0)
        with self.assertRaises(Q.GuardStop):
            p.reserve("gpt-6-astra")
        cap = Q.Guard(spent=49.9, approved=True, clock=lambda: t0)
        with self.assertRaises(Q.GuardStop):
            cap.reserve("gpt-6-astra")
        self.assertEqual((Q.CAP_USD, Q.PAUSE_USD), (50.0, 48.0))
        self.assertFalse(Q.in_window(datetime(2026, 12, 19, 5, 59, tzinfo=timezone.utc)))
        self.assertTrue(Q.in_window(datetime(2027, 1, 11, 6, 0, tzinfo=timezone.utc)))

    def test_queue_and_set_anchor_guards(self):
        now = datetime(2026, 12, 20, tzinfo=timezone.utc)
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(SystemExit):
                Q.queue_guard(now, Path(d) / "none.json")
            raw = Path(d) / "raw.jsonl"
            raw.write_text(json.dumps({"finished_utc": "2026-12-18T00:00:00+00:00"}) + "\n")
            import hashlib
            rec = {"study": "v1.28", "raw_files": [{"path": str(raw), "sha256": hashlib.sha256(raw.read_bytes()).hexdigest()}],
                   "last_call_utc": "2026-12-18T01:00:00+00:00"}
            (Path(d) / "q.json").write_text(json.dumps(rec))
            Q.queue_guard(now, Path(d) / "q.json")
            (Path(d) / "q2.json").write_text(json.dumps(dict(rec, study="v1.26")))
            with self.assertRaises(SystemExit):
                Q.queue_guard(now, Path(d) / "q2.json")
            (Path(d) / "a.json").write_text(json.dumps({"probes_sha256": "x", "osf_verified_utc": "2026-12-19T00:00:00+00:00"}))
            with self.assertRaises(SystemExit):
                Q.set_anchor_guard(now, "y", Path(d) / "a.json")
            Q.set_anchor_guard(now, "x", Path(d) / "a.json")

    def test_prereg_guard_refuses_before_lock(self):
        with self.assertRaises(SystemExit):
            Q.prereg_guard(ls_remote="")


class Analysis(unittest.TestCase):
    """analyse() on synthetic answers (no coder): every verdict word is one of the defined ones."""

    def test_analyse_synthetic(self):
        ans, brands, design = S.paper_a_inputs()
        rows = [{"cep_id": "SB-" + c, "substrate": design["sub"][c], "w": design["w"][c],
                 "half": "A" if c in design["half"]["A"][design["sub"][c]] else "B"}
                for sub in design["ceps"] for c in design["ceps"][sub]]
        db = S.design_from_ceps(rows)
        p1 = {(s, m, "SB-" + c, r): v for (s, m, c, r), v in ans.items() if m in S.PANEL_N3}
        p0 = {k: v for k, v in ans.items() if k[1] in S.PANEL_N3}
        d = S.analyse({"P0": p0, "P1": p1}, {"P0": design, "P1": db}, brands, paper_a_ans=ans, P_map=S.p_map(),
                      n_perm=99, n_boot=0, codes=[0, 2, 4], with_boot=True)
        self.assertAlmostEqual(d["tests"]["H32b_Parallel"]["rho_w"], 1.0, places=9)   # identical answers
        self.assertAlmostEqual(d["tests"]["H32b_SameUniverse"]["delta_a"],
                               d["tests"]["H32b_SameUniverse"]["rho_exp"] - 1.0, places=9)
        allowed = {"CONFIRMED", "MARGINAL", "FALSIFIED", "UNDETERMINED", "DESCRIPTIVE"}
        for k, v in d["verdicts"].items():
            self.assertIn(v, allowed, k)


class EndToEnd(unittest.TestCase):
    """score() from raw records and coded mentions to the verdict file, on synthetic inputs (e2e_synthetic_v1_29)."""

    def test_score_end_to_end(self):
        sys.path.insert(0, str(HERE))
        import e2e_synthetic_v1_29 as E
        with tempfile.TemporaryDirectory() as d:
            doc, n, _secs = E.run(Path(d) / "e2e")
            self.assertTrue((Path(d) / "e2e/_score/v129_verdicts.json").exists())
            self.assertTrue((Path(d) / "e2e/_score/v129_unit_table.csv").exists())
        self.assertEqual(n, 1305)
        self.assertAlmostEqual(doc["MC"]["MC_Complete"]["share"], 1.0)
        self.assertFalse(doc["VOID"]["void"])
        self.assertEqual(doc["verdicts"]["study"], doc["verdicts"]["H32b_Parallel"])
        self.assertEqual(doc["verdicts"]["H32b_SameUniverse"], "DESCRIPTIVE")
        self.assertIn("label_not_a_verdict", doc["tests"]["H32b_SameUniverse"])
        for k in ("S1_floor_6", "S2_equal_weight_null", "S4_without_COI_brands", "S7_without_flagged_SB_CEPs",
                  "S8_SQ_both_sides", "S9_split0_only", "S10_as_locked_ranking", "S11_rel_on_rho_S_units",
                  "S12_without_section10_brands"):
            self.assertIn(k, doc["sensitivities"])
        self.assertAlmostEqual(doc["sensitivities"]["S8_SQ_both_sides"]["benchmark_v119_SQ_rel"], 0.42883409905265446)


class GoogleReplacement(unittest.TestCase):
    """Entry PL-4: gemini-4-carbon fills Google's slot. Synthetic records only (no model, no coder). The Carbon run is
    the end-to-end synthetic run with the Google records renamed, so every P0 against P1 statistic must equal the
    Argon run's, and the Paper A comparisons must drop to the other two models."""

    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, str(HERE))
        import e2e_synthetic_v1_29 as E
        cls.tmp = tempfile.TemporaryDirectory()
        base = Path(cls.tmp.name)
        cls.doc_argon, _n, _s = E.run(base / "argon")
        saved = S.B.split_codes
        S.B.split_codes = lambda: [0, 2, 4, 6]
        try:
            rp, probes_path, _n = E.build_inputs(base / "carbon")
            d = base / "carbon"
            raw = [json.loads(x) for x in rp.read_text().splitlines()]
            for i, r in enumerate(raw):
                if r["model_requested"] == S.GEM4:
                    r["call_id"] = r["call_id"].replace(S.GEM4, S.GEM4_REPL)
                    r["model_requested"] = S.GEM4_REPL
                    r["served_model"] = S.GEM4_REPL + ("-20261220" if i % 2 else "")     # id or a dated snapshot of it
            rp.write_text("".join(json.dumps(r) + "\n" for r in raw))
            with open(d / "coded/v112_mentions.csv", newline="") as f:
                ment = list(csv.DictReader(f))
            for m in ment:
                if m["model"] == S.GEM4:
                    m["call_id"] = m["call_id"].replace(S.GEM4, S.GEM4_REPL)
                    m["model"] = S.GEM4_REPL
            with open(d / "coded/v112_mentions.csv", "w", newline="") as f:
                w = csv.DictWriter(f, fieldnames=S.A.MENTION_FIELDS)
                w.writeheader()
                w.writerows(ment)
            rec = json.loads((d / "coded/coding_record_v1_29.json").read_text())
            rec["raw_sha256"] = S.sha256_file(rp)
            (d / "coded/coding_record_v1_29.json").write_text(json.dumps(rec))
            cls.doc_carbon = S.score(rp, d / "coded", d / "_score", n_perm=199, n_boot=199, probes_path=probes_path,
                                     set_path=d / "set.json", set_anchor_path=d / "set_anchor.json", locked_h32=False,
                                     coded_sq_dir=d / "coded")
        finally:
            S.B.split_codes = saved

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_flag_written_only_with_carbon_records(self):
        self.assertEqual(self.doc_carbon["google_slot"], "filled by replacement")
        self.assertIn(S.GEM4_REPL, self.doc_carbon["google_slot_note"])
        self.assertNotIn("google_slot", self.doc_argon)           # Argon-requested records: the locked output

    def test_carbon_answers_are_kept_and_counted(self):
        mc = self.doc_carbon["MC"]
        self.assertEqual(mc["MC_Served"]["excluded"], 0)            # the id and its dated snapshot both pass
        self.assertAlmostEqual(mc["MC_Complete"]["share"], 1.0)
        self.assertEqual(mc["MC_Complete"]["dropped_per_arm"], {"P0": [], "P1": []})
        self.assertEqual(mc["MC_Truncation"][S.GEM4]["answered"], self.doc_argon["MC"]["MC_Truncation"][S.GEM4]["answered"])
        self.assertFalse(self.doc_carbon["VOID"]["void"])

    def test_p0_against_p1_tests_use_the_full_panel_and_match(self):
        a, c = self.doc_argon, self.doc_carbon
        for k in ("H32b_Parallel", "H32b_SameUniverse", "H32b_Sep_Naming", "H32b_Sep_Presence"):
            self.assertEqual(c["panels_used"][k], S.PANEL_N3, k)
            self.assertEqual(c["verdicts"][k], a["verdicts"][k], k)
        for k in ("H32b_Parallel", "H32b_Sep_Naming", "H32b_Sep_Presence"):
            self.assertEqual(c["tests"][k]["rho_w"], a["tests"][k]["rho_w"], k)
            self.assertEqual(c["tests"][k]["n"], a["tests"][k]["n"], k)
        self.assertEqual(c["tests"]["H32b_SameUniverse"]["delta_a"], a["tests"]["H32b_SameUniverse"]["delta_a"])

    def test_retest_runs_on_the_reduced_panel_and_is_capped(self):
        a, c = self.doc_argon, self.doc_carbon
        self.assertEqual(a["panels_used"]["H32b_Retest"], S.PANEL_N3)
        self.assertEqual(c["panels_used"]["H32b_Retest"], [S.FABLE, S.GPT6])
        self.assertEqual(a["verdicts"]["H32b_Retest"], "CONFIRMED")      # the synthetic P0 is Paper A's answers
        self.assertEqual(c["verdicts"]["H32b_Retest"], "MARGINAL")        # CONFIRMED becomes MARGINAL (X7)
        self.assertIn("reduced panel", c["tests"]["H32b_Retest"]["reduced_panel"])
        self.assertNotIn("reduced_panel", a["tests"]["H32b_Retest"])

    def test_paper_a_blocks_of_the_sensitivities_are_capped(self):
        def retest_labels(sens):
            out = {}
            for name, blk in sens.items():
                if not isinstance(blk, dict):
                    continue
                if name.startswith("S5"):
                    for cat, b in blk["per_left_out_category"].items():
                        out[f"{name}/{cat}"] = b.get("H32b_Retest")
                elif "H32b_Retest" in blk:
                    out[name] = blk["H32b_Retest"]
            return out
        a = retest_labels(self.doc_argon["sensitivities"])
        c = retest_labels(self.doc_carbon["sensitivities"])
        self.assertEqual(sorted(a), sorted(c))
        self.assertGreaterEqual(len(c), 8)
        for k, v in c.items():
            self.assertNotEqual(v, "CONFIRMED", k)
            if a[k] == "CONFIRMED":
                # the cap gives MARGINAL; on two models "both name the brand" rates fewer units, so a block that
                # drops units can fall under the locked n floor (UNDETERMINED)
                self.assertIn(v, ("MARGINAL", "UNDETERMINED"), k)
            else:
                self.assertEqual(v, a[k], k)
        self.assertEqual(self.doc_carbon["sensitivities"]["S8_SQ_both_sides"]["verdicts"]["H32b_Retest"], "MARGINAL")
        for k in ("S1_floor_6", "S2_equal_weight_null", "S3_uncentred", "S6_raw_cov_k2", "S10_as_locked_ranking"):
            self.assertEqual(c[k], "MARGINAL", k)                    # the blocks that keep every unit

    def test_served_check_runs_on_the_requested_id(self):
        probes = [p for p in S.load_probes(V129 / "dryrun/probes_v1_29_dryrun.jsonl")
                  if p["arm"] == "P0" and p["role"] == "CEP"][:4]
        cases = [(S.GEM4_REPL, S.GEM4_REPL + "-20261220", True), (S.GEM4_REPL, S.GEM4, False),
                 (S.GEM4, S.GEM4, True), (S.GEM4, S.GEM4_REPL, False)]

        def arms_of(chosen):
            raw, rows = [], []
            for p, (req, srv, _ok) in zip(probes, chosen):
                cid = f"{p['probe_id']}|{req}"
                raw.append({"call_id": cid, "probe_id": p["probe_id"], "substrate": p["substrate"], "model_requested": req,
                            "served_model": srv, "condition": "S0", "run": 1, "text": "answer", "status": "ok",
                            "error": None, "finish_reason": "stop"})
                rows.append({"call_id": cid, "mentioned": 1, "brand": "x"})
            return S.build_arms(raw, rows, probes)
        arms = arms_of(cases)
        self.assertEqual(len(arms["served_mismatch"]), 2)
        self.assertEqual(sorted(x["requested"] for x in arms["served_mismatch"]), sorted([S.GEM4_REPL, S.GEM4]))
        self.assertEqual(arms["answered"][(S.GEM4, "P0")], 2)       # both accepted records sit in Google's slot
        self.assertTrue(arms["google_replaced"])
        only_argon = arms_of([cases[2]] * 1)
        self.assertFalse(only_argon["google_replaced"])
        self.assertEqual(only_argon["answered"][(S.GEM4, "P0")], 1)


if __name__ == "__main__":
    unittest.main()
