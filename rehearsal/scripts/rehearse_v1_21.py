#!/usr/bin/env python3
"""
rehearse_v1_21.py - SYNTHETIC end-to-end rehearsal of the v1.21 Sentiment judge run and its scoring.

Everything here is SYNTHETIC: invented t5 and t4 answers in v0.45's raw and coded schemas, a stub judge that
returns deterministic fake labels, invented P and C* tables, and (path "labels") invented student labels. No
number written by this script is a result. No model is called and no data is collected.

Chain (each step uses the repository's own code, unchanged):
  1. synthetic v0.45 inputs: t5_raw.jsonl + coded/{v19..v23}_phase_{a,b}.csv + v45_unit_table.csv, committed in a
     scratch git checkout with tag v0.45-acquisition-locked (so the scorer's real Pins check runs on them);
  2. U0: u0_t5_v1_21.run_synthetic -> prereg/units_v1_21.csv, prereg/u0_v1_21.json;
  3. judge: judge_t5_v1_21.dry_run (cost lines, refusal status), then judge_v1_11.run twice with the STUB judge
     behind judge_v1_11.FakeBatchClient (calibration, batches, retries, an interruption with a batch in flight,
     re-attachment), then judge_t5_v1_21.freeze;
  4. Stage J: score_v1_21.load_wave_dir (t5) + build_unit_rows (t4 stand-in) + load_u0_misses + stage_j_core;
  5. Stage C: score_v1_21.v45_pins + presence_t5 on the scratch checkout, a synthetic stage1-shaped t4 file,
     misses_from_stage_j, stage_c_core (every pre-registered row, secondaries, checks, sensitivities);
  6. Paper B path: with labels (synthetic students) or without (on hold): v1.11 Paper B section 2 rules V0-V3.

No-network guarantees (asserted, recorded in run_record.json): every *_API_KEY is removed from the environment;
an import hook makes any provider SDK import fail (and records it); socket connect is replaced by a function that
raises; judge_v1_11.DISPATCH and RealBatchClient are replaced by functions that raise; the run fails unless the
stub answered every batch item and no blocked call was attempted.

Usage: python3 rehearsal/scripts/rehearse_v1_21.py CASE OUT [--draws N] [--labels none|agree|noisy] [--seed N]
  CASE: separable | tracks | judge_fail
"""
from __future__ import annotations

import os
import sys

# ---- 0. NO-NETWORK GUARD (before anything else is imported) --------------------------------------------------
REMOVED_KEYS = sorted(k for k in os.environ if k.endswith("_API_KEY") or k in ("ANTHROPIC_AUTH_TOKEN",))
for _k in REMOVED_KEYS:
    os.environ.pop(_k, None)
import importlib.abc  # noqa: E402
import socket  # noqa: E402

BLOCKED = []
SDK_ROOTS = ("anthropic", "openai", "google.genai", "google.generativeai")


class _BlockSDK(importlib.abc.MetaPathFinder):
    """Any import of a provider SDK raises ImportError and is recorded (the run then fails its assertion)."""

    def find_spec(self, name, path=None, target=None):
        if any(name == r or name.startswith(r + ".") for r in SDK_ROOTS):
            BLOCKED.append(f"import {name}")
            raise ImportError(f"REHEARSAL: provider SDK import blocked ({name})")
        return None


for _m in list(sys.modules):
    if any(_m == r or _m.startswith(r + ".") for r in SDK_ROOTS):
        del sys.modules[_m]
sys.meta_path.insert(0, _BlockSDK())


def _blocked(*a, **k):
    BLOCKED.append(repr(a)[:120])
    raise RuntimeError("REHEARSAL: network blocked")


socket.socket.connect = _blocked
socket.socket.connect_ex = _blocked
socket.create_connection = _blocked

import argparse  # noqa: E402
import csv  # noqa: E402
import hashlib  # noqa: E402
import io  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import random  # noqa: E402
import re  # noqa: E402
import subprocess  # noqa: E402
import time  # noqa: E402
from collections import Counter, defaultdict  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
V121 = ROOT / "osf/methodology/v1_21"
for _p in (ROOT / "scripts", V121 / "scripts", V121 / "u0_tests"):
    sys.path.insert(0, str(_p))
import score_v1_11 as S  # noqa: E402
import judge_v1_11 as J  # noqa: E402
import score_v1_21 as T  # noqa: E402
import u0_t5_v1_21 as U  # noqa: E402
import judge_t5_v1_21 as JT  # noqa: E402
import test_u0_t5_v1_21 as UT  # noqa: E402  (its registry helpers: REG, rec, B_FIELDS)

SYNTH = "SYNTHETIC"


def _never(*a, **k):
    BLOCKED.append("judge_v1_11 real dispatch")
    raise RuntimeError("REHEARSAL: real judge dispatch blocked")


class _NoRealBatch:
    def __init__(self, *a, **k):
        _never()


J.DISPATCH = {k: _never for k in ("anthropic", "openai", "google")}
J.RealBatchClient = _NoRealBatch

# ---- 1. SYNTHETIC WORLD -------------------------------------------------------------------------------------
LEX = {2: "an outstanding pick that reviewers praise", 1: "a solid, well-liked choice",
       0: "available in this range", -1: "a choice with known drawbacks", -2: "a weak pick that reviewers criticise"}
MODEL_SHIFT = {"claude-fable-5-2": 0.2, "gpt-6-astra": 0.0, "gemini-4-argon": -0.2}


def h01(*parts) -> float:
    return int(hashlib.sha256("|".join(map(str, parts)).encode()).hexdigest()[:12], 16) / float(16 ** 12)


def brand_traits(case: str, seed: int):
    """Per registry: popularity weight and tone latent per unit key (t5), and the t4 tone (small drift)."""
    rng = np.random.default_rng(seed)
    traits = {}
    for sub in UT.V.OMNI:
        reg, unit, _ = UT.REG[sub]
        keys = sorted(set(unit.values()))
        order = list(rng.permutation(len(keys)))
        pop = {k: 1.0 / (order[i] + 1) ** 0.8 for i, k in enumerate(keys)}
        z = {k: -(order[i] - (len(keys) - 1) / 2) / (len(keys) / 3.5) for i, k in enumerate(keys)}
        tone = {}
        for k in keys:
            if case == "tracks":
                tone[k] = 0.9 * z[k] + rng.normal(0, 0.3)
            else:
                tone[k] = rng.normal(0, 0.8)
        tone4 = {k: tone[k] + rng.normal(0, 0.2) for k in keys}
        traits[sub] = {"keys": keys, "pop": pop, "tone": {"t5": tone, "t4": tone4}}
    return traits


def world(traits, wave: str, seed: int):
    """v0.45-shaped raw records and coded Phase B rows. Returns (raw, coded, truth, named_count)."""
    rng = np.random.default_rng(seed + (5 if wave == "t5" else 4))
    raw, coded, truth = [], {s: [] for s in U.SUB_MAP}, {}
    named_count = Counter()
    for sub in UT.V.OMNI:
        reg, unit, _ = UT.REG[sub]
        canon_of = {u: c for c, u in unit.items()}
        tr = traits[sub]
        keys = tr["keys"]
        w = np.array([tr["pop"][k] for k in keys])
        w = w / w.sum()
        for m in U.N3:
            for run in (1, 2, 3):
                for q in range(1, 7):
                    k = int(rng.integers(3, 8))
                    chosen = list(rng.choice(keys, size=min(k, len(keys)), replace=False, p=w))
                    register = rng.normal(0, 0.7)
                    lines = []
                    cid = f"{wave}|{UT.SHORT[sub]}|B|q{q}|{m}|S0|{run}"
                    for b in chosen:
                        v = int(np.clip(round(tr["tone"][wave][b] + register + MODEL_SHIFT[m] + rng.normal(0, 0.5)), -2, 2))
                        truth[(cid, b)] = v
                        named_count[(sub, b)] += 1
                        lines.append(f"- **{canon_of[b]}:** {LEX[v]}.")
                    r = UT.rec(sub, m, run, q, "\n".join(lines), cid=cid)
                    raw.append(r)
                    for u in sorted(canon_of):
                        coded[UT.SHORT[sub]].append({"call_id": cid, "substrate": sub, "brand": u, "model": m,
                                                     "condition": "S0", "run": run, "probe_id": f"q{q}",
                                                     "frame_id": f"q{q}", "mentioned": int(u in chosen)})
    for m in U.N3:                     # Phase A S0 run-1 calls so that v0.42's 90% rule passes (as the U0 tests)
        for i in range(112):
            raw.append(UT.rec("v0.19", m, 1, 100 + i, "Yes.", phase="A", cid=f"{wave}|A|{m}|{i}"))
    return raw, coded, truth, named_count


def write_v45_inputs(d: Path, raw, coded) -> Path:
    """Raw and coded files in v0.45's paths (relative to a checkout root d)."""
    (d / "osf/v45/data/coded").mkdir(parents=True, exist_ok=True)
    rp = d / U.V045_RAW_PATH
    rp.write_text("".join(json.dumps(r) + "\n" for r in raw), encoding="utf-8")
    for s, rows in coded.items():
        buf = io.StringIO()
        wr = csv.DictWriter(buf, fieldnames=UT.B_FIELDS, lineterminator="\n")
        wr.writeheader()
        wr.writerows(rows)
        (d / f"osf/v45/data/coded/{s}_phase_b.csv").write_text(buf.getvalue(), encoding="utf-8")
        (d / f"osf/v45/data/coded/{s}_phase_a.csv").write_text(",".join(UT.B_FIELDS) + "\n", encoding="utf-8")
    return rp


def presence_tables(traits, named_count, seed: int, wave: str):
    """Synthetic P (share of the wave's 54 category answers naming the brand, x100, plus noise) and phi."""
    rng = np.random.default_rng(seed + (55 if wave == "t5" else 44))
    rows = []
    for sub in UT.V.OMNI:
        for b in traits[sub]["keys"]:
            p = float(np.clip(100.0 * named_count[(sub, b)] / 54.0 + rng.normal(0, 5), 0, 100))
            u = rng.random()
            part = "saturated" if u < 0.1 else ("undefined" if u < 0.2 else "defined")
            phi = float(rng.uniform(0, 9)) if part == "defined" else ""
            rows.append({"substrate": sub, "brand": b, "P": round(p, 4), "phi": phi, "part": part})
    return rows


def commit_checkout(d: Path, table_rows) -> Path:
    """v45_unit_table.csv with v0.45's column names, then git init + commit + tag v0.45-acquisition-locked."""
    tp = d / T.V45_TABLE_REL
    with open(tp, "w", newline="", encoding="utf-8") as f:
        wr = csv.writer(f, lineterminator="\n")
        wr.writerow(["substrate", "brand", "P_t5_S0", "phi_t5_S0", "phi_partition_t5_S0", "note"])
        for r in table_rows:
            wr.writerow([r["substrate"], r["brand"], r["P"], r["phi"], r["part"], SYNTH])
    g = ["git", "-C", str(d), "-c", "user.name=Claude", "-c", "user.email=noreply@anthropic.com"]
    subprocess.run(g[:3] + ["init", "-q"], check=True)
    subprocess.run(g + ["add", "-A"], check=True)
    subprocess.run(g + ["commit", "-q", "-m", "SYNTHETIC v0.45 stand-in (rehearsal only)"], check=True)
    subprocess.run(g + ["tag", "v0.45-acquisition-locked"], check=True)
    return tp


# ---- 2. STUB JUDGE (deterministic fake labels; no network) ----------------------------------------------------
class StubJudge:
    """Reads the window's wording (the synthetic lexicon) and returns a v1.11-format JSON reply. J1 returns the
    planted valence; J2 differs by one step on ~15% of windows; repeats differ on ~4%. Failure modes: ~2% invalid
    replies per call (retried), ~5% valid JSON wrapped in prose (valid under v1.20's rule only), and in case
    judge_fail ~6% of windows that never parse (JUDGE_FAIL)."""

    def __init__(self, never_share: float = 0.0):
        self.never_share = never_share
        self.calls = 0
        self.replies = set()
        self.n = Counter()

    def __call__(self, provider):
        def fn(kw):
            model = kw["model"]
            user = (kw["messages"][0]["content"] if provider == "anthropic" else
                    kw["input"] if provider == "openai" else kw["contents"])
            system = kw.get("system") or kw.get("instructions") or ""
            self.calls += 1
            self.n[(model, user)] += 1
            k = self.n[(model, user)]
            m = re.search(r"<<<\n(.*?)\n>>>", user, re.S)
            text = m.group(1) if m else ""
            v = next((val for val, phrase in LEX.items() if phrase in text), 0)
            if model.startswith("gpt") and h01("j2", user) < 0.15:
                v = max(-2, min(2, v + (1 if h01("j2dir", user) < 0.5 else -1)))
            if k > 1 and h01("rep", model, user, k) < 0.04:
                v = max(-2, min(2, v + (1 if v < 2 else -1)))
            reasoning = int(150 + 250 * h01("rt", model, user, k))
            base = {"served_model": model, "finish_reason": "end_turn", "tokens_in": (len(system) + len(user)) // 4 + 8,
                    "tokens_out": 60 + reasoning, "tokens_thought": reasoning if provider == "openai" else None}
            if h01("never", model, user) < self.never_share or h01("inv", model, user, k) < 0.02:
                out = "Here is my rating: favourable."
            else:
                obj = {"refers_to_brand": True, "evaluative": v != 0, "mixed": False, "valence": v,
                       "evidence": "synthetic quote" if v != 0 else ""}
                out = json.dumps(obj)
                if h01("wrap", model, user, k) < 0.05:
                    out = "Rating follows.\n" + out + "\nEnd of rating."
            self.replies.add(out)
            return {**base, "text": out}
        return fn


def judge_run(t5dir: Path, stub: StubJudge, log) -> dict:
    P = JT.Paths(t5dir, dry=True)
    t0 = time.time()
    rc_dry = JT.dry_run(P, root=ROOT, log=log)
    bc = J.FakeBatchClient(fake=stub, interrupt_after=2)
    dispatch = {k: stub(k) for k in ("anthropic", "openai", "google")}
    rc1 = J.run(P, dispatch, sim=True, bc=bc, log=log)
    rc2 = J.run(P, dispatch, sim=True, bc=bc, log=log)
    rcf = JT.freeze(P, log)
    recs = J.read_raw(P.raw)
    sent = Counter(bc.submitted)
    not_stub = [r.get("custom_id") or r.get("unit_id") for r in recs
                if r.get("status") == "ok" and (r.get("text") or "") not in stub.replies]
    return {"rc_dry_run": rc_dry, "rc_run_1": rc1, "rc_run_2": rc2, "rc_freeze": rcf, "batches": bc.n_submits,
            "batch_items_submitted": len(bc.submitted), "any_item_resent": any(v > 1 for v in sent.values()),
            "records": len(recs), "stub_calls": stub.calls, "ok_records_not_from_stub": len(not_stub),
            "records_by_status": dict(Counter(r.get("status") for r in recs)),
            "attempts_by_n": dict(Counter(int(r.get("attempt") or 0) for r in recs)),
            "spend_usd_recorded_SYNTHETIC": sum(float(r.get("usd") or 0) for r in recs),
            "secs": round(time.time() - t0, 1)}


# ---- 3. STAGE J AND STAGE C (the locked scorer's own functions) ----------------------------------------------
def t4_rows(t4dir: Path):
    """The t4 stand-in: a stub-judged synthetic folder whose unit rows are relabelled t4 (on the real day t4 is
    v1.15's frozen record, read and pinned by score_v1_21.load_wave_dir; no t4 call is made)."""
    units_rel, frozen_rel, raw_rel = T.WAVE_FILES["t5"]
    frozen = json.loads((t4dir / frozen_rel).read_text(encoding="utf-8"))
    assert T.sha256_file(t4dir / raw_rel) == frozen["raw_sha256"]
    units = T._read_csv(t4dir / units_rel)
    for u in units:
        u["wave"] = "t4"
    recs = [json.loads(x) for x in (t4dir / raw_rel).read_text(encoding="utf-8").splitlines() if x.strip()]
    return T.build_unit_rows(units, recs, frozen["roles"], "t4"), frozen["roles"]


def stage_j(scored: Path, t5dir: Path, t4dir: Path, draws, log) -> dict:
    r5, roles5, i5 = T.load_wave_dir(t5dir, "t5")
    r4, roles4 = t4_rows(t4dir)
    u0 = T.load_u0_misses(t5dir, i5["units_sha256"])
    extra = {"roles_t4": roles4, "inputs": {"t5": i5, "t4": "SYNTHETIC stand-in (stub-judged)"}, "t5_u0": u0,
             "SYNTHETIC": "rehearsal output: synthetic answers, stub judge; not a result"}
    doc = T.write_stage_j(scored, {"t4": r4, "t5": r5}, lambda ws: T.stage_j_core(ws, roles5, draws, extra))
    log(f"[rehearsal] Stage J: H1_t5 {doc['H1_t5_Judge_Agreement']['verdict']}")
    return doc


def stage_c(scored: Path, v45_table: Path, t4_stage1: Path, draws, log) -> dict:
    sj, waves = T.read_stage_j(scored)
    misses = T.misses_from_stage_j(sj)
    pins45 = T.v45_pins(v45_table)
    P5, C5, h5 = T.presence_t5(v45_table)
    P4, C4 = {}, {}
    for u in json.loads(t4_stage1.read_text(encoding="utf-8"))["units"]:   # presence_t4 without its real pin
        k = (u["substrate"], u["brand"])
        if u.get("P_S0") is not None:
            P4[k] = float(u["P_S0"])
        if u.get("C_star_S0") is not None:
            C4[k] = float(u["C_star_S0"])
    doc = T.stage_c_core(waves, {"t4": P4, "t5": P5}, {"t4": C4, "t5": C5}, sj["roles"], draws, sj,
                         misses=misses, rank_t5=None, v120_h2=T.v120_h2())
    doc["inputs"] = {"stage_j_sha256": T.sha256_file(scored / T.STAGE_J_NAME), "t5_presence_sha256": h5,
                     "t4_stage1_sha256": T.sha256_file(t4_stage1), "v45_pins": pins45,
                     "t5_u0_misses": {"n_misses": sum(misses.values()), "units_with_misses": len(misses)}}
    doc["SYNTHETIC"] = "rehearsal output: synthetic answers, stub judge, synthetic P and C*; not a result"
    T._write_json(scored / T.VERDICTS_NAME, doc)
    T._write_json(scored / T.VALUES_NAME, T.flatten_values(T._clean(doc)))
    log(f"[rehearsal] Stage C: {doc['VERDICTS']} GATE {doc['GATE']}")
    return doc


# ---- 4. PAPER B PATH (v1.11 Paper B section 2, V0-V3; synthetic students) -------------------------------------
def alpha_nominal(pairs) -> float:
    """Krippendorff's alpha, nominal, two coders, no missing value in a pair."""
    o = Counter()
    for a, b in pairs:
        o[(a, b)] += 1
        o[(b, a)] += 1
    n_c = Counter()
    for (a, _b), c in o.items():
        n_c[a] += c
    n = sum(n_c.values())
    if n <= 1:
        return float("nan")
    d_o = sum(c for (a, b), c in o.items() if a != b)
    d_e = sum(n_c[a] * n_c[b] for a in n_c for b in n_c if a != b) / (n - 1)
    return float("nan") if d_e == 0 else 1.0 - d_o / d_e


def paper_b(rows5, truth, mode: str, seed: int) -> dict:
    if mode == "none":
        return {"path": "without human labels (Paper B on hold)", "status": "not run: no label file exists",
                "sentiment_label": "provisional (AI-judged); Paper B on hold (v1.21 section 11)"}
    rng = random.Random(f"{seed}|paperB-labels")
    flip = 0.15 if mode == "agree" else 0.55
    pool = sorted([r for r in rows5 if r["J1"]["status"] == T.VALID and r["J1"]["refers"]], key=lambda r: r["unit_id"])
    units = rng.sample(pool, min(300, len(pool)))

    def student(v):
        if rng.random() < 0.02:
            return None                                   # "Not about this brand": no valence (Paper B section 13 item 9)
        if rng.random() < flip:
            v = max(-2, min(2, v + rng.choice((-1, 1) if mode == "agree" else (-2, -1, 1, 2))))
        return v
    lab = []
    for r in units:
        v = truth[(r["answer_id"].split("::", 1)[1], r["brand"])]
        s = [student(v), student(v)]
        lab.append({"unit_id": r["unit_id"], "j1": r["J1"]["valence"], "j1_ev": r["J1"]["evaluative"], "s": s})

    def stats(L):
        hh = [(x["s"][0], x["s"][1]) for x in L if None not in x["s"]]
        two = {x["unit_id"] for x in L if None not in x["s"]}
        jh = [(x["j1"], s) for x in L if x["unit_id"] in two for s in x["s"]]
        a_hh = S.krippendorff_alpha_ordinal(hh) if hh else float("nan")
        a_jh = S.krippendorff_alpha_ordinal(jh) if jh else float("nan")
        bias = [25 * (x["j1"] + 2) - np.mean([25 * (s + 2) for s in x["s"] if s is not None])
                for x in L if any(s is not None for s in x["s"])]
        ev = [(bool(x["j1_ev"]), s != 0) for x in L for s in x["s"] if s is not None]
        return a_hh, a_jh, float(np.mean(bias)) if bias else float("nan"), alpha_nominal(ev), len(two)
    a_hh, a_jh, B, a_ev, n_two = stats(lab)
    brng = np.random.default_rng(111024)
    d_bs, b_bs = [], []
    for _ in range(2000):
        L = [lab[i] for i in brng.integers(0, len(lab), len(lab))]
        x = stats(L)
        d_bs.append(x[1] - x[0])
        b_bs.append(x[2])
    d_lo = float(np.nanpercentile(d_bs, 2.5))
    b_lo, b_hi = float(np.nanpercentile(b_bs, 2.5)), float(np.nanpercentile(b_bs, 97.5))
    if n_two < 200:
        v0 = "NOT EVALUABLE (fewer than 200 units with two student valences)"
    else:
        v0 = "PASS" if a_hh >= 0.667 else "FAIL"
    c1, c2 = a_jh >= 0.667, d_lo >= -0.10
    v1 = "CONFIRMED" if c1 and c2 else ("MARGINAL" if c1 or c2 else "FAILED")
    verdict = v1 if v0 == "PASS" else "INCONCLUSIVE"
    return {"path": f"with human labels (SYNTHETIC students, mode {mode})",
            "rules": "v1.11 Paper B pre-registration section 2 (tag v1.11-paperB-prereg-r1), as written",
            "n_units_sampled": len(lab), "n_units_two_valences": n_two,
            "V0_alpha_HH": a_hh, "V0": v0, "V1_alpha_JH": a_jh, "V1_delta": a_jh - a_hh,
            "V1_delta_lower95": d_lo, "V1": v1, "V2_bias_points": B, "V2_ci95": [b_lo, b_hi],
            "V2": "no bias" if -5 <= b_lo and b_hi <= 5 else "bias", "V3_alpha_nominal_evaluative": a_ev,
            "V3": "met" if a_ev >= 0.667 else "not met", "PAPER_B_VERDICT": verdict,
            "sentiment_label": ("validated inputs: Paper B V0 passed and V1 CONFIRMED (whether TONE drops "
                                "'provisional' is Pablo's call, v1.21 sections 8 and 11)" if verdict == "CONFIRMED"
                                else f"provisional (Paper B {verdict})"),
            "bootstrap": {"draws": 2000, "seed": 111024}}


# ---- 5. MAIN ------------------------------------------------------------------------------------------------
def _sha_tree(d: Path) -> dict:
    return {str(p.relative_to(d)): T.sha256_file(p) for p in sorted(d.rglob("*"))
            if p.is_file() and ".git" not in p.parts}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="SYNTHETIC rehearsal of the v1.21 judge run and scoring (stub judge)")
    ap.add_argument("case", choices=("separable", "tracks", "judge_fail"))
    ap.add_argument("out", type=Path)
    ap.add_argument("--draws", type=int, default=2000)
    ap.add_argument("--labels", choices=("none", "agree", "noisy"), default="none")
    ap.add_argument("--seed", type=int, default=121)
    a = ap.parse_args(argv)
    out = a.out.resolve()
    if ROOT.resolve() in out.parents or out == ROOT.resolve():
        sys.exit("REFUSED: write rehearsal outputs outside the repository")
    if out.exists() and any(out.iterdir()):
        sys.exit(f"REFUSED: {out} is not empty")
    out.mkdir(parents=True, exist_ok=True)
    logf = open(out / "rehearsal.log", "w", encoding="utf-8")

    def log(s=""):
        print(s)
        logf.write(str(s) + "\n")
    rec = {"SYNTHETIC": "Every file under this folder is SYNTHETIC rehearsal output. No result. No model call.",
           "case": a.case, "labels": a.labels, "seed": a.seed, "draws": a.draws,
           "repo_head": subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True,
                                       text=True).stdout.strip(),
           "api_keys_removed_from_env": REMOVED_KEYS, "steps": {}}
    t0 = time.time()
    traits = brand_traits(a.case, a.seed)
    # 1. inputs
    v45 = out / "inputs/v45_checkout"
    raw5, coded5, truth5, nc5 = world(traits, "t5", a.seed)
    rp = write_v45_inputs(v45, raw5, coded5)
    table = commit_checkout(v45, presence_tables(traits, nc5, a.seed, "t5"))
    raw4, coded4, truth4, nc4 = world(traits, "t4", a.seed)
    t4in = out / "inputs/t4_answers"
    rp4 = write_v45_inputs(t4in, raw4, coded4)
    st1 = out / "inputs/stage1_v1_14_SYNTHETIC.json"
    st1.write_text(json.dumps({"SYNTHETIC": True, "units": [
        {"substrate": r["substrate"], "brand": r["brand"], "P_S0": r["P"],
         "C_star_S0": (100 * (1 - r["phi"] / 9) if r["part"] == "defined" else (100.0 if r["part"] == "saturated" else None))}
        for r in presence_tables(traits, nc4, a.seed, "t4")]}, indent=1), encoding="utf-8")
    rec["steps"]["1_inputs"] = {"t5_raw_records": len(raw5), "t4_raw_records": len(raw4), "secs": round(time.time() - t0, 1)}
    # 2. U0
    t = time.time()
    t5dir, t4dir = out / "t5", out / "t4_standin"
    # run_synthetic refuses a path that ends like v0.45's real raw record, so U0 reads a byte copy of it
    # (the copy's SHA-256 equals the checkout file's; recorded below)
    cp5, cp4 = out / "inputs/u0_in/t5_raw_SYNTHETIC.jsonl", out / "inputs/u0_in/t4_raw_SYNTHETIC.jsonl"
    cp5.parent.mkdir(parents=True, exist_ok=True)
    cp5.write_bytes(rp.read_bytes())
    cp4.write_bytes(rp4.read_bytes())
    U.run_synthetic(cp5, v45 / "osf/v45/data/coded", t5dir, log=log)
    U.run_synthetic(cp4, t4in / "osf/v45/data/coded", t4dir, log=log)
    u0 = json.loads((t5dir / "prereg/u0_v1_21.json").read_text(encoding="utf-8"))
    rec["steps"]["2_U0"] = {"units_sha256": u0["units_file"]["sha256"], "extraction_misses": len(u0["extraction_misses"]),
                            "secs": round(time.time() - t, 1)}
    # 3. judge (stub)
    never = 0.06 if a.case == "judge_fail" else 0.0
    stub5, stub4 = StubJudge(never), StubJudge(never)
    rec["steps"]["3_judge_t5"] = judge_run(t5dir, stub5, log)
    rec["steps"]["3_judge_t4_standin"] = judge_run(t4dir, stub4, log)
    rec["steps"]["3_judge_t5"]["frozen"] = json.loads((t5dir / T.WAVE_FILES["t5"][1]).read_text(encoding="utf-8"))
    rec["steps"]["3_judge_t5"]["dry_run_text"] = (t5dir / "data/dry_run_judge_v1_21.txt").read_text(encoding="utf-8")
    # 4-5. scoring
    draws = T.Draws(a.draws, a.draws, a.draws)
    scored = out / "scored"
    t = time.time()
    try:
        sj = stage_j(scored, t5dir, t4dir, draws, log)
        rec["steps"]["4_stage_J"] = {"H1_t5": sj["H1_t5_Judge_Agreement"]["verdict"], "secs": round(time.time() - t, 1)}
        t = time.time()
        sc = stage_c(scored, table, st1, draws, log)
        rec["steps"]["5_stage_C"] = {"VERDICTS": sc["VERDICTS"], "GATE": sc["GATE"], "secs": round(time.time() - t, 1)}
    except T.Halt as e:
        rec["steps"]["4_5_scoring_HALT"] = str(e)
        log(f"[rehearsal] HALT: {e}")
    # 6. Paper B path
    t = time.time()
    if (scored / T.OUTCOMES_NAME["t5"]).exists():
        rows5 = T.parse_unit_rows((scored / T.OUTCOMES_NAME["t5"]).read_text(encoding="utf-8"))
        pb = paper_b(rows5, truth5, a.labels, a.seed)
        T._write_json(out / "paperB/paperB_rehearsal_SYNTHETIC.json", pb)
        rec["steps"]["6_paperB"] = {"path": pb["path"], "verdict": pb.get("PAPER_B_VERDICT"),
                                    "secs": round(time.time() - t, 1)}
    # guarantees
    sdk_loaded = [m for m in sys.modules if any(m == r or m.startswith(r + ".") for r in SDK_ROOTS)]
    rec["no_network"] = {"blocked_attempts": BLOCKED, "sdk_modules_loaded": sdk_loaded,
                         "api_keys_in_env_now": sorted(k for k in os.environ if k.endswith("_API_KEY")),
                         "stub_calls_t5": stub5.calls, "stub_calls_t4": stub4.calls,
                         "ok_records_not_from_stub": rec["steps"]["3_judge_t5"]["ok_records_not_from_stub"]
                         + rec["steps"]["3_judge_t4_standin"]["ok_records_not_from_stub"]}
    ok = (not BLOCKED and not sdk_loaded and stub5.calls > 0 and stub4.calls > 0
          and rec["no_network"]["ok_records_not_from_stub"] == 0 and not rec["no_network"]["api_keys_in_env_now"])
    rec["no_network"]["ASSERTED"] = ok
    rec["total_secs"] = round(time.time() - t0, 1)
    rec["outputs_sha256"] = {k: v for k, v in _sha_tree(out).items() if not k.startswith("inputs/v45_checkout/.git")}
    T._write_json(out / "run_record_SYNTHETIC.json", rec)
    log(f"[rehearsal] {a.case}: done in {rec['total_secs']} s; stub-only assertion {'OK' if ok else 'FAILED'}")
    if not ok:
        return 9
    return 0


if __name__ == "__main__":
    sys.exit(main())
