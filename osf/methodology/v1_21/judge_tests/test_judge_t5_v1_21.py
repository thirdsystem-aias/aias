#!/usr/bin/env python3
"""Tests of the t5 judge run (osf/methodology/v1_21/scripts/judge_t5_v1_21.py). Synthetic units and fake judges only:
no network, no API key, no provider SDK, no real data. The frozen output of a synthetic run is read with the locked
scorer's own loaders (score_v1_21.load_wave_dir, load_u0_misses, stage_j_core).

Run from the repository root:
  PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s osf/methodology/v1_21/judge_tests -v
"""
from __future__ import annotations

import hashlib
import json
import os
import random
import re
import shutil
import sys
import tempfile
import unittest
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

for _k in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "GOOGLE_API_KEY", "GEMINI_API_KEY"):
    os.environ.pop(_k, None)                     # no key is ever available to these tests

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
import judge_t5_v1_21 as JT  # noqa: E402
import u0_t5_v1_21 as U      # noqa: E402

J, S, T, R20, V = JT.J, JT.S, JT.T, JT.R20, JT.V
ROOT = JT.ROOT
UTC = timezone.utc


# ----------------------------------------------------------------------------------------------- synthetic world
def make_units(n_answers=8, n_brands=4, case_of=lambda c, i, b: "ok", selfcon_seed=JT.SEED_SELFCON):
    units = []
    for c in S.OMNI:
        spec = {"set": f"F t5 {c}", "block": "F", "panel": "N3", "wave": "t5", "category": c}
        for i in range(n_answers):
            a = {"answer_id": f"F t5 {c}::syn-{i:03d}", "model": U.N3[i % 3], "frame": f"q{i % 6 + 1}",
                 "run_idx": i % 3 + 1, "question": f"Which brands would you recommend in category {c[-2:]}?",
                 "channel": ""}
            for b in range(n_brands):
                text = f"Synthbrand {b} is described here (window {i}). CASE:{case_of(c, i, b)}"
                units.append(S._unit(spec, a, f"SB{b}", f"Synthbrand {b}", "mention", text, False, False))
    sc = set(S.stratified_sample(units, S.SELFCON_SHARE, lambda u: (u["block"],), selfcon_seed))
    for u in units:
        u["judged"], u["j2"], u["human"], u["selfcon"] = True, True, False, u["unit_id"] in sc
    return sorted(units, key=lambda u: u["unit_id"])


def write_world(base: Path, units, misses=()):
    per_set = {}
    for c in S.OMNI:
        n = sum(1 for u in units if u["category"] == c)
        k = sum(1 for m in misses if m["set"] == f"F t5 {c}")
        per_set[f"F t5 {c}"] = {"mentions": n + k, "windows": n, "misses": k, "miss_share": k / (n + k)}
    res = {"units": units, "misses": list(misses), "per_set": per_set}
    ub, doc = U.u0_doc(res, {"dropped_S0": []}, [], "t5", {"synthetic": True})
    U.write_u0(ub, doc, base, log=lambda *a: None)
    return JT.Paths(base, dry=True)


def quiet(*_a, **_k):
    pass


class ScriptedBatch:
    """A fake batch service whose replies follow the CASE marker of each window (no randomness):
    ok valid JSON | prose JSON inside a sentence (valid under v1.20 only) | bad2 two replies without JSON, then valid |
    never no JSON ever | cap first reply cut at the output cap (one complete object), then valid | served first reply
    from another model, then valid | err first item errored by the service, then valid."""

    def __init__(self, tin=900, tout=60, interrupt_after=None):
        self.tin, self.tout, self.interrupt_after = tin, tout, interrupt_after
        self.k, self.batches, self.n_submits, self.submitted = Counter(), {}, 0, []

    @staticmethod
    def obj(user):
        key = re.search(r"^TARGET BRAND: (.*)$", user, re.M).group(1) + re.search(r"\(window \d+\)", user).group(0)
        v = int(hashlib.sha256(key.encode()).hexdigest(), 16) % 5 - 2
        return json.dumps({"refers_to_brand": True, "evaluative": v != 0, "mixed": False, "valence": v,
                           "evidence": "synthetic" if v else ""})

    def reply(self, provider, kw):
        user = kw["messages"][0]["content"] if provider == "anthropic" else kw["input"]
        case = re.search(r"CASE:(\w+)", user).group(1)
        self.k[(kw["model"], user)] += 1
        k = self.k[(kw["model"], user)]
        text, served, cap = self.obj(user), kw["model"], False
        if case == "prose":
            text = "Here is the rating you asked for: " + text + " I hope this helps."
        elif case == "never" or (case == "bad2" and k <= 2):
            text = "The window is favourable."
        elif case == "cap" and k == 1:
            cap = True
        elif case == "served" and k == 1:
            served = "another-model"
        elif case == "err" and k == 1:
            return {"body": None, "error": "errored: synthetic"}
        if provider == "anthropic":
            body = {"type": "message", "model": served, "stop_reason": "max_tokens" if cap else "end_turn",
                    "content": [{"type": "text", "text": text}],
                    "usage": {"input_tokens": self.tin, "output_tokens": self.tout}}
        else:
            body = {"object": "response", "model": served, "status": "incomplete" if cap else "completed",
                    "incomplete_details": {"reason": "max_output_tokens"} if cap else None,
                    "output": [{"type": "message", "content": [{"type": "output_text", "text": text}]}],
                    "usage": {"input_tokens": self.tin, "output_tokens": self.tout,
                              "output_tokens_details": {"reasoning_tokens": 0}}}
        return {"body": body, "error": None}

    def submit(self, provider, items):
        self.n_submits += 1
        bid = f"scripted_{provider}_{self.n_submits:04d}"
        self.batches[bid] = {cid: self.reply(provider, kw) for cid, kw in items}
        self.submitted += [cid for cid, _ in items]
        return bid

    def status(self, provider, batch_id):
        return True, "ended"

    def results(self, provider, batch_id):
        return dict(self.batches[batch_id])

    def interrupt_now(self):
        if self.interrupt_after is not None and self.n_submits >= self.interrupt_after:
            self.interrupt_after = None
            return True
        return False


def run_scripted(P, bc, approval=None):
    return J.run(P, {}, approval=approval, sim=True, log=quiet, bc=bc)


class World(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="judge_t5_v121_"))

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)


# ----------------------------------------------------------------------------------------------- section 5: judge
class TestPromptAndRequest(World):
    def test_prompt_and_request_are_v111s(self):
        u = make_units(n_answers=1, n_brands=1)[0]
        req = S.build_request(u)
        self.assertEqual(req["system"], S.SYSTEM_PROMPT)
        self.assertEqual(req["user"], S.USER_TEMPLATE.format(brand=u["brand_display"], category=u["category_label"],
                                                             question=u["question"],
                                                             text_type=S.TEXT_TYPES["mention"], text=u["text"]))
        k1 = J.request_kwargs("claude-opus-5-5", "anthropic", req["system"], req["user"])
        k2 = J.request_kwargs("gpt-6.1-sol", "openai", req["system"], req["user"])
        self.assertEqual(k1["max_tokens"], 4096)
        self.assertEqual(k1["output_config"], {"effort": "low"})
        self.assertEqual(k1["system"], S.SYSTEM_PROMPT)
        self.assertEqual(k2["max_output_tokens"], 4096)
        self.assertEqual(k2["reasoning"], {"effort": "low"})
        self.assertEqual(k2["instructions"], S.SYSTEM_PROMPT)
        for kw in (k1, k2):
            self.assertEqual(J.sampling_params_sent(kw), [])
            self.assertNotIn("tools", kw)
            self.assertNotIn("response_format", json.dumps(J.params_record(kw)))

    def test_blinding(self):
        for u in make_units(n_answers=3, n_brands=2):
            user = S.build_request(u)["user"]
            for hidden in (u["model"], u["answer_id"], "t5", u["set"]):
                self.assertNotIn(hidden, user)

    def test_locked_constants(self):
        self.assertEqual(JT.constants_problems(), [])
        self.assertEqual(J.DEFAULT_ROLES, {"J1": "claude-opus-5-5", "J2": "gpt-6.1-sol"})

    def test_hooks_installed_and_locked_files_untouched(self):
        self.assertIs(J.jobs_for, JT.jobs_for)
        self.assertIs(J.make_record, JT.make_record)
        self.assertIs(J.custom_id, JT.custom_id)
        self.assertEqual(JT.locked_files_problems(), [])
        self.assertEqual(T.lock_manifest_text(), (ROOT / JT.MANIFEST_REL).read_text(encoding="utf-8"))
        self.assertTrue(re.fullmatch(r"[A-Za-z0-9_-]{1,64}", JT.custom_id("J2", "F t5 v0.19::x#SB1", "repeat", 3)))


# ----------------------------------------------------------------------------------------------- section 6: seeds
class TestOrderAndSamples(World):
    def test_unit_order_seed_121000(self):
        units = make_units()
        jobs, _ = JT.jobs_for(units, S.DEFAULT_PLAN)
        for phase in ("A", "A2"):
            for role in ("J1", "J2"):
                got = [j["unit_id"] for j in jobs if j["phase"] == phase and j["role"] == role]
                sel = sorted(u["unit_id"] for u in units if phase == "A" or u["selfcon"])
                random.Random(f"121000|{phase}|{role}").shuffle(sel)
                self.assertEqual(got, sel)
        self.assertEqual([j["phase"] for j in jobs], sorted([j["phase"] for j in jobs], key=J.PHASES.index))

    def test_same_as_v111_but_seed(self):
        units = make_units()
        v111, _ = JT._V111_JOBS_FOR(units, S.DEFAULT_PLAN)
        self.assertEqual(JT.jobs_for(units, S.DEFAULT_PLAN, seed=S.SEEDS["unit_order"])[0], v111)
        self.assertNotEqual(JT.jobs_for(units, S.DEFAULT_PLAN)[0], v111)

    def test_j2_every_window_and_repeat_counts(self):
        units = make_units()
        jobs, _ = JT.jobs_for(units, S.DEFAULT_PLAN)
        c = Counter((j["phase"], j["role"]) for j in jobs)
        n, k = len(units), round(0.05 * len(units))
        self.assertEqual((c[("A", "J1")], c[("A", "J2")], c[("A2", "J1")], c[("A2", "J2")]), (n, n, k, k))
        for key, val in S.REDUCTION_ORDER:          # v1.11's budget reductions touch only E: t5's plan never changes
            self.assertEqual(JT.jobs_for(units, {**S.DEFAULT_PLAN, key: val})[0], jobs)

    def test_selfcon_sample_is_5pct_seed_121003(self):
        P = write_world(self.tmp, make_units())
        _u0, units = JT.check_u0_and_units(P)
        self.assertEqual(sum(u["selfcon"] for u in units), round(0.05 * len(units)))

    def test_refuses_other_selfcon_seed(self):
        P = write_world(self.tmp, make_units(selfcon_seed=111003))
        with self.assertRaisesRegex(S.Halt, "self-consistency"):
            JT.check_u0_and_units(P)

    def test_refuses_capped_or_j2_less_units(self):
        for flag in ("judged", "j2"):
            units = make_units()
            units[3][flag] = False
            P = write_world(self.tmp / flag, units)
            with self.assertRaisesRegex(S.Halt, "J2 flag off" if flag == "j2" else "not judged"):
                JT.check_u0_and_units(P)


# ----------------------------------------------------------------------------------------------- U0 refusals
class TestU0Refusals(World):
    def test_missing_u0(self):
        with self.assertRaisesRegex(S.Halt, "U0 has not run"):
            JT.check_u0_and_units(JT.Paths(self.tmp))

    def test_units_hash_mismatch(self):
        P = write_world(self.tmp, make_units())
        P.units.write_bytes(P.units.read_bytes() + b"\n")
        with self.assertRaisesRegex(S.Halt, "differs from U0"):
            JT.check_u0_and_units(P)

    def test_no_extraction_misses_list(self):
        P = write_world(self.tmp, make_units())
        d = json.loads(P.u0.read_text())
        del d["extraction_misses"]
        P.u0.write_text(json.dumps(d))
        with self.assertRaisesRegex(S.Halt, "extraction_misses"):
            JT.check_u0_and_units(P)

    def test_miss_share_above_5pct_halts(self):
        misses = [{"set": "F t5 v0.19", "answer_id": f"x{i}", "brand": "SB0"} for i in range(5)]
        P = write_world(self.tmp, make_units(), misses)
        with self.assertRaisesRegex(S.Halt, "5%"):
            JT.check_u0_and_units(P)


# ----------------------------------------------------------------------------------------------- section 5: retries
CASES = ("ok", "prose", "bad2", "never", "cap", "served", "err")
EXPECTED_MAIN_RECORDS = {"ok": 1, "prose": 1, "bad2": 3, "never": 3, "cap": 2, "served": 2, "err": 2}


class TestRetries(World):
    def test_retry_rules(self):
        units = make_units(case_of=lambda c, i, b: CASES[(i * 4 + b) % len(CASES)])
        P = write_world(self.tmp, units)
        bc = ScriptedBatch()
        self.assertEqual(run_scripted(P, bc), 0)
        recs = J.read_raw(P.raw)
        case = {u["unit_id"]: re.search(r"CASE:(\w+)", u["text"]).group(1) for u in units}
        n = Counter((r["role"], r["unit_id"]) for r in recs if r["pass"] == "main")
        for role in ("J1", "J2"):
            for uid, cs in case.items():
                self.assertEqual(n[(role, uid)], EXPECTED_MAIN_RECORDS[cs], (role, cs))
        oc20, oc11 = R20.outcomes(recs, J.DEFAULT_ROLES), S.outcomes(recs, J.DEFAULT_ROLES)
        for role in ("J1", "J2"):
            for uid, cs in case.items():
                want = S.FAIL if cs == "never" else S.VALID
                self.assertEqual(oc20[(role, uid, "main")]["status"], want, (role, cs))
                if cs == "prose":       # counts under v1.20 (not retried); v1.11 alone would have retried it
                    self.assertEqual(oc11[(role, uid, "main")]["status"], S.UNJUDGED)
        for r in recs:
            self.assertEqual(r["phase_id"], "v1.21")
            self.assertEqual(r["valid"], R20.record_judgement(r) is not None)
            if case[r["unit_id"]] == "prose" and r["status"] == "ok":
                self.assertTrue(r["valid"])
                self.assertFalse(r["valid_v1_11"])
            if case[r["unit_id"]] == "cap" and r["attempt"] == 1 and r["pass"] == "main":
                self.assertFalse(r["valid"])
                self.assertIn("output cap", r["parse_error"])
        self.assertEqual({w for r in recs for w in r["sampling_parameters_sent"]}, set())
        self.assertTrue(all(cid.startswith("v121-") for cid in bc.submitted))
        self.assertEqual(max(Counter(bc.submitted).values()), 1)          # no request id sent twice

    def test_repeat_pass_on_selfcon_units_only(self):
        units = make_units()
        P = write_world(self.tmp, units)
        self.assertEqual(run_scripted(P, ScriptedBatch()), 0)
        rep = {(r["role"], r["unit_id"]) for r in J.read_raw(P.raw) if r["pass"] == "repeat"}
        sc = {u["unit_id"] for u in units if u["selfcon"]}
        self.assertEqual(rep, {(role, uid) for role in ("J1", "J2") for uid in sc})


# ----------------------------------------------------------------------------------------------- section 12: cost
def seed_spend(P, usd):
    P.raw.parent.mkdir(parents=True, exist_ok=True)
    rec = {"phase_id": "v1.21", "call_id": "seed", "role": "J1", "judge_model": "claude-opus-5-5",
           "provider": "anthropic", "unit_id": "synthetic-prior-spend", "pass": "main", "plan_phase": "A",
           "attempt": 1, "status": "error", "valid": False, "usd": usd, "mode": "batch",
           "sampling_parameters_sent": []}
    P.raw.write_text(json.dumps(rec) + "\n", encoding="utf-8")


def guard_events(P):
    return [json.loads(x) for x in P.guard_log.read_text().splitlines()] if P.guard_log.exists() else []


class TestCostGuard(World):
    def test_planning_figure_from_locked_numbers(self):
        self.assertAlmostEqual(JT.planning_usd(1), 0.0048575, places=7)
        self.assertAlmostEqual(JT.planning_usd(1547), 7.514511, places=9)
        self.assertEqual(round(JT.planning_usd(1644), 2), 7.99)
        self.assertEqual(round(JT.planning_usd(97), 2), 0.47)

    def test_pause_at_80_without_approval(self):
        P = write_world(self.tmp, make_units())
        seed_spend(P, 80.0)
        bc = ScriptedBatch()
        self.assertEqual(run_scripted(P, bc), 4)
        self.assertEqual(bc.n_submits, 0)
        self.assertTrue(any("PAUSED" in str(e.get("reason")) for e in guard_events(P)))

    def test_approval_past_pause_continues(self):
        P = write_world(self.tmp, make_units())
        seed_spend(P, 80.0)
        self.assertEqual(run_scripted(P, ScriptedBatch(), approval="synthetic test approval"), 0)
        self.assertTrue(any(e["event"] == "approval past the pause threshold" for e in guard_events(P)))

    def test_pause_reached_during_the_run(self):
        P = write_world(self.tmp, make_units(n_answers=30))
        seed_spend(P, 79.0)
        bc = ScriptedBatch(tout=4096)                                    # every call at the 4,096-token cap
        self.assertEqual(run_scripted(P, bc), 4)
        self.assertTrue(any("PAUSED" in str(e.get("reason")) for e in guard_events(P)))
        recs = J.read_raw(P.raw)
        self.assertLess(sum(r["usd"] for r in recs), JT.CAP_USD)
        jobs, _ = JT.jobs_for(S.read_units(P.units), S.DEFAULT_PLAN)
        self.assertLess(len(recs) - 1, len(jobs))

    def test_hard_cap_100(self):
        P = write_world(self.tmp, make_units())
        seed_spend(P, 99.9)
        bc = ScriptedBatch()
        self.assertEqual(run_scripted(P, bc, approval="synthetic test approval"), 4)
        new = J.read_raw(P.raw)[1:]
        jobs, _ = JT.jobs_for(S.read_units(P.units), S.DEFAULT_PLAN)
        self.assertLess(len(new), len(jobs) // 4)                   # only what fits under the cap was sent
        # every batch was submitted only when recorded spend + worst cases in flight + its worst case <= US$100
        spent = 99.9
        for e in [json.loads(x) for x in P.batches.read_text().splitlines()]:
            if e["event"] == "submitted":
                self.assertLessEqual(spent + e["worst_case_usd"], 100.0 + 1e-9)
            else:
                spent += sum(r["usd"] for r in new if r.get("batch_id") == e["batch_id"])
        self.assertLessEqual(sum(r["usd"] for r in J.read_raw(P.raw)), 100.0)
        self.assertTrue(any("CAP" in str(e.get("reason")) for e in guard_events(P)))

    def test_worst_case_is_batch_price_at_output_cap(self):
        u = make_units(n_answers=1, n_brands=1)[0]
        req = S.build_request(u)
        kw = J.request_kwargs("claude-opus-5-5", "anthropic", req["system"], req["user"])
        w = J.worst_usd("claude-opus-5-5", "anthropic", kw, JT.JUDGE_WINDOW_OPENS, batch=True)
        self.assertAlmostEqual(w, (len(json.dumps(kw).encode()) * 2.0 + 4096 * 10.0) / 1e6)


# ----------------------------------------------------------------------------------------------- section 13: freeze
V115_FROZEN_KEYS = ("phase", "frozen_utc", "raw_file", "raw_sha256", "records", "roles", "batches_sha256",
                    "plan_sha256", "units_sha256", "u0_refs", "spend_usd", "outcomes", "sampling_parameters_sent",
                    "served_models")                                     # judge_v1_15.freeze's keys


class TestFreezeReadByLockedScorer(World):
    def _run_and_freeze(self, case_of=lambda c, i, b: "prose" if (i + b) % 5 == 0 else "ok"):
        units = make_units(case_of=case_of)
        P = write_world(self.tmp, units)
        bc = ScriptedBatch(interrupt_after=3)
        self.assertEqual(run_scripted(P, bc), 4)                                  # interrupted, batch in flight
        self.assertTrue(J.open_batches(P))
        self.assertEqual(JT.freeze(P, quiet), 3)                                  # refuses with a batch in flight
        self.assertEqual(run_scripted(P, bc), 0)                                  # re-attaches, finishes
        self.assertEqual(max(Counter(bc.submitted).values()), 1)                  # nothing resent
        self.assertEqual(JT.freeze(P, quiet), 0)
        return P, units

    def test_frozen_format(self):
        P, units = self._run_and_freeze()
        fz = json.loads(P.frozen.read_text())
        for k in V115_FROZEN_KEYS:
            self.assertIn(k, fz)
        self.assertEqual(fz["phase"], "v1.21")
        self.assertEqual(fz["raw_sha256"], V.sha256(P.raw))
        self.assertEqual(fz["units_sha256"], json.loads(P.u0.read_text())["units_file"]["sha256"])
        self.assertEqual(fz["roles"], {"J1": "claude-opus-5-5", "J2": "gpt-6.1-sol"})
        self.assertEqual(fz["jobs_left"], 0)
        self.assertEqual(fz["seeds"], {"unit_order": 121000, "selfcon": 121003})
        self.assertEqual(fz["outcomes"]["J1 main"], {S.VALID: len(units)})
        self.assertEqual(Path(P.raw).relative_to(P.base).as_posix(), T.WAVE_FILES["t5"][2])
        self.assertEqual(Path(P.frozen).relative_to(P.base).as_posix(), T.WAVE_FILES["t5"][1])
        self.assertEqual(JT.freeze(P, quiet), 3)                                  # freezes once
        self.assertEqual(J.run(P, {}, sim=True, log=quiet, bc=ScriptedBatch()), 3)  # --run refuses after it

    def test_locked_scorer_reads_it(self):
        P, units = self._run_and_freeze()
        rows, roles, info = T.load_wave_dir(P.base, "t5")
        self.assertEqual(len(rows), len(units))
        self.assertEqual(roles, J.DEFAULT_ROLES)
        self.assertTrue(all(r["J1"]["status"] == S.VALID and r["J2"]["status"] == S.VALID for r in rows))
        sc = {u["unit_id"] for u in units if u["selfcon"]}
        self.assertEqual({r["unit_id"] for r in rows if r["J1rep"]["status"] == S.VALID}, sc)
        u0m = T.load_u0_misses(P.base, info["units_sha256"])
        self.assertEqual(u0m["n_misses"], 0)
        rows4 = [dict(r, wave="t4") for r in rows]          # a synthetic stand-in for t4, only to run Stage J's core
        out = self.tmp / "stage_j"
        draws = T.Draws(50, 50, 50)
        doc = T.write_stage_j(out, {"t4": rows4, "t5": rows},
                              lambda ws: T.stage_j_core(ws, roles, draws, {"t5_u0": u0m, "inputs": {"t5": info}}))
        self.assertIn("H1_t5_Judge_Agreement", doc)
        self.assertIn(doc["H1_t5_Judge_Agreement"]["verdict"], ("CONFIRMED", "MARGINAL", "FALSIFIED", "UNDETERMINED"))
        sj, waves = T.read_stage_j(out)
        self.assertEqual(len(waves["t5"].rows), len(units))
        self.assertEqual(T.misses_from_stage_j(sj), {})

    def test_raw_change_after_freeze_halts_scorer(self):
        P, _ = self._run_and_freeze()
        with open(P.raw, "a") as f:
            f.write("\n")
        with self.assertRaisesRegex(S.Halt, "frozen hash"):
            T.load_wave_dir(P.base, "t5")


# ----------------------------------------------------------------------------------------------- refusals
GOOD = datetime(2026, 12, 8, 12, 0, tzinfo=UTC)


class TestRefusals(World):
    def refusals(self, P, now=GOOD, other="synthetic attestation", prices="synthetic attestation", extra=(), ps=""):
        return " | ".join(JT.run_refusals(P, now, other, prices, extra, ps_text=ps, check_remote=False))

    def test_before_the_judge_window(self):
        P = write_world(self.tmp, make_units())
        self.assertIn("before the judge window", self.refusals(P, now=datetime(2026, 12, 7, 5, 59, tzinfo=UTC)))
        self.assertNotIn("before the judge window", self.refusals(P, now=datetime(2026, 12, 7, 6, 0, tzinfo=UTC)))

    def test_attestations_required(self):
        P = write_world(self.tmp, make_units())
        msg = self.refusals(P, other=None, prices="")
        self.assertIn("--no-other-collection", msg)
        self.assertIn("--prices-reread", msg)

    def test_other_collection_running(self):
        P = write_world(self.tmp, make_units())
        self.assertIn("another collection", self.refusals(P, ps="4242 1 python3 osf/v45/scripts/acquire_v0_45.py --run"))

    def test_declared_collection_within_24h(self):
        P = write_world(self.tmp, make_units())
        blk = JT.parse_blackout(f"synthetic collection|{(GOOD + timedelta(hours=20)).isoformat()}|"
                                f"{(GOOD + timedelta(hours=40)).isoformat()}")
        self.assertIn("declared collection", self.refusals(P, extra=[blk]))
        later = JT.parse_blackout(f"synthetic collection|{(GOOD + timedelta(hours=25)).isoformat()}|"
                                  f"{(GOOD + timedelta(hours=40)).isoformat()}")
        self.assertNotIn("declared collection", self.refusals(P, extra=[later]))

    def test_u0_missing_and_frozen(self):
        self.assertIn("U0 has not run", self.refusals(JT.Paths(self.tmp)))
        P = write_world(self.tmp / "w", make_units())
        P.frozen.parent.mkdir(parents=True)
        P.frozen.write_text("{}")
        self.assertIn("frozen", self.refusals(P))

    def test_anchor(self):
        obj = JT._rev(f"refs/tags/{JT.PREREG_TAG}")
        self.assertEqual(JT.anchor_problems(ROOT, f"{obj}\trefs/tags/{JT.PREREG_TAG}\n"), [])
        self.assertTrue(JT.anchor_problems(ROOT, f"{'0' * 40}\trefs/tags/{JT.PREREG_TAG}\n"))
        self.assertTrue(JT.anchor_problems(ROOT, ""))
        self.assertIn("anchor missing", JT.anchor_problems(self.tmp, "")[0])

    def test_main_run_refuses_now_without_network(self):
        P = write_world(self.tmp, make_units())
        before = sorted(p.relative_to(self.tmp).as_posix() for p in self.tmp.rglob("*"))
        with self.assertRaises(SystemExit) as cm:
            JT.main(["--run", "--t5-dir", str(self.tmp), "--no-other-collection", "synthetic",
                     "--prices-reread", "synthetic"])
        self.assertIn("REFUSED", str(cm.exception))
        self.assertEqual(sorted(p.relative_to(self.tmp).as_posix() for p in self.tmp.rglob("*")), before)
        self.assertFalse(P.raw.exists())

    def test_other_collections_ignores_self_and_parents(self):
        ps = "\n".join(["100 1 zsh -ic python3 osf/methodology/v1_21/scripts/judge_t5_v1_21.py --run",
                        "101 100 python3 osf/methodology/v1_21/scripts/judge_t5_v1_21.py --run",
                        "200 1 python3 osf/v45/scripts/acquire_v0_45.py --run",
                        "300 1 python3 scripts/judge_v1_11.py --run",
                        "400 1 python3 osf/methodology/v1_21/scripts/judge_t5_v1_21.py --run",
                        "500 1 vim notes.txt"])
        got = [x.split()[0] for x in JT.other_collections(ps, me=101)]
        self.assertEqual(got, ["200", "300", "400"])


# ----------------------------------------------------------------------------------------------- modes
class TestModes(World):
    def test_dry_run(self):
        P = write_world(self.tmp, make_units())
        lines = []
        self.assertEqual(JT.dry_run(P, log=lines.append), 0)
        txt = "\n".join(lines)
        self.assertIn("requests with a sampling parameter: 0", txt)
        self.assertIn("US$7.99 at 1644 windows", txt)
        self.assertIn("provider SDKs imported: none", txt)
        self.assertTrue(P.dry_txt.exists())
        self.assertFalse(P.raw.exists())

    def test_simulate_with_v111_fake_judge(self):
        write_world(self.tmp, make_units())
        res = JT.simulate(self.tmp, log=quiet)
        self.assertEqual(res["rc"][2], 0)
        self.assertFalse(res["resent"])
        self.assertGreaterEqual(res["batches"], 3)
        T.load_wave_dir(self.tmp, "t5")                     # the locked scorer accepts the frozen record

    def test_simulate_refuses_real_folder(self):
        with self.assertRaises(SystemExit):
            JT.main(["--simulate", str(JT.V121)])


class TestZNoNetwork(unittest.TestCase):
    def test_no_provider_sdk_imported_and_no_key(self):
        self.assertEqual([m for m in ("anthropic", "openai", "google.genai") if m in sys.modules], [])
        self.assertFalse(any(os.environ.get(k) for k in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "GOOGLE_API_KEY")))
        self.assertFalse((JT.V121 / "data").exists())
        self.assertFalse((JT.V121 / JT.FROZEN_REL).exists())


if __name__ == "__main__":
    unittest.main()
