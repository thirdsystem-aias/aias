#!/usr/bin/env python3
"""
judge_t5_v1_21.py - AIAS v1.21: the t5 judge run (J1, J2, self-consistency repeats), the only paid calls of v1.21.

STATUS: written after the lock (2026-11-24) as a NEW file; it changes no locked file. PRE_REGISTRATION_v1_21.md
section 5 (judge), 4.2 (units, J2 on every window, 5% repeat), 6 (seeds), 9 (checks), 12 (cost, cap, pause) and 13
(order: step 5 judge run, step 6 --freeze). It writes, into the t5 folder given to Stage J (default
osf/methodology/v1_21), the two files the locked scorer reads (score_v1_21.WAVE_FILES["t5"]):
  data/judge_raw_v1_21.jsonl               every call record (v1.11's record format)
  outputs/judge_outputs_frozen_v1_21.json  the frozen record (--freeze): raw_sha256, units_sha256, roles, ...
plus the run's working files (data/plan_v1_21.json, batches_v1_21.jsonl, guard_log_v1_21.jsonl, roles_v1_21.json).

What is reused, unchanged (section 5: "v1.11's judge, prompt and call parameters, unchanged"). scripts/judge_v1_11.py
(byte-identical to tag v1.11-prereg-r1; checked before --run and --dry-run) is imported and run as v1.15 ran it
(osf/methodology/v1_15/scripts/judge_v1_15.py, branch v1.15): the judges (J1 claude-opus-5-5 on Anthropic's Message
Batches API, J2 gpt-6.1-sol on OpenAI's Batch API /v1/responses, alternate gemini-4-argon under --replace), the
prompt and request (score_v1_11.build_request / judge_v1_11.request_kwargs: no sampling parameter, effort "low",
output cap 4,096 tokens, prompt-only JSON, no tools; blinding: the judge sees brand, category label, question and
window only), the served-model check, the batch path (<= 500 requests per batch, journal of every submitted batch,
re-attachment after an interruption, never resent), the cost guard (worst case reserved before every batch; hard
stop US$100; pause at US$80 of recorded spend until --approve-past-pause; 30,000 calls), phase order A (main) ->
A2 (repeats), J1 and J2 in parallel, calibration of the first 200 calls per judge.

What differs from v1.11, and why (each is a rule of the locked v1.21 text):
  * unit order: v1.11's shuffle per phase x judge with seed 121000, not 111000 (section 6, "Seeds (new for v1.21):
    unit order 121000"). jobs_for below is judge_v1_11.jobs_for with only the seed changed (tested: with 111000 it
    returns v1.11's jobs exactly);
  * retries: "2 retries on invalid output" (section 5, v1.11's rule) where "invalid" is v1.20's extraction rule
    (section 5, second bullet: one complete JSON object passing v1.11's checks counts, surrounding text ignored; two
    or more objects, a cap-cut reply or no object are invalid). Each record's `valid` is therefore
    score_v1_20.record_judgement(record) is not None, and v1.11's strict verdict is kept beside it as `valid_v1_11`;
    the scorer recomputes both from the stored text (section 12: v1.20's rule makes the prose-wrapped retries of t4
    unnecessary);
  * units: t5's U0 table (section 4.2): F block only, every window judged (no cap), J2 on every window, the 5%
    self-consistency sample of seed 121003. The run refuses a unit table that does not hold exactly these flags;
  * window: no batch before Mon 2026-12-07 06:00 UTC, after v0.45's hard end (section 13 step 5; section 16 decision
    8); no batch whose 24-hour window overlaps a declared other paid collection (v1.11's batch rule, --blackout);
  * refusals before any call (section 13 step 5, section 9 U0, section 4.2): the v1.21 anchor exists and anchors the
    pushed tag; every file of the lock manifest is unchanged; U0's record exists, names the unit table's SHA-256,
    holds the extraction_misses list and passes the 5% check (score_v1_21.load_u0_misses, the locked scorer's own
    loader); no other collection or judge process runs; the operator attests no other paid collection
    (--no-other-collection) and the first-run-day re-read of both judges' pages and prices (--prices-reread;
    section 5: "re-read on the lock day and the first run day; a change is a DEVIATIONS entry before any call");
    the batch prices in code equal section 12's and the lock-day re-read (DEVIATIONS Entry 1).

Modes (repository root; PYTHONDONTWRITEBYTECODE=1 python3 osf/methodology/v1_21/scripts/judge_t5_v1_21.py ...)
  --dry-run [--t5-dir D]        no network, no SDK import: every request built, sampling-parameter check, section 12
                                planning figure at the realised window count, v1.11's planning projection, guard
                                simulation, refusal status. Writes D/data/dry_run_judge_v1_21.txt.
  --simulate OUT                end-to-end on a synthetic unit table already in OUT (tests): fake judge, fake batch
                                service, interruption with a batch in flight, re-attachment, freeze. No network.
  --run --no-other-collection "<who, when>" --prices-reread "<who, when, what>" [--approve-past-pause "<who, when>"]
        [--blackout "NAME|START_UTC|END_UTC" ...] [--t5-dir D]
  --freeze [--t5-dir D]         hashes the raw file into outputs/judge_outputs_frozen_v1_21.json; then --run refuses
  --replace J1=ALT|J2=ALT --reason "<why>"   v1.11's replacement rule
Tests: osf/methodology/v1_21/judge_tests/test_judge_t5_v1_21.py (outside tests/, which the lock manifest globs).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
import re
import subprocess
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional, Tuple

HERE = Path(__file__).resolve().parent
V121 = HERE.parent                                   # osf/methodology/v1_21
ROOT = V121.parents[2]
for _p in (ROOT / "scripts", HERE):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))
import score_v1_11 as S    # noqa: E402  v1.11's locked scorer (prompt, parser, prices, guard)
import score_v1_20 as R20  # noqa: E402  v1.20's extraction rule (section 5)
import judge_v1_11 as J    # noqa: E402  v1.11's judge run (byte-identical to tag v1.11-prereg-r1; checked)
import score_v1_21 as T    # noqa: E402  the locked v1.21 scorer: file names, seeds, U0 loader

V = S.V
UTC = timezone.utc
Halt = S.Halt
PHASE_ID = T.PHASE_ID                                 # "v1.21"
PREREG_TAG = T.PREREG_TAG                             # "v1.21-prereg-r1"
V121_REL = T.V121                                     # "osf/methodology/v1_21"
UNITS_REL, FROZEN_REL, RAW_REL = T.WAVE_FILES["t5"]   # section 4.2 (prereg/units, outputs/frozen, data/raw)
U0_REL = T.U0_T5_REL                                  # "prereg/u0_v1_21.json"
SEED_UNIT_ORDER = T.SEEDS["unit_order"]               # 121000 (section 6)
SEED_SELFCON = T.SEEDS["selfcon"]                     # 121003 (section 6; applied by U0, checked here)
JUDGE_WINDOW_OPENS = datetime(2026, 12, 7, 6, 0, tzinfo=UTC)   # section 13 step 5; section 16 decision 8
V045_ACQ_TAG = "v0.45-acquisition-locked"             # section 13 steps 3-4 (U0 follows it)
V111_TAG, V111_JUDGE = "v1.11-prereg-r1", "scripts/judge_v1_11.py"
MANIFEST_REL = V121_REL + "/prereg/LOCK_MANIFEST_v1_21.sha256"
ANCHOR_REL = V121_REL + "/anchor/git_anchor_v1_21.json"
FAR_PAST = datetime(2026, 1, 1, tzinfo=UTC)

# Section 12 and DEVIATIONS Entry 1 (lock-day re-read, Tue 2026-11-24): batch prices, US$ per 1M tokens in / out.
LOCKED_BATCH_PRICES = {"claude-opus-5-5": (2.0, 10.0), "gpt-6.1-sol": (1.0, 5.0)}
LOCKED_JUDGES = {"J1": "claude-opus-5-5", "J2": "gpt-6.1-sol", "ALT": "gemini-4-argon"}          # section 5
CAP_USD, PAUSE_USD = 100.0, 80.0                      # section 12 (v1.11 section 7, Pablo's rule)
# Section 12 planning figure: v1.15's recorded t4 spend over its judged windows (arithmetic on the cited numbers).
T4_SPEND_USD, T4_JUDGED_WINDOWS, T4_ALL_WINDOWS = 7.514511, 1547, 1644
RAW_NAME, FROZEN_NAME = Path(RAW_REL).name, Path(FROZEN_REL).name
OTHER_COLLECTION = re.compile(J.OTHER_COLLECTION.pattern + r"|judge_v\d+_\d+\.py|judge_t\d+_v\d+_\d+\.py")


def planning_usd(n_windows: int) -> float:
    """Section 12: t4's recorded spend per judged window (both judges, 5% repeat, retries) x the window count."""
    return T4_SPEND_USD * n_windows / T4_JUDGED_WINDOWS


def constants_problems() -> List[str]:
    """The reused v1.11 constants equal what the locked v1.21 text states (sections 4.2, 5, 12)."""
    bad = []
    for m, want in LOCKED_BATCH_PRICES.items():
        got = S.price(m, JUDGE_WINDOW_OPENS, batch=True)
        if tuple(got) != want:
            bad.append(f"batch price of {m} in code {got} != section 12 / DEVIATIONS Entry 1 {want}")
    for role, m in LOCKED_JUDGES.items():
        if S.JUDGES[role]["model_id"] != m:
            bad.append(f"{role} is {S.JUDGES[role]['model_id']}, section 5 says {m}")
    for role in ("J1", "J2"):
        if S.judge_mode(LOCKED_JUDGES[role]) != "batch":
            bad.append(f"{role} is not on the batch endpoint (section 5)")
    checks = [(S.HARD_CAP_USD, CAP_USD, "hard cap"), (S.PAUSE_USD, PAUSE_USD, "pause"),
              (S.MAX_OUTPUT_TOKENS, 4096, "output cap"), (S.MAX_PARSE_RETRIES, 2, "retries on invalid output"),
              (S.SELFCON_SHARE, 0.05, "self-consistency share")]
    bad += [f"{name}: code {got} != locked {want}" for got, want, name in checks if got != want]
    if (SEED_UNIT_ORDER, SEED_SELFCON) != (121000, 121003):
        bad.append("seeds differ from section 6")
    return bad


# ======================================================================================
# 1. v1.21's three changes to v1.11's run, installed into judge_v1_11 (the module itself is not edited)
# ======================================================================================
_V111_JOBS_FOR = J.jobs_for
_V111_MAKE_RECORD = J.make_record
_V111_CUSTOM_ID = J.custom_id


def jobs_for(units, params, seed: int = SEED_UNIT_ORDER):
    """judge_v1_11.jobs_for with the unit-order seed of section 6 (121000): every call of the plan in run order,
    phases A (main) -> A2 (repeats) [-> B, B2: empty at t5, which has no E block]; J1 and J2 jobs per phase, each
    shuffled with random.Random(f"{seed}|{phase}|{role}") over the sorted unit ids, exactly as v1.11."""
    eff = S.effective_units(units, params)
    bad = [u["unit_id"] for u in eff if u["block"] != "F" or u["wave"] != "t5"]
    if bad:
        raise Halt(f"not a t5 F unit (section 4.2): {bad[:3]}")
    by = {u["unit_id"]: u for u in eff}
    jobs = []
    for phase in J.PHASES:
        for role in ("J1", "J2"):
            sel = sorted(u["unit_id"] for u in eff if u["judged"] and (role == "J1" or u["j2"])
                         and (u["block"] in ("R", "F")) == (phase in ("A", "A2"))
                         and (phase in ("A", "B") or u["selfcon"]))
            random.Random(f"{seed}|{phase}|{role}").shuffle(sel)
            jobs += [{"phase": phase, "role": role, "unit_id": uid,
                      "pass": "repeat" if phase in ("A2", "B2") else "main"} for uid in sel]
    return jobs, by


def v120_reason(rec: dict) -> Optional[str]:
    """Why a stored record yields no judgement under v1.20's rule (section 5), or None when it counts."""
    if rec.get("status") != "ok":
        return f"status {rec.get('status')}"
    if not rec.get("served_ok"):
        return f"served model {rec.get('served_model')!r} is not {rec.get('judge_model')}"
    if R20.SW["Q3_cap_cut_reply_invalid"] and R20.cut_by_cap(rec.get("finish_reason")):
        return f"reply cut at the output cap ({rec.get('finish_reason')})"
    try:
        R20.parse_reply(rec.get("text") or "")
    except S.JudgeOutputError as e:
        return str(e)
    return None


def make_record(*args, **kwargs) -> dict:
    """v1.11's call record, unchanged, with phase v1.21 and validity under v1.20's rule (section 5): `valid` drives
    the retries (2 retries on invalid output), `valid_v1_11` keeps v1.11's strict verdict."""
    rec = _V111_MAKE_RECORD(*args, **kwargs)
    rec["phase_id"] = PHASE_ID
    rec["valid_v1_11"], rec["parse_error_v1_11"] = rec["valid"], rec["parse_error"]
    why = v120_reason(rec)
    if rec["status"] == "ok" and why is None and R20.record_judgement(rec) is None:   # defensive: same rule twice
        why = "invalid under v1.20's rule"
    rec["valid"] = why is None
    rec["parse_error"] = None if rec["valid"] or rec["status"] != "ok" else why
    rec["extraction_rule"] = "v1.20 (score_v1_20.record_judgement)"
    return rec


def custom_id(role: str, unit_id: str, pas: str, attempt: int) -> str:
    """Batch request id (Anthropic: [A-Za-z0-9_-]{1,64}): v1.11's form with the v1.21 prefix."""
    return f"v121-{role}-{pas}-{attempt}-" + hashlib.sha256(unit_id.encode("utf-8")).hexdigest()[:24]


def default_blackouts(extra: Optional[List[Tuple[str, datetime, datetime]]] = None) -> list:
    """v1.11's (name, start, end) list for t5: nothing before Mon 2026-12-07 06:00 UTC (section 13 step 5), plus
    any other paid collection the operator declares (v1.11's batch rule: no batch whose 24-hour window overlaps one)."""
    return [("before the v1.21 judge window: v0.45's t5 collection (hard end 2026-12-07 05:59:59 UTC; section 13 "
             "step 5, section 16 decision 8)", FAR_PAST, JUDGE_WINDOW_OPENS)] + list(extra or [])


def install_hooks() -> None:
    J.jobs_for, J.make_record, J.custom_id = jobs_for, make_record, custom_id
    J.BLACKOUTS[:] = default_blackouts()


install_hooks()


# ======================================================================================
# 2. FILES
# ======================================================================================
class Paths(J.Paths):
    """v1.11's Paths with v1.21's t5 folder (default osf/methodology/v1_21; the names of score_v1_21.WAVE_FILES)."""

    def __init__(self, base: Path = V121, dry: bool = False):
        self.dry = dry
        self.base = b = Path(base)
        self.prereg, self.data, self.out = b / "prereg", b / "data", b / "outputs"
        self.units, self.u0 = b / UNITS_REL, b / U0_REL
        self.raw, self.frozen = b / RAW_REL, b / FROZEN_REL
        self.plan, self.roles = self.data / "plan_v1_21.json", self.data / "roles_v1_21.json"
        self.guard_log, self.batches = self.data / "guard_log_v1_21.jsonl", self.data / "batches_v1_21.jsonl"
        self.dry_txt, self.cost_json = self.data / "dry_run_judge_v1_21.txt", self.data / "cost_projection_v1_21.json"


# ======================================================================================
# 3. CHECKS BEFORE ANY CALL
# ======================================================================================
def _rev(spec: str, root: Path = ROOT) -> Optional[str]:
    r = subprocess.run(["git", "-C", str(root), "rev-parse", "-q", "--verify", spec], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else None


def check_u0_and_units(P: Paths) -> Tuple[dict, List[dict]]:
    """Section 4.2 and section 9 (U0), before any judge call: U0's record exists, names this unit table's SHA-256,
    holds the extraction_misses list and passes the 5% check (the locked scorer's own loader); the unit table is
    t5's F block with every window judged (no cap), J2 on every window, the 5% self-consistency sample of seed
    121003 (v1.11's stratified_sample within block) and U0's seeds 121003 / 121000. Raises Halt."""
    for p in (P.u0, P.units):
        if not p.exists():
            raise Halt(f"U0 has not run: {p} missing (section 13 step 4 precedes the judge run)")
    u0 = json.loads(P.u0.read_text(encoding="utf-8"))
    sha = V.sha256(P.units)
    if (u0.get("units_file") or {}).get("sha256") != sha:
        raise Halt("the unit table differs from U0's record (units_file.sha256)")
    T.load_u0_misses(P.base, sha)                        # extraction_misses list, F t5 sets, 5% re-check
    seeds = u0.get("seeds") or {}
    if seeds.get("selfcon") != SEED_SELFCON or seeds.get("unit_order") != SEED_UNIT_ORDER:
        raise Halt(f"U0's seeds {seeds} are not section 6's (selfcon {SEED_SELFCON}, unit order {SEED_UNIT_ORDER})")
    units = S.read_units(P.units)
    if not units:
        raise Halt("the unit table is empty")
    bad = []
    ids = Counter(u["unit_id"] for u in units)
    bad += [f"duplicate unit_id {k}" for k, c in ids.items() if c > 1][:3]
    bad += [f"{u['unit_id']}: not a t5 F unit" for u in units
            if u["block"] != "F" or u["wave"] != "t5" or not u["set"].startswith("F t5 ")][:3]
    bad += [f"{u['unit_id']}: not judged (no window cap at t5, section 4.2)" for u in units if not u["judged"]][:3]
    bad += [f"{u['unit_id']}: J2 flag off (J2 judges every t5 window, section 4.2)" for u in units if not u["j2"]][:3]
    bad += [f"{u['unit_id']}: human flag on" for u in units if u["human"]][:3]
    want = set(S.stratified_sample([u for u in units if u["judged"]], S.SELFCON_SHARE, lambda u: (u["block"],),
                                   SEED_SELFCON))
    got = {u["unit_id"] for u in units if u["selfcon"]}
    if got != want:
        bad.append(f"self-consistency flags are not v1.11's 5% sample with seed {SEED_SELFCON} "
                   f"({len(got)} flagged, {len(want)} expected, {len(got ^ want)} differ)")
    if bad:
        raise Halt("unit table refused: " + "; ".join(bad))
    return u0, units


def locked_files_problems(root: Path = ROOT) -> List[str]:
    """No locked file altered: every line of the lock manifest hashes on disk; v1.11's judge is the blob at its tag;
    the scorer's code pins hold (section 9, Pins)."""
    bad = []
    man = Path(root) / MANIFEST_REL
    if not man.exists():
        return [f"lock manifest missing: {MANIFEST_REL}"]
    for line in man.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        want, rel = line.split("  ", 1)
        p = Path(root) / rel
        if not p.exists() or V.sha256(p) != want:
            bad.append(f"locked file changed or missing: {rel}")
    data = (Path(root) / V111_JUDGE).read_bytes()
    if T._git_blob_sha1(data) != _rev(f"{V111_TAG}:{V111_JUDGE}", root):
        bad.append(f"{V111_JUDGE} is not the blob at tag {V111_TAG}")
    try:
        T.verify_code_pins(Path(root))
    except Halt as e:
        bad.append(str(e))
    return bad


def remote_tag(tag: str, ls_remote_out: Optional[str] = None, root: Path = ROOT) -> Dict[str, str]:
    """{ref: object} for refs/tags/TAG and its peeled ^{} line on origin (v1.15's form; network: --run only)."""
    if ls_remote_out is None:
        r = subprocess.run(["git", "-C", str(root), "ls-remote", "origin", f"refs/tags/{tag}*"],
                           capture_output=True, text=True)
        if r.returncode != 0:
            return {}
        ls_remote_out = r.stdout
    out = {}
    for line in ls_remote_out.splitlines():
        if "\t" in line:
            sha, ref = line.split("\t", 1)
            if ref in (f"refs/tags/{tag}", f"refs/tags/{tag}^{{}}"):
                out[ref] = sha.strip()
    return out


def anchor_problems(root: Path = ROOT, ls_remote_out: Optional[str] = None) -> List[str]:
    """The v1.21 anchor exists and anchors the pushed tag (section 13 step 2): anchor/git_anchor_v1_21.json names
    tag v1.21-prereg-r1, its tag object and commit as they are in this repository and on origin, a non-empty
    osf_deposit, and the lock manifest's SHA-256 as on disk."""
    af = Path(root) / ANCHOR_REL
    if not af.exists():
        return [f"anchor missing: {ANCHOR_REL} (the lock is not anchored)"]
    a = json.loads(af.read_text(encoding="utf-8"))
    bad = []
    if a.get("tag") != PREREG_TAG:
        bad.append(f"anchor names tag {a.get('tag')!r}")
    if not str(a.get("osf_deposit") or "").strip():
        bad.append("anchor has an empty osf_deposit")
    obj, commit = _rev(f"refs/tags/{PREREG_TAG}", root), _rev(f"{PREREG_TAG}^{{commit}}", root)
    if obj is None:
        bad.append(f"tag {PREREG_TAG} not in this repository")
    else:
        if a.get("tag_object") != obj or a.get("commit") != commit:
            bad.append("anchor does not name the tag's object and commit")
        remote = remote_tag(PREREG_TAG, ls_remote_out, root)
        if remote.get(f"refs/tags/{PREREG_TAG}") != obj:
            bad.append(f"tag {PREREG_TAG} is not on origin with object {obj[:12]}")
    man = Path(root) / MANIFEST_REL
    want = ((a.get("locked_files") or {}).get(MANIFEST_REL) or {}).get("sha256")
    if not man.exists() or V.sha256(man) != want:
        bad.append("lock manifest differs from the anchor's record")
    return bad


def other_collections(ps_text: Optional[str] = None, me: Optional[int] = None) -> List[str]:
    """Collection or judge processes other than this one and its parents (v1.11's check, widened to judge scripts,
    as v1.15; parents excluded so that the shell that started this run does not count)."""
    if ps_text is None:
        ps_text = subprocess.run(["ps", "-axo", "pid=,ppid=,command="], capture_output=True, text=True).stdout
    me = os.getpid() if me is None else me
    rows = []
    for line in ps_text.splitlines():
        parts = line.split(None, 2)
        if len(parts) == 3 and parts[0].isdigit() and parts[1].isdigit():
            rows.append((int(parts[0]), int(parts[1]), parts[2]))
    parent = {p: pp for p, pp, _ in rows}
    mine, x = set(), me
    while x and x not in mine:
        mine.add(x)
        x = parent.get(x)
    return [f"{p} {c}"[:160] for p, _pp, c in rows if p not in mine and OTHER_COLLECTION.search(c)]


def parse_blackout(spec: str) -> Tuple[str, datetime, datetime]:
    name, a, b = spec.split("|")
    s, e = (datetime.fromisoformat(x.strip()).astimezone(UTC) for x in (a, b))
    if e <= s:
        raise ValueError(f"blackout ends before it starts: {spec}")
    return name.strip(), s, e


def run_refusals(P: Paths, now: datetime, attest_other: Optional[str], attest_prices: Optional[str],
                 extra_blackouts=(), root: Path = ROOT, ps_text: Optional[str] = None,
                 ls_remote_out: Optional[str] = None, check_remote: bool = True) -> List[str]:
    """Every reason --run refuses (empty = it may run). Local checks first; origin is asked only when they pass."""
    bad = []
    if not (Path(root) / ANCHOR_REL).exists():
        bad.append(f"anchor missing: {ANCHOR_REL} (the lock is not anchored)")
    if now < JUDGE_WINDOW_OPENS:
        bad.append(f"before the judge window: no call before {JUDGE_WINDOW_OPENS.isoformat()} (section 13 step 5)")
    J.BLACKOUTS[:] = default_blackouts(list(extra_blackouts))
    b = J.blackout_within(now)
    if b and now >= JUDGE_WINDOW_OPENS:
        bad.append(f"a declared collection lies within the batch's {S.BATCH_WINDOW_HOURS} h window: {b}")
    if not (attest_other or "").strip():
        bad.append('give --no-other-collection "<who, when>" (no other paid collection on this machine)')
    if not (attest_prices or "").strip():
        bad.append('give --prices-reread "<who, when, what>" (first-run-day re-read of both judges, section 5)')
    oc = other_collections(ps_text)
    if oc:
        bad.append("another collection or judge process is running: " + "; ".join(oc))
    bad += constants_problems()
    bad += locked_files_problems(root)
    if P.frozen.exists():
        bad.append("the judge outputs are frozen")
    try:
        check_u0_and_units(P)
    except Halt as e:
        bad.append(str(e))
    if _rev(f"{V045_ACQ_TAG}^{{commit}}", root) is None:
        bad.append(f"tag {V045_ACQ_TAG} not found (t5 collection is not locked)")
    if not bad and check_remote:
        bad += anchor_problems(root, ls_remote_out)
    return bad


# ======================================================================================
# 4. FREEZE (section 13 step 6: --freeze -> Stage J)
# ======================================================================================
def freeze(P: Paths, log=print) -> int:
    """outputs/judge_outputs_frozen_v1_21.json in v1.11 / v1.15's frozen format (raw_sha256, units_sha256, roles,
    plan, spend, outcome counts, served models), with the outcome counts under v1.20's rule (the scored rule) and
    v1.11's beside them. After it, --run refuses; score_v1_21.py --stage J may run."""
    if P.frozen.exists():
        log("REFUSED: already frozen")
        return 3
    if J.open_batches(P):
        log("REFUSED: batches are still in flight; run --run again to collect them first")
        return 3
    if not P.raw.exists():
        log("REFUSED: no raw judge record to freeze")
        return 3
    u0, units = check_u0_and_units(P)
    roles = J.current_roles(P)
    recs = J.read_raw(P.raw)
    plan = json.loads(P.plan.read_text(encoding="utf-8")) if P.plan.exists() else {}
    oc20, oc11 = R20.outcomes(recs, roles), S.outcomes(recs, roles)
    jobs, _by = jobs_for(units, plan.get("params") or S.DEFAULT_PLAN)
    st = J.state_from(recs, roles)
    left = sum(1 for j in jobs if not J.done(st[(j["role"], j["unit_id"], j["pass"])]))

    def counts(oc):
        return {f"{r} {p}": dict(Counter(v["status"] for k, v in oc.items() if k[0] == r and k[2] == p))
                for r in ("J1", "J2") for p in ("main", "repeat")}
    doc = {"phase": PHASE_ID, "frozen_utc": J._now_dt().isoformat(), "dry_run": P.dry, "raw_file": RAW_NAME,
           "raw_sha256": V.sha256(P.raw), "records": len(recs), "roles": roles,
           "batches_file": P.batches.name, "batches_sha256": V.sha256(P.batches) if P.batches.exists() else None,
           "plan_sha256": V.sha256(P.plan) if P.plan.exists() else None, "plan_params": plan.get("params"),
           "units_file": UNITS_REL, "units_sha256": u0["units_file"]["sha256"], "u0_file": U0_REL,
           "u0_sha256": V.sha256(P.u0), "u0_refs": u0.get("refs", {}),
           "replacements": (json.loads(P.roles.read_text(encoding="utf-8")).get("replacements", [])
                            if P.roles.exists() else []),
           "spend_usd": sum(float(r.get("usd") or 0) for r in recs),
           "spend_usd_by_mode": {m: sum(float(r.get("usd") or 0) for r in recs if r.get("mode", "sync") == m)
                                 for m in ("batch", "sync")},
           "jobs_planned": len(jobs), "jobs_left": left,
           "extraction_rule": "v1.20 (score_v1_20.outcomes; section 5)",
           "outcomes": counts(oc20), "outcomes_v1_11_rule": counts(oc11),
           "sampling_parameters_sent": sorted({w for r in recs for w in r.get("sampling_parameters_sent", [])}),
           "served_models": dict(Counter(r.get("served_model") for r in recs)),
           "finish_reasons": dict(Counter(str(r.get("finish_reason")) for r in recs)),
           "seeds": {"unit_order": SEED_UNIT_ORDER, "selfcon": SEED_SELFCON},
           "judge_script_sha256": V.sha256(Path(__file__)), "judge_v1_11_sha256": V.sha256(ROOT / V111_JUDGE)}
    P.frozen.parent.mkdir(parents=True, exist_ok=True)
    P.frozen.write_text(json.dumps(V._clean(doc), indent=2) + "\n", encoding="utf-8")
    log(f"[v1.21] frozen: {len(recs)} records, raw sha256 {doc['raw_sha256'][:16]}..., spend ${doc['spend_usd']:.4f}, "
        f"{left} jobs left")
    return 0


# ======================================================================================
# 5. DRY RUN (no network, no SDK import) and SIMULATION (fake judge, fake batch service)
# ======================================================================================
def dry_run(P: Paths, root: Path = ROOT, log=print) -> int:
    lines: List[str] = []

    def say(s=""):
        log(s)
        lines.append(s)
    u0, units = check_u0_and_units(P)
    roles = dict(J.DEFAULT_ROLES)
    jobs, by = jobs_for(units, S.DEFAULT_PLAN)
    c = Counter((j["phase"], j["role"]) for j in jobs)
    say(f"judge_t5_v1_21.py --dry-run at {J._now_dt().isoformat(timespec='seconds')} (no network call, no SDK import)")
    say(f"unit table {P.units.name}: {len(units)} windows, sha256 {u0['units_file']['sha256']}")
    say(f"judges: J1 {roles['J1']}, J2 {roles['J2']} (batch); alternate {S.JUDGES['ALT']['model_id']}")
    say("calls by phase x judge (before retries): " + ", ".join(f"{p}/{r} {c[(p, r)]}" for p in J.PHASES
                                                              for r in ("J1", "J2") if c[(p, r)]))
    bad = 0
    worst = Counter()
    for j in jobs:
        m = roles[j["role"]]
        req = S.build_request(by[j["unit_id"]])
        kw = J.request_kwargs(m, J.provider_of_model(m), req["system"], req["user"])
        bad += bool(J.sampling_params_sent(kw))
        worst[m] = max(worst[m], J.worst_usd(m, J.provider_of_model(m), kw, JUDGE_WINDOW_OPENS, batch=True))
    say(f"requests with a sampling parameter: {bad}")
    n = len(units)
    say(f"section 12 planning figure at this window count: {T4_SPEND_USD} x {n} / {T4_JUDGED_WINDOWS} = "
        f"US${planning_usd(n):.2f} (locked text: US${planning_usd(T4_ALL_WINDOWS):.2f} at {T4_ALL_WINDOWS} windows)")
    ipc = J.ipc_for(roles)
    proj = J.project_jobs(jobs, by, roles, ipc, {r: S.PLAN_OUT_VISIBLE + S.PLAN_REASONING for r in roles},
                          JUDGE_WINDOW_OPENS)
    say(f"v1.11's planning projection (request characters x tokens per character, {S.PLAN_OUT_VISIBLE} + "
        f"{S.PLAN_REASONING} output tokens per call, batch prices): US${proj['usd']:.2f}; x{S.COST_OVERHEAD} "
        f"overhead US${proj['usd_with_overhead']:.2f}")
    say("largest worst case per call (request bytes in, 4,096 out, batch price): "
        + ", ".join(f"{m} ${w:.4f}" for m, w in worst.items()))
    sim = J.guard_simulation(jobs, by, roles, lambda j, u, m, w: w, None)
    say(f"guard simulation, every call at its worst case, no approval: {sim['calls_sent']} calls, "
        f"${sim['spend']:.2f}; then {sim['stopped'] or 'all sent'}")
    probs = [p for p in run_refusals(P, J._now_dt(), "dry run", "dry run", root=root, ps_text="",
                                     check_remote=False)]
    say("--run now would be: " + ("allowed after the origin check of the anchor" if not probs else
                                  "REFUSED: " + "; ".join(probs)))
    sdk = [m for m in ("anthropic", "openai", "google.genai") if m in sys.modules]
    say(f"provider SDKs imported: {sdk or 'none'}; nothing sent.")
    P.dry_txt.parent.mkdir(parents=True, exist_ok=True)
    P.dry_txt.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return 0 if bad == 0 and not sdk else 1


def simulate(base: Path, log=print, interrupt_after: Optional[int] = 2, bc=None, approval=None) -> dict:
    """End-to-end on a synthetic t5 unit table already in `base` (tests): fake judge, fake batch service, an
    interruption with a batch in flight, re-attachment, freeze. No network, no SDK."""
    P = Paths(base, dry=True)
    fake = J.FakeJudge()
    dispatch = {k: fake(k) for k in ("anthropic", "openai", "google")}
    bc = bc or J.FakeBatchClient(fake, interrupt_after=interrupt_after)
    rc1 = J.run(P, dispatch, approval=approval, sim=True, log=log, bc=bc)
    rc2 = J.run(P, dispatch, approval=approval, sim=True, log=log, bc=bc)
    rcf = freeze(P, log)
    sent = Counter(getattr(bc, "submitted", []))
    return {"rc": [rc1, rc2, rcf], "batches": getattr(bc, "n_submits", None),
            "resent": any(v > 1 for v in sent.values()), "records": len(J.read_raw(P.raw))}


# ======================================================================================
# 6. MAIN
# ======================================================================================
def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="AIAS v1.21 t5 judge run (J1, J2, repeats; section 5, 12, 13)")
    m = ap.add_mutually_exclusive_group(required=True)
    m.add_argument("--dry-run", action="store_true")
    m.add_argument("--simulate", type=Path, metavar="OUT")
    m.add_argument("--run", action="store_true")
    m.add_argument("--freeze", action="store_true")
    m.add_argument("--replace", metavar="ROLE=ALT")
    ap.add_argument("--t5-dir", type=Path, default=V121)
    ap.add_argument("--reason")
    ap.add_argument("--approve-past-pause", metavar="WHO_WHEN")
    ap.add_argument("--no-other-collection", metavar="WHO_WHEN")
    ap.add_argument("--prices-reread", metavar="WHO_WHEN_WHAT")
    ap.add_argument("--blackout", action="append", default=[], metavar="NAME|START_UTC|END_UTC")
    a = ap.parse_args(argv)
    try:
        if a.simulate:
            if Path(a.simulate).resolve() == V121.resolve():
                sys.exit("REFUSED: --simulate refuses the real t5 folder")
            print(json.dumps(simulate(a.simulate)))
            return 0
        P = Paths(a.t5_dir)
        if a.dry_run:
            return dry_run(P)
        if a.freeze:
            return freeze(P)
        if a.replace:
            if not a.reason:
                ap.error("--replace needs --reason")
            return J.replace(P, a.replace, a.reason)
        extra = [parse_blackout(s) for s in a.blackout]
        bad = run_refusals(P, J._now_dt(), a.no_other_collection, a.prices_reread, extra)
        if bad:
            sys.exit("REFUSED: " + " | ".join(bad))
        J.require_keys(J.current_roles(P))
        u0 = json.loads(P.u0.read_text(encoding="utf-8"))
        J.log_guard(P, {"event": "run started", "phase": PHASE_ID, "attestation": a.no_other_collection,
                        "prices_reread": a.prices_reread, "prereg_tag": PREREG_TAG,
                        "prereg_commit": _rev(f"{PREREG_TAG}^{{commit}}"), "u0_refs": u0.get("refs", {}),
                        "units_sha256": u0["units_file"]["sha256"],
                        "blackouts": [(n, x.isoformat(), y.isoformat()) for n, x, y in J.BLACKOUTS],
                        "environment": J.sdk_versions()})
        return J.run(P, J.DISPATCH, approval=a.approve_past_pause, bc=J.RealBatchClient())
    except Halt as e:
        print(f"[v1.21] HALT: {e}", file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())
