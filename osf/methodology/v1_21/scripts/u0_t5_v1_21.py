#!/usr/bin/env python3
"""
u0_t5_v1_21.py - AIAS v1.21: U0 on t5 (the t5 unit build; PRE_REGISTRATION_v1_21.md section 4.2, section 13 step 4).

STATUS: written after the lock (2026-11-24) as a NEW file; it changes no locked file. It implements the step the
locked text names but whose code the lock did not include: U0 "runs after v0.45-acquisition-locked and v0.45's coding,
before any judge call, and fixes the unit table's SHA-256" (section 4.2). It writes, into the t5 folder given to
Stage J (default osf/methodology/v1_21), exactly the two files the locked scorer reads:
  prereg/units_v1_21.csv   U0 unit table, v1.11's unit format (score_v1_11.UNIT_COLS)
  prereg/u0_v1_21.json     U0's record, v1.15's u0_v1_15.json format: per-set mentions, windows and misses, the unit
                           table's SHA-256 under units_file, and the list extraction_misses ([] when there is none)
(score_v1_21.WAVE_FILES["t5"][0], score_v1_21.U0_T5_REL, score_v1_21.load_u0_misses).

The rules are NOT re-implemented. They are v1.15's U0 on t4 (osf/methodology/v1_15/scripts/score_v1_15.py at tag
v1.15-prereg-r1: t4_answers, certified_named_t4, build_units_t4, write_u0), which apply v1.11's F rules with v1.11's
own functions (scripts/score_v1_11.py, imported; byte-identical to tag v1.11-prereg-r1), with exactly the t5
differences the locked v1.21 text states:
  * wave t5, set "F t5 <category>" (section 4.2; the form score_v1_21.load_u0_misses parses);
  * input: v0.45's raw record osf/v45/data/t5_raw.jsonl READ AT TAG v0.45-acquisition-locked (section 4.1), and
    v0.45's coded Phase B tables osf/v45/data/coded/{v19..v23}_phase_b.csv (the certified mention record, v0.42's
    coder format) at the commit that holds v0.45's coding (section 4.1: "Mention record: v0.45's coded Phase B tables");
  * v0.45's analysis-set and model-drop rules = v0.42's functions as v1.15 section 2 applies them at t4 (section 4.1):
    v0.42's is_answered / dedupe_calls / served_ok / in_design copied verbatim (tests check the source text at tag
    v0.42-prereg-r1) and v1.15's drop_rule_s0 / certified_named_t4 copied verbatim (tests check the text at tag
    v1.15-prereg-r1);
  * NO window cap at t5: every window is judged (section 4.2; section 16 decision 5);
  * J2 judges every t5 window (v1.11's F rule); self-consistency = v1.11's 5% sample within block
    (score_v1_11.stratified_sample, seed 111003's rule) with the new seed 121003; unit order seed 121000 (section 6).
v1.15's t4 U0 is reproducible with the same functions and v1.15's settings (--parity-t4: cap 36 with seed 111001,
self-consistency seed 111003); the test of that reproduction compares the unit table's SHA-256 with v1.15's record.

DEPENDENCE ON v0.42's CODER. Which brands an answer names is taken ONLY from the coded Phase B tables (`mentioned`),
written by v0.42's certified coder (osf/v42/scripts/code_t4_v0_42.py, mentions_nonv23 / code_v23_phase_b, run by
osf/v45/scripts/code_t5_v0_45.py --code). A brand the coder misses (known issue, Nov 24: names written with a curly
apostrophe, e.g. "Paula's Choice", "L'Oreal Paris" typed with U+2019) is not in the certified record, so U0 builds no
window for it AND does not count it as an extraction miss; n_named (H6_t5) does not count it either. v1.11's window
matcher (score_v1_11.fold) maps U+2019 to "'", so once the coder records such a mention, U0 finds its window. A
coder fix therefore needs no change here: re-code, commit the new tables, and run U0 on the new coded ref (before any
judge call). `--check-coded U0JSON CHECKOUT` compares the coded tables U0 read with those committed in a v0.45 checkout (the
tables Stage C pins, section 9), so a re-coding after U0 is detected.

Modes (repository root; PYTHONDONTWRITEBYTECODE=1 python3 osf/methodology/v1_21/scripts/u0_t5_v1_21.py ...)
  --build --coded-ref C [--t5-dir D]   the real U0 (refuses unless tags v1.21-prereg-r1 and v0.45-acquisition-locked
                                       exist, the coded tables exist at C, D holds no U0 output and no judge record)
  --synthetic RAW CODED_DIR OUT        the same build on synthetic files (tests and dry runs; refuses real paths)
  --parity-t4                          rebuilds v1.15's t4 unit table in memory from the refs in u0_v1_15.json and
                                       compares SHA-256 (writes nothing)
  --check-coded U0JSON CHECKOUT        U0's coded-table blobs vs the blobs committed at a v0.45 checkout's HEAD
No network, no model call, no judge call, no valence, no P, C* or R.
Tests: osf/methodology/v1_21/u0_tests/test_u0_t5_v1_21.py (outside tests/, which the lock manifest globs, so that
score_v1_21.py --lock-manifest still prints the locked manifest).
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional, Tuple

HERE = Path(__file__).resolve().parent
V121 = HERE.parent                                  # osf/methodology/v1_21
ROOT = V121.parents[2]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))
import score_v1_11 as S  # noqa: E402  (byte-identical to v1.11-prereg-r1:scripts/score_v1_11.py; pinned below)

V = S.V

PHASE_ID = "v1.21"
PREREG_TAG = "v1.21-prereg-r1"
UNITS_NAME, U0_NAME = "units_v1_21.csv", "u0_v1_21.json"   # score_v1_21.WAVE_FILES["t5"][0], U0_T5_REL
JUDGE_FILES = ("outputs/judge_outputs_frozen_v1_21.json", "data/judge_raw_v1_21.jsonl")   # score_v1_21.WAVE_FILES
# Code pins: the same SHA-256 the locked scorer pins (score_v1_21.CODE_PINS; tested equal).
CODE_PINS = {
    "scripts/score_v1_10.py": "651cb8c240e914e2a82f9b31aa5e46eb5d9d61dbb7a8b4d7072b91d2997975a5",
    "scripts/score_v1_11.py": "9cea3b59697acd713c8a432cb54dbf92949bc51a58cac1c96185a54fc4745d1d",
}

# v0.45 (t5): raw record at the acquisition tag, coded Phase B tables at the coding commit (section 4.1)
V045_RAW_TAG = "v0.45-acquisition-locked"
V045_RAW_PATH = "osf/v45/data/t5_raw.jsonl"
V045_CODED = "osf/v45/data/coded/{sub}_phase_b.csv"
# v0.42 (t4), for --parity-t4 only: v1.15's refs and settings, as recorded in u0_v1_15.json
V042_RAW_PATH = "osf/v42/data/t4_raw.jsonl"
V042_CODED = "osf/v42/data/coded/{sub}_phase_b.csv"
V115_TAG, V115_U0 = "v1.15-prereg-r1", "osf/methodology/v1_15/prereg/u0_v1_15.json"
V042_PRELOCK_COMMIT = "v0.42-prereg-r1"
V042_FUNCS = {"osf/v42/scripts/code_t4_v0_42.py": ["is_answered", "dedupe_calls"],
              "osf/v42/scripts/score_v0_42.py": ["served_ok", "in_design"]}
V115_SCORER = "osf/methodology/v1_15/scripts/score_v1_15.py"
V115_FUNCS = ["drop_rule_s0", "certified_named_t4"]       # copied verbatim from v1.15 (tested)

SUB_MAP = {"v19": "v0.19", "v20": "v0.20", "v21": "v0.21", "v22": "v0.22", "v23": "v0.23"}
N3 = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-argon"]   # section 4.1 (v0.45 section 4.2)
PANEL = "N3"
EXPECTED_S0_PER_MODEL = 30 * 3 + 112                 # score_v0_42.EXPECTED_PER_MODEL_COND["S0"] (v0.45 section 5.4)
DROP_SHARE = 0.90                                    # score_v0_42.DROP_SHARE
EXPECTED_ANSWERS_PER_SUB = 3 * 6 * 3                 # N3 x 6 category questions x 3 runs = 54 (section 4.1)
DENON = ("v0.19", "Denon")

# Per-wave settings. t5: section 4.2 (no cap; J2 on every window; 5% self-consistency) and section 6 (seeds).
# t4: v1.15's U0 as run (u0_v1_15.json "seeds"), used only to reproduce it (--parity-t4).
WAVE_SETTINGS = {
    "t5": {"cap": None, "selfcon_seed": 121003, "unit_order_seed": 121000},
    "t4": {"cap": S.K_CAP_PER_BRAND, "cap_seed": S.SEEDS["window_cap"], "selfcon_seed": S.SEEDS["selfcon"],
           "unit_order_seed": S.SEEDS["unit_order"]},
}


class Halt(S.Halt):
    pass


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


# ----------------------------------------------------------------------------------------------- v0.42 rules
# Copied verbatim from tag v0.42-prereg-r1, as v1.15 copies them (test_v042_functions_verbatim checks the text).
MODELS = N3
CONDS = ["S0", "S1"]
RUNS = [1, 2, 3]
PHASE_A_DESIGN = {("S0", 1)}                       # r2: Phase A in S0, run 1 only


def is_answered(rec):
    return (rec.get("status") == "ok") and bool((rec.get("text") or "").strip()) and not rec.get("error")


def dedupe_calls(records):
    """One record per call_id: the LAST answered attempt if any, else the last attempt (the raw file is
    append-only and a re-run pass may add further lines for a call)."""
    best = {}
    for r in records:
        cid = r["call_id"]
        if cid not in best or is_answered(r) or not is_answered(best[cid]):
            best[cid] = r
    return list(best.values())


def served_ok(requested, served):
    s = (served or "").strip().removeprefix("models/")
    return s == requested or re.fullmatch(re.escape(requested) + r"-(\d{4}-\d{2}-\d{2}|\d{8})", s) is not None


def in_design(rec):
    """r2 design: N3 models; Phase B in S0/S1, runs 1-3; Phase A in S0, run 1 (N15)."""
    if rec.get("model_requested") not in MODELS or rec.get("condition") not in CONDS:
        return False
    if rec.get("phase") == "B":
        return rec.get("run") in RUNS
    if rec.get("phase") == "A":
        return (rec.get("condition"), rec.get("run")) in PHASE_A_DESIGN
    return False


# ----------------------------------------------------------------------------------------------- v1.15's U0 rules
# drop_rule_s0 and certified_named_t4 are copied verbatim from tag v1.15-prereg-r1 (test_v115_functions_verbatim);
# certified_named_t4 is wave-neutral (it reads only call_id, condition, brand, mentioned), so t5 uses it unchanged.
def drop_rule_s0(records) -> dict:
    """v0.42's analysis set for S0 (score_v0_42.manipulation_checks, S0 rows): calls outside the design and
    answered calls with a served-ID mismatch are excluded; a model whose answered S0 calls (Phase A + B) are below
    90% of its 202 expected is dropped from S0. Returns the excluded call_ids and the dropped models."""
    calls = dedupe_calls(records)
    excluded = {r["call_id"] for r in calls if not in_design(r)}
    calls = [r for r in calls if in_design(r)]
    mism = []
    for r in calls:
        if is_answered(r) and r.get("served_model") and not served_ok(r["model_requested"], r["served_model"]):
            excluded.add(r["call_id"])
            mism.append(r["call_id"])
    answered = Counter(r["model_requested"] for r in calls if r["condition"] == "S0" and is_answered(r)
                       and r["call_id"] not in excluded)
    share = {m: answered.get(m, 0) / EXPECTED_S0_PER_MODEL for m in N3}
    dropped = sorted(m for m in N3 if share[m] < DROP_SHARE)
    return {"calls": calls, "excluded": excluded, "served_mismatch": mism, "answered_S0": dict(answered),
            "share_S0": share, "dropped_S0": dropped}


def certified_named_t4(coded_rows: List[dict], answers: List[dict], unit: dict) -> Tuple[Dict[str, set], dict]:
    """The certified mention record (v1.11 section 4.1, F): v0.42's coded Phase B table (one row per answered
    call x registry brand, `mentioned` 0/1, written by the substrates' certified t1 functions)."""
    by_call = {a["call_id"]: a["answer_id"] for a in answers}
    known = set(unit.values())
    out: Dict[str, set] = {a["answer_id"]: set() for a in answers}
    rows_for: Counter = Counter()
    other = 0
    for r in coded_rows:
        if r.get("condition") != "S0":
            continue
        aid = by_call.get(r["call_id"])
        if aid is None:
            other += 1                                      # dropped / excluded calls, or Phase B S0 not judged
            continue
        rows_for[aid] += 1
        if r["brand"] not in known:
            raise Halt(f"coded record names a brand outside the registry: {r['brand']}")
        if str(r["mentioned"]).strip() == "1":
            out[aid].add(r["brand"])
    missing = [aid for aid in out if rows_for[aid] != len(known)]
    if missing:
        raise Halt(f"{len(missing)} judged answers lack a complete coded row set (e.g. {missing[0]})")
    return out, {"coded_rows_not_judged": other}


certified_named = certified_named_t4     # the name used below (the function is the same object)


# ----------------------------------------------------------------------------------------------- U0 (any wave)
def wave_answers(records: List[dict], wave: str) -> Tuple[Dict[str, List[dict]], dict]:
    """The judged answer set (section 4.1): S0 category (Phase B) answers of N3, after v0.42's analysis-set rules.
    v1.15's t4_answers with the wave as a parameter (set "F <wave> <category>").
    -> ({substrate: [answer dicts in v1.10's format + question]}, drop-rule record)."""
    dr = drop_rule_s0(records)
    out: Dict[str, List[dict]] = defaultdict(list)
    for r in dr["calls"]:
        if r["phase"] != "B" or r["condition"] != "S0" or r["call_id"] in dr["excluded"]:
            continue
        if r["model_requested"] in dr["dropped_S0"] or not is_answered(r):
            continue
        sub = SUB_MAP[r["substrate"]]
        spec = {"set": f"F {wave} {sub}", "panel": PANEL, "wave": wave, "category": sub}
        a = V._answer(spec, r["model_requested"], r["frame_id"] or r["probe_id"], int(r["run"]), r["text"])
        a["answer_id"] = f"{spec['set']}::{r['call_id']}"
        a["call_id"], a["question"] = r["call_id"], r["prompt"]
        if not a["question"]:
            raise Halt(f"no question text for {r['call_id']}")
        out[sub].append(a)
    rec = {k: v for k, v in dr.items() if k != "calls" and k != "excluded"}
    rec["excluded_calls"] = len(dr["excluded"])
    return dict(out), rec


def build_units(answers_by_sub: Dict[str, List[dict]], coded_by_sub: Dict[str, List[dict]], ctx, wave: str = "t5",
                log=print) -> dict:
    """U0 (v1.11 section 4.1, F rules, unchanged; v1.15's build_units_t4 with the wave's settings): one mention
    window per (answer, certified brand), matching on the whole answer, cap 1,500 characters; extraction misses
    counted (> 5% of a set's mentions halts); t5: no window cap (section 4.2), t4: v1.15's 36 per brand x set x wave
    (seed 111001); J2 on every judged unit; self-consistency 5% within block (t5 seed 121003; t4 seed 111003)."""
    cfg = WAVE_SETTINGS[wave]
    units, misses, per_set = [], [], {}
    for sub in V.OMNI:
        answers = answers_by_sub.get(sub, [])
        reg, unit, _n = V.load_registry(ctx, *V.OMNI_REG[sub])
        canon_of = {u: c for c, u in unit.items()}
        named, crec = certified_named(coded_by_sub.get(sub, []), answers, unit)
        aliases = {u: [canon_of[u], *reg[canon_of[u]]] for u in canon_of}
        pats = {u: S.alias_pattern(al) for u, al in aliases.items()}
        others = {u: S.other_pattern(pats[u], [x for o, al in aliases.items() if o != u for x in al]) for u in aliases}
        spec = {"set": f"F {wave} {sub}", "block": "F", "panel": PANEL, "wave": wave, "category": sub}
        mentions = windows = 0
        for a in answers:
            A = S.AnswerText(a["text"])
            for b in sorted(named[a["answer_id"]]):
                mentions += 1
                w = S.build_window(a["text"], aliases[b], pat=pats[b], other=others[b], prepared=A, other_given=True)
                if w is None:
                    misses.append({"set": spec["set"], "answer_id": a["answer_id"], "brand": b})
                    continue
                windows += 1
                units.append(S._unit(spec, a, b, canon_of[b], "mention", w, len(w) >= S.WINDOW_CHAR_CAP,
                                     S.is_bare(w, pats[b])))
        per_set[spec["set"]] = {"answers_with_text": len(answers), "expected_answers": EXPECTED_ANSWERS_PER_SUB,
                                "mentions": mentions, "windows": windows, "misses": mentions - windows,
                                "miss_share": (mentions - windows) / mentions if mentions else 0.0, **crec}
    over = {s: r["miss_share"] for s, r in per_set.items() if r["miss_share"] > S.EXTRACTION_MISS_HALT_SHARE}
    if over:
        raise Halt(f"extraction misses above 5% of a set's mentions: {over}")
    if cfg["cap"] is None:                                  # t5: every window is judged (section 4.2)
        kept = {u["unit_id"] for u in units}
    else:
        kept = {u["unit_id"] for u in S.cap_windows(units, k=cfg["cap"], seed=cfg["cap_seed"])}
    for u in units:
        u["judged"] = u["unit_id"] in kept
    judged = [u for u in units if u["judged"]]
    sc = set(S.stratified_sample(judged, S.SELFCON_SHARE, lambda u: (u["block"],), cfg["selfcon_seed"]))
    for u in units:
        u["j2"] = u["judged"]
        u["selfcon"] = u["unit_id"] in sc
        u["human"] = False
    for s, r in per_set.items():
        us = [u for u in units if u["set"] == s]
        r.update(units_judged=sum(u["judged"] for u in us), capped_out=sum(not u["judged"] for u in us),
                 bare=sum(u["bare"] for u in us if u["judged"]), at_window_cap=sum(u["cut"] for u in us if u["judged"]))
    log(f"[{PHASE_ID}] U0 {wave}: {len(units)} windows, {len(judged)} judged, {len(misses)} misses, "
        f"self-consistency {len(sc)}")
    return {"units": sorted(units, key=lambda u: u["unit_id"]), "misses": misses, "per_set": per_set}


def u0_doc(res: dict, drop: dict, read: List[dict], wave: str = "t5", refs: Optional[dict] = None) -> Tuple[bytes, dict]:
    """(unit table bytes, U0 record) in v1.15's u0 format (keys of u0_v1_15.json), for the wave."""
    cfg = WAVE_SETTINGS[wave]
    ub = S.units_csv_bytes(res["units"])
    judged = [u for u in res["units"] if u["judged"]]
    doc = {"phase": PHASE_ID, "kind": f"U0 on {wave} (no model call, no valence, no P, C* or R)", "created_utc": _now(),
           "prereg_tag": PREREG_TAG, "refs": refs or {}, "inputs_read": read, "drop_rule_S0": drop,
           "scorer_sha256": V.sha256(Path(__file__)), "builder": "osf/methodology/v1_21/scripts/u0_t5_v1_21.py",
           "units_file": {"path": UNITS_NAME, "sha256": V.sha256_bytes(ub), "rows": len(res["units"])},
           "units": {"windows": len(res["units"]), "judged": len(judged), "capped_out": len(res["units"]) - len(judged),
                     "denon_judged": sum(1 for u in judged if (u["category"], u["brand"]) == DENON)},
           "samples": {"J2_total": sum(u["j2"] for u in judged), "selfcon": sum(u["selfcon"] for u in judged)},
           "calls_planned": {"J1": len(judged) + sum(u["selfcon"] for u in judged),
                             "J2": len(judged) + sum(u["selfcon"] for u in judged)},
           "tokens": S.token_summary(res["units"])["F"], "per_set": res["per_set"],
           "extraction_misses": res["misses"],
           "window_cap": ("none at t5: every window is judged (v1.21 section 4.2; section 16 decision 5)"
                          if cfg["cap"] is None else cfg["cap"]),
           "seeds": {"window_cap": cfg.get("cap_seed"), "selfcon": cfg["selfcon_seed"],
                     "unit_order": cfg["unit_order_seed"]}}
    return ub, V._clean(doc)


def write_u0(ub: bytes, doc: dict, out: Path, log=print) -> dict:
    """Writes prereg/units_v1_21.csv and prereg/u0_v1_21.json under `out` (the t5 folder); refuses to overwrite."""
    pre = Path(out) / "prereg"
    for name in (UNITS_NAME, U0_NAME):
        if (pre / name).exists():
            raise Halt(f"U0 runs once: {pre / name} exists")
    pre.mkdir(parents=True, exist_ok=True)
    (pre / UNITS_NAME).write_bytes(ub)
    (pre / U0_NAME).write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    log(f"[{PHASE_ID}] U0 written: {pre / UNITS_NAME} sha256 {doc['units_file']['sha256']}")
    return doc


# ----------------------------------------------------------------------------------------------- reads (v1.15's)
def _git(root: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True)


def rev(spec: str, root: Path = ROOT) -> Optional[str]:
    r = _git(root, "rev-parse", "-q", "--verify", spec)
    return r.stdout.decode().strip() if r.returncode == 0 else None


def git_bytes(ref: str, path: str, root: Path = ROOT) -> Tuple[bytes, str]:
    """(content, git blob) of <ref>:<path>, read from the object store (never from a worktree)."""
    blob = rev(f"{ref}:{path}", root)
    if blob is None:
        raise Halt(f"cannot resolve {ref}:{path}")
    data = _git(root, "cat-file", "blob", blob)
    if data.returncode != 0:
        raise Halt(f"cannot read blob {blob}")
    return data.stdout, blob


def blob_of(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def logged(read: List[dict], ref: Optional[str], path: str, data: bytes, blob: str) -> None:
    read.append({"ref": ref, "path": path, "git_blob": blob, "sha256": hashlib.sha256(data).hexdigest(),
                 "bytes": len(data)})


def parse_jsonl(data: bytes) -> List[dict]:
    out = []
    for line in data.decode("utf-8").splitlines():
        if line.strip():
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError:
                continue                                   # as code_t4_v0_42.read_raw
    return out


def parse_csv(data: bytes) -> List[dict]:
    csv.field_size_limit(sys.maxsize)
    return list(csv.DictReader(io.StringIO(data.decode("utf-8"))))


def make_ctx(root: Path = ROOT):
    return type("Ctx", (), {"path": staticmethod(lambda rel: Path(root) / rel)})()


def code_pins_ok(root: Path = ROOT) -> Dict[str, str]:
    """{path: problem} for v1.10 / v1.11 code that differs from the locked scorer's pins (empty = OK)."""
    bad = {}
    for rel, want in CODE_PINS.items():
        p = Path(root) / rel
        got = V.sha256(p) if p.exists() else None
        if got != want:
            bad[rel] = f"sha256 {got} != pin {want}"
    return bad


def build_from_bytes(raw: bytes, coded: Dict[str, bytes], wave: str, log=print) -> Tuple[dict, dict]:
    """raw jsonl bytes + {substrate short: coded Phase B csv bytes} -> (U0 result, drop-rule record)."""
    answers, drop = wave_answers(parse_jsonl(raw), wave)
    coded_by_sub = {SUB_MAP[s]: parse_csv(b) for s, b in coded.items()}
    return build_units(answers, coded_by_sub, make_ctx(), wave, log), drop


# ----------------------------------------------------------------------------------------------- modes
def preflight(t5_dir: Path, coded_ref: str, root: Path = ROOT) -> Dict[str, str]:
    """Refusals of the real build (section 4.2, section 13 steps 3-4). Returns {} when U0 may run."""
    bad = dict(code_pins_ok(root))
    if rev(f"{PREREG_TAG}^{{commit}}", root) is None:
        bad["prereg"] = f"tag {PREREG_TAG} not found (U0 follows the lock)"
    if rev(f"{V045_RAW_TAG}^{{commit}}", root) is None:
        bad["acquisition"] = f"tag {V045_RAW_TAG} not found (U0 runs after t5's acquisition lock)"
    elif rev(f"{V045_RAW_TAG}:{V045_RAW_PATH}", root) is None:
        bad["raw"] = f"{V045_RAW_PATH} not at tag {V045_RAW_TAG}"
    if rev(f"{coded_ref}^{{commit}}", root) is None:
        bad["coded_ref"] = f"cannot resolve coded ref {coded_ref}"
    else:
        for s in SUB_MAP:
            if rev(f"{coded_ref}:{V045_CODED.format(sub=s)}", root) is None:
                bad[f"coded_{s}"] = f"{V045_CODED.format(sub=s)} not at {coded_ref} (v0.45's coding first)"
    for rel in (f"prereg/{UNITS_NAME}", f"prereg/{U0_NAME}") + JUDGE_FILES:
        if (Path(t5_dir) / rel).exists():
            bad[rel] = f"{Path(t5_dir) / rel} exists (U0 runs once, before any judge call)"
    return bad


def run_build(coded_ref: str, t5_dir: Path = V121, root: Path = ROOT, log=print) -> dict:
    """The real U0 on t5: raw at tag v0.45-acquisition-locked, coded Phase B tables at coded_ref."""
    bad = preflight(t5_dir, coded_ref, root)
    if bad:
        raise Halt("U0 refused: " + "; ".join(f"{k}: {v}" for k, v in bad.items()))
    read: List[dict] = []
    raw, blob = git_bytes(V045_RAW_TAG, V045_RAW_PATH, root)
    logged(read, V045_RAW_TAG, V045_RAW_PATH, raw, blob)
    coded = {}
    for s in SUB_MAP:
        p = V045_CODED.format(sub=s)
        data, b = git_bytes(coded_ref, p, root)
        logged(read, coded_ref, p, data, b)
        coded[s] = data
    res, drop = build_from_bytes(raw, coded, "t5", log)
    refs = {"raw_ref": V045_RAW_TAG, "raw_commit": rev(f"{V045_RAW_TAG}^{{commit}}", root),
            "coded_ref": coded_ref, "coded_commit": rev(f"{coded_ref}^{{commit}}", root),
            "prereg_commit": rev(f"{PREREG_TAG}^{{commit}}", root)}
    ub, doc = u0_doc(res, drop, read, "t5", refs)
    return write_u0(ub, doc, t5_dir, log)


def run_synthetic(raw_path: Path, coded_dir: Path, out: Path, log=print) -> dict:
    """The same build on synthetic files (tests, dry runs). Refuses v0.45's real raw file and the real t5 folder."""
    if Path(raw_path).resolve().as_posix().endswith("/" + V045_RAW_PATH):
        raise Halt("--synthetic refuses v0.45's real raw record (the real U0 reads it at its tag: --build)")
    if Path(out).resolve() == V121.resolve():
        raise Halt("--synthetic refuses the real t5 folder")
    read: List[dict] = []
    raw = Path(raw_path).read_bytes()
    logged(read, None, str(raw_path), raw, blob_of(raw))
    coded = {}
    for s in SUB_MAP:
        p = Path(coded_dir) / f"{s}_phase_b.csv"
        data = p.read_bytes()
        logged(read, None, str(p), data, blob_of(data))
        coded[s] = data
    res, drop = build_from_bytes(raw, coded, "t5", log)
    ub, doc = u0_doc(res, drop, read, "t5", {"synthetic": True})
    return write_u0(ub, doc, out, log)


def _v115_u0(root: Path = ROOT) -> dict:
    for ref in (V115_TAG, "v1.15"):
        if rev(f"{ref}:{V115_U0}", root):
            return json.loads(git_bytes(ref, V115_U0, root)[0].decode("utf-8"))
    raise Halt(f"cannot read {V115_U0}")


def parity_t4(root: Path = ROOT, log=print) -> dict:
    """Rebuild v1.15's t4 unit table (in memory) from the refs u0_v1_15.json records, with v1.15's settings, and
    compare it with that record: unit table SHA-256, row count, extraction misses and per-set counts. Writes nothing;
    reads no judge reply, computes no valence, P, C* or R."""
    u0 = _v115_u0(root)
    raw, _ = git_bytes(u0["refs"]["raw_ref"], V042_RAW_PATH, root)
    coded = {s: git_bytes(u0["refs"]["coded_ref"], V042_CODED.format(sub=s), root)[0] for s in SUB_MAP}
    res, drop = build_from_bytes(raw, coded, "t4", log)
    ub = S.units_csv_bytes(res["units"])
    keys = ("mentions", "windows", "misses", "units_judged", "capped_out")
    got = {"units_sha256": V.sha256_bytes(ub), "rows": len(res["units"]), "misses": res["misses"],
           "per_set": {s: {k: r[k] for k in keys} for s, r in res["per_set"].items()},
           "dropped_S0": drop["dropped_S0"]}
    want = {"units_sha256": u0["units_file"]["sha256"], "rows": u0["units_file"]["rows"],
            "misses": u0["extraction_misses"],
            "per_set": {s: {k: r[k] for k in keys} for s, r in u0["per_set"].items()},
            "dropped_S0": u0["drop_rule_S0"]["dropped_S0"]}
    same = {k: got[k] == want[k] for k in got}
    log(f"[{PHASE_ID}] parity with v1.15's t4 U0: {same}")
    return {"pass": all(same.values()), "same": same, "got_units_sha256": got["units_sha256"],
            "want_units_sha256": want["units_sha256"]}


def check_coded(u0_json: Path, checkout: Path) -> dict:
    """U0's coded Phase B tables (inputs_read) against the blobs committed at a v0.45 checkout's HEAD and on disk
    there (the tables Stage C pins, section 9). A difference means v0.45 re-coded after U0: rebuild U0 before
    any judge call."""
    u0 = json.loads(Path(u0_json).read_text(encoding="utf-8"))
    rows = {}
    for r in u0["inputs_read"]:
        if not r["path"].startswith("osf/v45/data/coded/"):
            continue
        at_head = rev(f"HEAD:{r['path']}", Path(checkout))
        p = Path(checkout) / r["path"]
        on_disk = blob_of(p.read_bytes()) if p.exists() else None
        rows[r["path"]] = {"u0": r["git_blob"], "head": at_head, "disk": on_disk,
                           "same": r["git_blob"] == at_head == on_disk}
    return {"pass": bool(rows) and all(x["same"] for x in rows.values()), "files": rows}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="AIAS v1.21 U0 on t5 (unit build; no model call)")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--build", action="store_true", help="real U0 (after v0.45-acquisition-locked and v0.45's coding)")
    g.add_argument("--synthetic", nargs=3, metavar=("RAW", "CODED_DIR", "OUT"))
    g.add_argument("--parity-t4", action="store_true")
    g.add_argument("--check-coded", nargs=2, metavar=("U0JSON", "CHECKOUT"))
    ap.add_argument("--coded-ref", help="--build: commit (or ref) holding v0.45's coded tables")
    ap.add_argument("--t5-dir", type=Path, default=V121, help="--build: the t5 folder given to Stage J")
    a = ap.parse_args(argv)
    try:
        if a.build:
            if not a.coded_ref:
                ap.error("--build needs --coded-ref")
            run_build(a.coded_ref, a.t5_dir)
        elif a.synthetic:
            run_synthetic(Path(a.synthetic[0]), Path(a.synthetic[1]), Path(a.synthetic[2]))
        elif a.parity_t4:
            r = parity_t4()
            print(json.dumps(r, indent=2))
            return 0 if r["pass"] else 2
        else:
            r = check_coded(Path(a.check_coded[0]), Path(a.check_coded[1]))
            print(json.dumps(r, indent=2))
            return 0 if r["pass"] else 2
    except Halt as e:
        print(f"[{PHASE_ID}] HALT: {e}", file=sys.stderr)
        return 4
    return 0


if __name__ == "__main__":
    sys.exit(main())
