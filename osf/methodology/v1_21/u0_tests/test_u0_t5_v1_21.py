#!/usr/bin/env python3
"""Tests of the t5 U0 builder (osf/methodology/v1_21/scripts/u0_t5_v1_21.py). Synthetic data only, except
test_reproduces_v115_t4_unit_table, which rebuilds v1.15's frozen t4 unit table in memory from the git objects
named in u0_v1_15.json (no judge reply, no valence, no P, C* or R; nothing written) and compares SHA-256.

Run from the repository root:
  PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s osf/methodology/v1_21/u0_tests -v
"""
from __future__ import annotations

import ast
import csv
import inspect
import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
import u0_t5_v1_21 as U  # noqa: E402

ROOT = U.ROOT
S, V = U.S, U.V
CTX = U.make_ctx()
REG = {sub: V.load_registry(CTX, *V.OMNI_REG[sub]) for sub in V.OMNI}     # (reg, unit, notes)
SHORT = {v: k for k, v in U.SUB_MAP.items()}
B_FIELDS = ["call_id", "substrate", "brand", "model", "condition", "run", "probe_id", "frame_id", "mentioned"]


def git(*args: str) -> str:
    r = subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""


def canon(sub: str, k: int):
    """(canonical name, unit key) of the k-th brand of a registry (sorted by unit key)."""
    reg, unit, _ = REG[sub]
    canon_of = {u: c for c, u in unit.items()}
    u = sorted(canon_of)[k]
    return canon_of[u], u


def rec(sub, model, run, q, text, cond="S0", phase="B", status="ok", served=None, cid=None):
    s = SHORT[sub]
    cid = cid or f"{s}|{phase}|q{q}|{model}|{cond}|{run}"
    return {"call_id": cid, "substrate": s, "phase": phase, "probe_id": f"q{q}", "frame_id": f"q{q}",
            "model_requested": model, "served_model": served or model, "condition": cond, "run": run,
            "prompt": f"What are the best {S.CATEGORY_LABELS[sub]}? (q{q})", "text": text, "status": status,
            "error": None if status == "ok" else "x"}


def world(named_fn, text_fn=None, models=U.N3, subs=V.OMNI, phase_a=True):
    """Synthetic t5: every N3 model answers 6 S0 Phase B questions x 3 runs per substrate (+ 112 Phase A S0 run-1
    calls per model so the 90% rule passes) and the coded Phase B rows say which brands each answer names.
    named_fn(sub, model, run, q) -> [unit keys]; text_fn(sub, names) -> answer text (default: one line per brand)."""
    raw, coded = [], {s: [] for s in U.SUB_MAP}
    for sub in subs:
        reg, unit, _ = REG[sub]
        canon_of = {u: c for c, u in unit.items()}
        for m in models:
            for run in (1, 2, 3):
                for q in range(1, 7):
                    keys = named_fn(sub, m, run, q)
                    names = [canon_of[k] for k in keys]
                    text = (text_fn(sub, names) if text_fn else
                            "\n".join(f"- **{n}:** a well-regarded choice with a long record." for n in names) or "None.")
                    r = rec(sub, m, run, q, text)
                    raw.append(r)
                    for u in sorted(canon_of):
                        coded[SHORT[sub]].append({"call_id": r["call_id"], "substrate": sub, "brand": u, "model": m,
                                                  "condition": "S0", "run": run, "probe_id": f"q{q}",
                                                  "frame_id": f"q{q}", "mentioned": int(u in keys)})
    if phase_a:
        for m in models:
            for i in range(112):
                raw.append(rec("v0.19", m, 1, 100 + i, "Yes.", phase="A", cid=f"A|{m}|{i}"))
    return raw, coded


def to_bytes(raw, coded):
    rb = "".join(json.dumps(r) + "\n" for r in raw).encode("utf-8")
    cb = {}
    for s, rows in coded.items():
        buf = io.StringIO()
        w = csv.DictWriter(buf, fieldnames=B_FIELDS, lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow(r)
        cb[s] = buf.getvalue().encode("utf-8")
    return rb, cb


def first_two(sub, m, run, q):
    return [canon(sub, 0)[1], canon(sub, 1)[1]]


def build(raw, coded, wave="t5"):
    rb, cb = to_bytes(raw, coded)
    return U.build_from_bytes(rb, cb, wave, log=lambda *_: None)


# ======================================================================================
# A. What is reused is the locked code, and the names are the locked scorer's
# ======================================================================================
class TestReuse(unittest.TestCase):
    def _fn_src(self, ref: str, path: str, name: str) -> str:
        src = git("show", f"{ref}:{path}")
        self.assertTrue(src, f"cannot read {path} at {ref}")
        node = next(n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name == name)
        return ast.get_source_segment(src, node)

    def test_v042_functions_verbatim(self):
        for path, names in U.V042_FUNCS.items():
            for name in names:
                self.assertEqual(self._fn_src(U.V042_PRELOCK_COMMIT, path, name),
                                 inspect.getsource(getattr(U, name)).rstrip(), name)

    def test_v042_functions_unchanged_in_v045(self):
        """v0.45 runs t5 on v0.42's code as merged at its lock (v0.45 section 5.1, 5.4)."""
        for path, names in U.V042_FUNCS.items():
            for name in names:
                self.assertEqual(self._fn_src("v0.45-prereg-r1", path, name),
                                 self._fn_src(U.V042_PRELOCK_COMMIT, path, name), name)

    def test_v042_constants(self):
        src = git("show", f"{U.V042_PRELOCK_COMMIT}:osf/v42/scripts/score_v0_42.py")
        self.assertIn('EXPECTED_PER_MODEL_COND = {"S0": 30 * 3 + 112', src)
        self.assertRegex(src, r"\nDROP_SHARE = 0\.90\b")
        self.assertIn('PHASE_A_DESIGN = {("S0", 1)}', src)
        self.assertEqual((U.EXPECTED_S0_PER_MODEL, U.DROP_SHARE, U.EXPECTED_ANSWERS_PER_SUB), (202, 0.90, 54))

    def test_v115_functions_verbatim(self):
        for name in U.V115_FUNCS:
            self.assertEqual(self._fn_src(U.V115_TAG, U.V115_SCORER, name),
                             inspect.getsource(getattr(U, name)).rstrip(), name)

    def test_lock_manifest_unchanged(self):
        """The new files sit outside what the lock hashes (score_v1_21.lock_files globs tests/): the manifest the
        locked scorer prints still equals the locked one, and every locked file still hashes to its line."""
        import score_v1_21 as T
        locked = (ROOT / T.MANIFEST_REL).read_text(encoding="utf-8")
        self.assertEqual(T.lock_manifest_text(), locked)
        self.assertEqual(git("show", f"{T.PREREG_TAG}:{T.MANIFEST_REL}"), locked)

    def test_code_pins(self):
        self.assertEqual(U.code_pins_ok(), {})
        self.assertEqual(git("rev-parse", "v1.11-prereg-r1:scripts/score_v1_11.py").strip(),
                         git("rev-parse", "HEAD:scripts/score_v1_11.py").strip())

    def test_names_and_settings_match_locked_scorer(self):
        import score_v1_21 as T
        for k, v in U.CODE_PINS.items():
            self.assertEqual(T.CODE_PINS[k], v)
        self.assertEqual(T.WAVE_FILES["t5"][0], f"prereg/{U.UNITS_NAME}")
        self.assertEqual(T.U0_T5_REL, f"prereg/{U.U0_NAME}")
        self.assertEqual(T.WAVE_FILES["t5"][1:], U.JUDGE_FILES)
        self.assertEqual((T.V45_RAW_REL, T.V45_ACQ_TAG), (U.V045_RAW_PATH, U.V045_RAW_TAG))
        self.assertEqual({U.V045_CODED.format(sub=s) for s in U.SUB_MAP},
                         {p for p in T.V45_CODED_REL if p.endswith("_phase_b.csv")})
        t5 = U.WAVE_SETTINGS["t5"]
        self.assertIsNone(t5["cap"])                                         # section 4.2
        self.assertEqual((t5["selfcon_seed"], t5["unit_order_seed"]), (T.SEEDS["selfcon"], T.SEEDS["unit_order"]))
        self.assertEqual((t5["selfcon_seed"], t5["unit_order_seed"]), (121003, 121000))   # section 6


# ======================================================================================
# B. The build on synthetic t5
# ======================================================================================
class TestBuild(unittest.TestCase):
    def test_one_window_per_certified_mention(self):
        res, drop = build(*world(first_two))
        self.assertEqual(drop["dropped_S0"], [])
        self.assertEqual(len(res["units"]), 5 * 54 * 2)
        self.assertEqual(res["misses"], [])
        for s in V.OMNI:
            r = res["per_set"][f"F t5 {s}"]
            self.assertEqual((r["answers_with_text"], r["mentions"], r["windows"], r["misses"]), (54, 108, 108, 0))
        u = res["units"][0]
        self.assertEqual((u["wave"], u["block"], u["panel"]), ("t5", "F", "N3"))
        self.assertTrue(u["set"].startswith("F t5 v0."))
        self.assertTrue(u["answer_id"].startswith(u["set"] + "::"))
        self.assertEqual(u["unit_id"], f"{u['answer_id']}#{u['brand']}")

    def test_no_window_cap_at_t5(self):
        """54 windows of one brand per category: all judged at t5; v1.15's t4 setting would keep 36."""
        def one(sub, m, run, q):
            return [canon(sub, 0)[1]]
        raw, coded = world(one)
        res5, _ = build(raw, coded, "t5")
        self.assertTrue(all(u["judged"] and u["j2"] for u in res5["units"]))
        self.assertEqual(len(res5["units"]), 5 * 54)
        res4, _ = build([dict(r) for r in raw], coded, "t4")
        self.assertEqual(sum(u["judged"] for u in res4["units"]), 5 * S.K_CAP_PER_BRAND)

    def test_selfcon_is_5pct_with_seed_121003(self):
        res, _ = build(*world(first_two))
        judged = [u for u in res["units"] if u["judged"]]
        sc = sorted(u["unit_id"] for u in judged if u["selfcon"])
        self.assertEqual(len(sc), S._k_of(S.SELFCON_SHARE, len(judged)))      # 27 of 540
        self.assertEqual(sc, S.stratified_sample(judged, S.SELFCON_SHARE, lambda u: (u["block"],), 121003))
        self.assertFalse(any(u["human"] for u in res["units"]))

    def test_only_s0_phase_b_answers_enter(self):
        raw, coded = world(first_two)
        extra = rec("v0.19", "gpt-6-astra", 1, 1, "- **X**", cond="S1")
        res, _ = build(raw + [extra], coded)
        self.assertEqual(len(res["units"]), 5 * 54 * 2)
        self.assertNotIn(extra["call_id"], {u["answer_id"].split("::")[1] for u in res["units"]})

    def test_drop_rule_drops_a_model(self):
        raw, coded = world(first_two)
        raw = [r for r in raw if not (r["model_requested"] == "gemini-4-argon" and r["phase"] == "A")]
        res, drop = build(raw, coded)
        self.assertEqual(drop["dropped_S0"], ["gemini-4-argon"])
        self.assertFalse(any(u["model"] == "gemini-4-argon" for u in res["units"]))
        self.assertEqual(res["per_set"]["F t5 v0.19"]["coded_rows_not_judged"], 18 * len(REG["v0.19"][1]))

    def test_served_mismatch_excluded(self):
        raw, coded = world(first_two)
        raw[0] = dict(raw[0], served_model="claude-opus-5-5")
        res, drop = build(raw, coded)
        self.assertEqual(drop["served_mismatch"], [raw[0]["call_id"]])
        self.assertEqual(res["per_set"]["F t5 v0.19"]["answers_with_text"], 53)


class TestMisses(unittest.TestCase):
    def _world_with_unwritten(self, n_bad):
        """The coded record names brand 2 in the first n_bad v0.20 answers, but the text does not name it."""
        cnt = {"n": 0}
        b2 = canon("v0.20", 2)

        def text_fn(sub, names):
            return "\n".join(f"- **{n}:** a well-regarded choice with a long record." for n in names if n != b2[0])

        def named(sub, m, run, q):
            keys = first_two(sub, m, run, q)
            if sub == "v0.20" and cnt["n"] < n_bad:
                cnt["n"] += 1
                keys = keys + [b2[1]]
            return keys
        return world(named, text_fn), b2[1]

    def test_extraction_miss_counted_and_listed(self):
        (raw, coded), b = self._world_with_unwritten(5)                     # 5 of 113 mentions = 4.4%
        res, _ = build(raw, coded)
        r = res["per_set"]["F t5 v0.20"]
        self.assertEqual((r["mentions"], r["windows"], r["misses"]), (113, 108, 5))
        self.assertEqual(len(res["misses"]), 5)
        self.assertTrue(all(m["set"] == "F t5 v0.20" and m["brand"] == b for m in res["misses"]))

    def test_extraction_miss_halt_above_5pct(self):
        (raw, coded), _ = self._world_with_unwritten(6)                     # 6 of 114 = 5.3%
        with self.assertRaises(U.Halt):
            build(raw, coded)

    def test_incomplete_coded_table_halts(self):
        raw, coded = world(first_two)
        coded["v21"] = coded["v21"][1:]
        with self.assertRaises(U.Halt):
            build(raw, coded)

    def test_brand_outside_registry_halts(self):
        raw, coded = world(first_two)
        coded["v22"][0] = dict(coded["v22"][0], brand="Not A Brand")
        with self.assertRaises(U.Halt):
            build(raw, coded)


class TestCoderDependence(unittest.TestCase):
    """U0 takes the named brands only from the coded Phase B table (v0.42's coder): documents the curly-apostrophe
    dependence (known coder issue, Nov 24) without fixing it."""
    def _one(self, sub, canon_name, coded_says):
        unitkey = REG[sub][1][canon_name]

        def named(s, m, run, q):
            return first_two(s, m, run, q) + ([unitkey] if s == sub and coded_says else [])

        def text_fn(s, names):
            lines = [f"- **{n}:** a well-regarded choice with a long record." for n in names if n != canon_name]
            if s == sub:
                lines.append(f"- **{canon_name.replace(chr(39), chr(0x2019))}:** praised by many reviewers.")
            return "\n".join(lines)
        return build(*world(named, text_fn))[0], unitkey

    def test_curly_apostrophe_window_found_when_coded(self):
        for sub, name in (("v0.20", "Paula's Choice"), ("v0.21", "L'Oréal Paris")):
            res, key = self._one(sub, name, coded_says=True)
            us = [u for u in res["units"] if u["category"] == sub and u["brand"] == key]
            self.assertEqual(len(us), 54, name)
            self.assertIn("’", us[0]["text"])
            self.assertEqual(res["misses"], [])

    def test_coder_miss_is_neither_unit_nor_extraction_miss(self):
        res, key = self._one("v0.20", "Paula's Choice", coded_says=False)
        self.assertFalse(any(u["brand"] == key for u in res["units"]))
        self.assertEqual(res["misses"], [])


# ======================================================================================
# C. Files: what the locked scorer reads, run once, refusals
# ======================================================================================
class TestFiles(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="v121_u0_"))
        raw, coded = world(first_two)
        rb, cb = to_bytes(raw, coded)
        (self.tmp / "in" / "coded").mkdir(parents=True)
        (self.tmp / "in" / "t5_raw.jsonl").write_bytes(rb)
        for s, b in cb.items():
            (self.tmp / "in" / "coded" / f"{s}_phase_b.csv").write_bytes(b)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def run_syn(self):
        return U.run_synthetic(self.tmp / "in" / "t5_raw.jsonl", self.tmp / "in" / "coded", self.tmp / "t5",
                               log=lambda *_: None)

    def test_files_read_by_locked_scorer(self):
        import score_v1_21 as T
        doc = self.run_syn()
        units_p = self.tmp / "t5" / T.WAVE_FILES["t5"][0]
        sha = T.sha256_file(units_p)
        self.assertEqual(doc["units_file"]["sha256"], sha)
        got = T.load_u0_misses(self.tmp / "t5", sha)
        self.assertEqual((got["n_misses"], got["by_unit"]), (0, {}))
        self.assertEqual(got["u0_check"]["halt"], [])
        with open(units_p, newline="", encoding="utf-8") as f:
            rd = csv.DictReader(f)
            self.assertEqual(rd.fieldnames, S.UNIT_COLS)
            rows = list(rd)
        self.assertEqual(len(rows), 540)
        self.assertTrue(all(r["wave"] == "t5" and r["judged"] == "1" for r in rows))

    def test_record_has_v115_keys(self):
        doc = self.run_syn()
        want = json.loads(git("show", f"{U.V115_TAG}:{U.V115_U0}") or git("show", f"v1.15:{U.V115_U0}"))
        self.assertLessEqual(set(want), set(doc))
        self.assertEqual(doc["extraction_misses"], [])
        self.assertEqual(doc["units"]["capped_out"], 0)
        self.assertEqual(doc["seeds"], {"window_cap": None, "selfcon": 121003, "unit_order": 121000})
        self.assertEqual(doc["calls_planned"]["J1"], 540 + doc["samples"]["selfcon"])

    def test_runs_once(self):
        self.run_syn()
        with self.assertRaises(U.Halt):
            self.run_syn()

    def test_synthetic_refuses_real_paths(self):
        with self.assertRaises(U.Halt):
            U.run_synthetic(ROOT / U.V045_RAW_PATH, self.tmp / "in" / "coded", self.tmp / "x")
        with self.assertRaises(U.Halt):
            U.run_synthetic(self.tmp / "in" / "t5_raw.jsonl", self.tmp / "in" / "coded", U.V121)

    def test_real_build_refuses_before_acquisition_and_after_judging(self):
        d = self.tmp / "t5dir"
        (d / "outputs").mkdir(parents=True)
        (d / U.JUDGE_FILES[0]).write_text("{}")
        bad = U.preflight(d, "HEAD")
        self.assertIn(U.JUDGE_FILES[0], bad)
        self.assertEqual("acquisition" in bad, U.rev(f"{U.V045_RAW_TAG}^{{commit}}") is None)
        self.assertNotIn("prereg", bad)
        with self.assertRaises(U.Halt):
            U.run_build("HEAD", d)

    def test_check_coded_detects_recoding(self):
        repo = self.tmp / "repo"
        cdir = repo / "osf/v45/data/coded"
        cdir.mkdir(parents=True)
        for s in U.SUB_MAP:
            shutil.copy(self.tmp / "in" / "coded" / f"{s}_phase_b.csv", cdir / f"{s}_phase_b.csv")
        for args in (("init", "-q"), ("add", "."), ("-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qm", "x")):
            subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True)
        read = []
        for s in U.SUB_MAP:
            data = (cdir / f"{s}_phase_b.csv").read_bytes()
            U.logged(read, "HEAD", U.V045_CODED.format(sub=s), data, U.blob_of(data))
        u0p = self.tmp / "u0.json"
        u0p.write_text(json.dumps({"inputs_read": read}))
        self.assertTrue(U.check_coded(u0p, repo)["pass"])
        (cdir / "v20_phase_b.csv").write_text("changed\n")
        self.assertFalse(U.check_coded(u0p, repo)["pass"])


# ======================================================================================
# D. The transcription reproduces v1.15's frozen t4 unit table (git objects; nothing written)
# ======================================================================================
class TestParityT4(unittest.TestCase):
    def test_reproduces_v115_t4_unit_table(self):
        r = U.parity_t4(log=lambda *_: None)
        self.assertTrue(r["pass"], r)
        self.assertEqual(r["got_units_sha256"], "2fb080fb982256265657244938a0c9c3e2eda09115f20ea3394b1b03bfa6e1ce")


if __name__ == "__main__":
    unittest.main()
