"""AIAS v1.33 (proposed), code written after the lock: loader of v1.21's real outputs, the run condition, the parity gates
PG0, PG1, PG2, PG4 and PG5, the added-window merge and the exactly-once guard.

Pre-registration: `osf/methodology/v1_33/prereg/PRE_REGISTRATION_v1_33.md` (locked; sections 2, 4.5, 7, 8, 15).
Written after the lock as a new file (section 7, "Code written after the lock"). Nothing here opens a real value
when the tests run: the tests build synthetic outputs with v1.21's own writers. v1.21's scorer (tag v1.21-prereg-r1)
is imported unchanged through `score_v1_33`.
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import math
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable, Dict, List, Optional, Tuple

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import score_v1_33 as M  # noqa: E402

ROOT = M.ROOT
WAVES = ("t4", "t5")
Halt = M.Halt
PREREG_TAG_V133 = "v1.33-prereg-r1"
KIT_TAG_V133 = "v1.33-kit-complete"
REQUIRED_TAGS = (PREREG_TAG_V133, KIT_TAG_V133)
SCORER_REL = M.V133 + "/scripts/score_v1_33.py"
MANIFEST_REL = M.V133 + "/prereg/LOCK_MANIFEST_v1_33.sha256"
OUT_V133 = ROOT / M.V133 / "outputs"
SCORED_ONCE_NAME = "SCORED_ONCE_v1_33.json"
VERDICTS_V133 = "v133_verdicts.json"
UNIT_TABLE_V133 = "v133_unit_table.csv"
DEVIATIONS_REL = M.V133 + "/anchor/DEVIATIONS.md"
CHANNEL_MAP_REL = M.V133 + "/prereg/channel_map_v1_33.json"
PROBES_SHA256 = "7aa246ee1b28a9bf4f55b8a5c124f099a75bb4ca029c0e42bf2ba1459c6323aa"
V45_LOCKED_REL = "osf/v45/v45_unit_table.csv"
V45_SQ_REL = "osf/v45/sensitivity/out/v45_unit_table_SQ.csv"
TOUCHED_BY_CORRECTION = frozenset({("v0.20", "Paula's Choice"), ("v0.21", "L'Oréal Paris")})
# Structural columns of a v1.11-format unit table that the loader reads (section 12 lists the same set).
UNIT_STRUCT_COLS = ("unit_id", "block", "set", "wave", "category", "brand", "model", "answer_id", "frame", "judged")
# Section 15 inputs, pinned by SHA-256 at a fixed commit or tag (branch names replaced by their commits).
ARCHIVED_PINS = (
    ("e50a8d1", "osf/methodology/v1_15/prereg/units_v1_15.csv",
     "2fb080fb982256265657244938a0c9c3e2eda09115f20ea3394b1b03bfa6e1ce"),
    ("e50a8d1", "osf/methodology/v1_15/prereg/u0_v1_15.json",
     "78d450a80dacc685a1fb5d0f4c17efc6f7aaaf385fe10b015c2d82d7032e1258"),
    ("e50a8d1", "osf/methodology/v1_15/outputs/judge_outputs_frozen_v1_15.json",
     "637b8c1d62d7df6c051c5db232360cbf9b00eba53b6c2cc21fa5d4434558e197"),
    ("e50a8d1", "osf/methodology/v1_15/data/judge_raw_v1_15.jsonl",
     "926ed9b0505608a273a089d6395fc63b4d235f142247b00718191c4f9a9db01a"),
    ("v0.42-prereg-r1", "osf/v42/prereg/probes_v0_42.jsonl", PROBES_SHA256),
    ("b3eb526", "osf/v42/ERRATUM_2026-11-25.md", "786f23c42240a5c3aa27805aa6a22d4ae58739a478ea5cb0e1a41d1f45dd3d40"),
    ("v0.45-scored", "osf/v45/sensitivity/out/flips_t5_SQ.json",
     "1c337b71002b5dce7634b5b9f9c1ac249bbb5566ae99a98c55cd2982c997dfb5"),
    ("v0.45-scored", "osf/v45/sensitivity/t4_SQ/flips_t4_SQ.json",
     "7f1c1dc7661cb96dc7470dc4010af087a15665ad3e0421cabccbed0ecb13c87f"),
    ("v0.45-scored", V45_SQ_REL, "dbe3d00ca6f12ed1a2c78b94fbf7b2ec8bd93b58cb3970621ebc1df66abd251b"),
    ("v0.45-scored", V45_LOCKED_REL, "764503bfa1dff2e621a2bc31e9faf4a6656ac9a9d3b827af485573e746f17806"),
    ("75c56b9", "osf/methodology/v1_11/dryrun/build_dryrun_v1_11.py",
     "d02f0bf294d4407854640e301277e00aec8ed9c2214716195f05796f90ffb09e"),
    ("75c56b9", "osf/methodology/v1_21/prereg/LOCK_MANIFEST_v1_21.sha256",
     "8c3fe922ceaaf91bc51df6b339e41112e49ca9db860cfc36bb1f1eca206d9f1d"),
    ("v1.19-prereg-r1", "osf/methodology/v1_19/scripts/score_v1_19.py",
     "7bbf6b1cc22aa26ed2892c07cab930c4497515c06b54261c5b3365c19b2c4242"),
    ("v1.19-prereg-r1", "osf/methodology/v1_12/scripts/score_v1_12.py",
     "f7689898fdc68715f207ffc0c1e335a0264aefcce0b2836d1fd5e79624709d20"),
)


def T():
    return M._v121()


def v121(fn, *args, **kw):
    """Calls a v1.21 function and turns v1.21's own Halt (score_v1_11.Halt) into this kit's Halt."""
    try:
        return fn(*args, **kw)
    except T().Halt as e:
        raise Halt(str(e)) from e


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def git_show(ref: str, path: str, root: Path = ROOT) -> bytes:
    r = subprocess.run(["git", "-C", str(root), "show", f"{ref}:{path}"], capture_output=True)
    if r.returncode != 0:
        raise Halt(f"PG0: cannot read {path} at {ref}")
    return r.stdout


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


# --------------------------------------------------------------------------------------
# PG0: pins (section 8)
# --------------------------------------------------------------------------------------
def pg0(root: Path = ROOT, pins=ARCHIVED_PINS, reader: Callable[[str, str], bytes] = None) -> dict:
    """Every imported file at its pinned SHA-256 or blob: v1.21's CODE_PINS (v1.10, v1.11, v1.20, config) through
    v1.21's own verify_code_pins; v1.21's scorer (LOCK_MANIFEST_v1_21); v1.16's blob (checked when v1.21's scorer
    is imported); v1.19's and Paper A's blobs (load_v119_tiers); and every section-15 input at its SHA-256. A
    mismatch halts (section 8). v1.21's t5 files are checked against Stage J's record in load_v121_outputs."""
    reader = reader or (lambda ref, path: git_show(ref, path, root))
    rec = {"code": v121(T().verify_code_pins, root), "v1_33_scorer_imports": M.check_pins()}
    M.load_v119_tiers(root)
    rec["v1_19_tiers"] = {"v1.19 scorer blob": M.V119_BLOB, "Paper A scorer blob": M.V112_BLOB}
    files = {}
    for ref, path, want in pins:
        got = sha256_bytes(reader(ref, path))
        if got != want:
            raise Halt(f"PG0: {path} at {ref} has SHA-256 {got[:12]}..., pinned {want[:12]}...")
        files[f"{ref}:{path}"] = got
    rec["archived_inputs"] = files
    rec["passes"] = True
    return rec


# --------------------------------------------------------------------------------------
# Loader of v1.21's outputs (section 2, "Windows and judge outcomes"; section 7 steps 2 and 4)
# --------------------------------------------------------------------------------------
def read_unit_structure(data: bytes) -> Dict[str, dict]:
    """unit_id -> the structural columns of a v1.11-format unit table (UNIT_STRUCT_COLS only; no text, question
    or judge column is kept)."""
    csv.field_size_limit(10**9)
    out = {}
    for r in csv.DictReader(io.StringIO(data.decode("utf-8"))):
        missing = [c for c in UNIT_STRUCT_COLS if c not in r]
        if missing:
            raise Halt(f"unit table lacks columns {missing}")
        u = {c: r[c] for c in UNIT_STRUCT_COLS}
        if u["unit_id"] in out:
            raise Halt(f"duplicate unit_id {u['unit_id']} in the unit table")
        out[u["unit_id"]] = u
    return out


def join_frames(rows: List[dict], units: Dict[str, dict], cmap: Dict[str, Dict[str, str]],
                wave: str) -> Tuple[Dict[str, str], Dict[str, str], dict]:
    """Each canonical row joined to its unit by unit_id; returns (answer_id -> channel, answer_id -> frame, MC_Channel
    record). Halts if a row has no unit, if the unit's answer, category or wave differ from the row's, if an answer's
    windows name two frames, or if a frame is outside the channel map (MC_Channel, VOID)."""
    ach, afr = {}, {}
    for r in rows:
        u = units.get(r["unit_id"])
        if u is None:
            raise Halt(f"{wave}: row {r['unit_id']} has no unit in the unit table")
        if u["answer_id"] != r["answer_id"] or u["category"] != r["category"] or u["wave"] != wave:
            raise Halt(f"{wave}: unit {r['unit_id']} disagrees with its row (answer, category or wave)")
        fr = u["frame"]
        if afr.setdefault(r["answer_id"], fr) != fr:
            raise Halt(f"MC_Channel: answer {r['answer_id']} has windows of two frames")
        ach[r["answer_id"]] = M.channel_of(cmap, r["category"], fr)
    per = defaultdict(lambda: {"answers": Counter(), "frames": defaultdict(set)})
    cat_of = {r["answer_id"]: r["category"] for r in rows}
    for a, ch in ach.items():
        per[cat_of[a]]["answers"][ch] += 1
        per[cat_of[a]]["frames"][ch].add(afr[a])
    mc = {c: {"answers_with_a_judged_window": {ch: int(v["answers"].get(ch, 0)) for ch in M.CHANNELS},
              "questions": {ch: sorted(v["frames"].get(ch, set())) for ch in M.CHANNELS},
              "full": all(v["answers"].get(ch, 0) == 27 and len(v["frames"].get(ch, ())) == 3 for ch in M.CHANNELS)}
          for c, v in sorted(per.items())}
    return ach, afr, {"wave": wave, "per_category": mc, "halted": False}


def load_v121_outputs(out_dir: Path, unit_dirs: Optional[Dict[str, Path]] = None,
                      cmap: Optional[Dict[str, Dict[str, str]]] = None,
                      t4_units_pin: Optional[str] = None) -> dict:
    """v1.21's Stage J and Stage C files from `out_dir` (v1.21's own read_stage_j checks the two unit-outcome tables
    against Stage J's recorded SHA-256), and each wave's unit table from the folder Stage J recorded (or
    `unit_dirs[wave]`), checked against Stage J's units_sha256 (and, at t4, against v1.21's T4 pin). Returns the
    parsed rows, the answer-to-channel and answer-to-frame maps, MC_Channel's counts and every file's SHA-256."""
    Tm = T()
    out_dir = Path(out_dir)
    sj, waves = v121(Tm.read_stage_j, out_dir)
    vp = out_dir / Tm.VERDICTS_NAME
    if not vp.exists():
        raise Halt("v1.21's Stage C record (v1_21_verdicts.json) is not written: the run condition can't be read")
    vd = json.loads(vp.read_text(encoding="utf-8"))
    inputs = sj.get("inputs")
    if not isinstance(inputs, dict) or not all(w in inputs for w in WAVES):
        raise Halt("Stage J holds no inputs record (inputs.t4, inputs.t5)")
    cmap = cmap or M.load_channel_map()
    pin4 = t4_units_pin or Tm.T4_PINS["units_sha256"]
    res = {"stage_j": sj, "verdicts": vd, "waves": waves, "rows": {}, "answer_channel": {}, "answer_frame": {},
           "units": {}, "MC_Channel": {},
           "files": {"stage_j_sha256": M.sha256_file(out_dir / Tm.STAGE_J_NAME),
                     "v1_21_verdicts_sha256": M.sha256_file(vp),
                     "unit_outcomes_sha256": dict(sj["unit_outcomes_sha256"])}}
    for wn in WAVES:
        d = Path((unit_dirs or {}).get(wn) or inputs[wn]["dir"])
        up = d / Tm.WAVE_FILES[wn][0]
        if not up.exists():
            raise Halt(f"{wn}: missing unit table {up}")
        data = up.read_bytes()
        h = sha256_bytes(data)
        if h != inputs[wn]["units_sha256"]:
            raise Halt(f"{wn}: unit table differs from Stage J's units_sha256")
        if wn == "t4" and h != pin4:
            raise Halt("t4: unit table differs from v1.21's T4 pin (section 4.1 of v1.21)")
        units = read_unit_structure(data)
        rows = waves[wn].rows
        ach, afr, mc = join_frames(rows, units, cmap, wn)
        res["rows"][wn], res["answer_channel"][wn], res["answer_frame"][wn] = rows, ach, afr
        res["units"][wn], res["MC_Channel"][wn] = units, mc
        res["files"][f"units_{wn}_sha256"] = h
    return res


def read_canonical_added(units_csv: bytes, outcomes_csv: bytes, pinned: Dict[str, str],
                         cmap: Dict[str, Dict[str, str]]) -> dict:
    """Choice 7: the added windows enter only as a pinned record. READING: v1.32's frozen record is
    turned into canonical rows with v1.21's own build_unit_rows (v1.32's code); this study reads that canonical
    unit-outcome table and its unit table, each at the SHA-256 pinned in DEVIATIONS before scoring, and splits them
    by wave."""
    got = {"units_sha256": sha256_bytes(units_csv), "outcomes_sha256": sha256_bytes(outcomes_csv)}
    for k, v in got.items():
        if pinned.get(k) != v:
            raise Halt(f"added windows: {k} differs from the pin recorded in DEVIATIONS")
    units = read_unit_structure(units_csv)
    rows = v121(T().parse_unit_rows, outcomes_csv.decode("utf-8"))
    out = {"rows": {w: [] for w in WAVES}, "answer_channel": {w: {} for w in WAVES},
           "answer_frame": {w: {} for w in WAVES}, "files": got}
    for wn in WAVES:
        rw = [r for r in rows if r["wave"] == wn]
        ach, afr, _ = join_frames(rw, units, cmap, wn)
        out["rows"][wn], out["answer_channel"][wn], out["answer_frame"][wn] = rw, ach, afr
    return out


def merge_added(loaded: dict, added: Optional[dict]) -> dict:
    """The waves' rows with the pinned added windows joined (choice 7); without a record, the rows unchanged and the
    added windows counted as UNJUDGED elsewhere (MC_Added). An added row may not repeat a stored (answer, brand)."""
    if added is None:
        return {"rows": dict(loaded["rows"]), "answer_channel": dict(loaded["answer_channel"]),
                "answer_frame": dict(loaded["answer_frame"]), "n_added": {w: 0 for w in WAVES}}
    res = {"rows": {}, "answer_channel": {}, "answer_frame": {}, "n_added": {}}
    for wn in WAVES:
        seen = {(r["answer_id"], r["brand"]) for r in loaded["rows"][wn]}
        dup = [(r["answer_id"], r["brand"]) for r in added["rows"][wn] if (r["answer_id"], r["brand"]) in seen]
        if dup:
            raise Halt(f"added windows repeat stored windows at {wn}: {dup[:3]}")
        ach = dict(loaded["answer_channel"][wn])
        afr = dict(loaded["answer_frame"][wn])
        for a, ch in added["answer_channel"][wn].items():
            if ach.setdefault(a, ch) != ch or afr.setdefault(a, added["answer_frame"][wn][a]) != added["answer_frame"][wn][a]:
                raise Halt(f"added window's answer {a} has another frame than its stored windows")
        res["rows"][wn] = list(loaded["rows"][wn]) + list(added["rows"][wn])
        res["answer_channel"][wn], res["answer_frame"][wn] = ach, afr
        res["n_added"][wn] = len(added["rows"][wn])
    return res


# --------------------------------------------------------------------------------------
# Run condition (header, section 4.4 case 1, section 7 step 1)
# --------------------------------------------------------------------------------------
def run_condition(verdicts: dict, deviations_text: str = "", decision_entry: Optional[str] = None) -> Tuple[bool, str]:
    """Runs iff v1.21's GATE is PASS, or a DEVIATIONS entry named by `decision_entry` records Pablo's decision to run
    (READING: the entry's heading starts '## Entry <id>' and its text contains 'decision to run')."""
    g = verdicts.get("GATE")
    if g == "PASS":
        return True, "v1.21 GATE = PASS"
    if decision_entry is not None:
        lines = deviations_text.split("\n")
        head = f"## Entry {decision_entry}"
        for i, ln in enumerate(lines):
            if ln.startswith(head) and (len(ln) == len(head) or not ln[len(head)].isalnum()):
                body = []
                for nxt in lines[i + 1:]:
                    if nxt.startswith("## Entry "):
                        break
                    body.append(nxt)
                if "decision to run" in (ln + "\n" + "\n".join(body)):
                    return True, f"v1.21 GATE = {g}; Pablo's decision to run recorded in DEVIATIONS Entry {decision_entry}"
        return False, f"v1.21 GATE = {g}; DEVIATIONS Entry {decision_entry} records no decision to run"
    return False, f"v1.21 GATE = {g}; no recorded decision to run"


# --------------------------------------------------------------------------------------
# PG1: TONE reproduction (section 8)
# --------------------------------------------------------------------------------------
def pg1(loaded: dict, tol_value: float = 1e-9, tol_rho: float = 1e-12) -> dict:
    """Whole-wave TONE at t4 and t5 recomputed with v1.21's own measure() on v1.21's rows (locked coder, J1, floor 6,
    prior 1, v1.10's rounding) equals Stage J's published TONE for every rated unit (|difference| <= 1e-9, same
    rated sets), and rho_w(TONE_t4, TONE_t5) over the units rated at both equals Stage C's H4 rho (and its n)."""
    Tm = T()
    sj, vd = loaded["stage_j"], loaded["verdicts"]
    rec = {"waves": {}, "passes": True}
    mine = {}
    for wn in WAVES:
        m = Tm.measure(loaded["waves"][wn], "TONE")
        mine[wn] = m
        pub = sj["values"][wn]["TONE"]
        a = {f"{c}|{b}": v["value"] for (c, b), v in m.items() if v["rated"]}
        b = {k: v["value"] for k, v in pub.items() if v.get("rated")}
        same_set = set(a) == set(b)
        diff = max((abs(a[k] - b[k]) for k in set(a) & set(b)), default=0.0)
        ok = same_set and diff <= tol_value
        rec["waves"][wn] = {"rated_recomputed": len(a), "rated_published": len(b), "same_rated_set": same_set,
                            "max_abs_difference": diff, "passes": ok}
        rec["passes"] &= ok
    U4, U5 = mine["t4"], mine["t5"]
    ks = sorted(k for k in U4 if U4[k]["rated"] and k in U5 and U5[k]["rated"])
    res = Tm.ptest([U4[k]["value"] for k in ks], [U5[k]["value"] for k in ks], [k[0] for k in ks],
                   Tm.Draws(0, 0, 0), boot=False)
    h4 = vd["H4_Retest_t4_t5"]
    rho_ok = (math.isfinite(res["rho"]) and h4.get("rho") is not None and abs(res["rho"] - float(h4["rho"])) <= tol_rho
              and int(res["n"]) == int(h4["n"]))
    rec["H4"] = {"rho_recomputed": res["rho"], "rho_published": h4.get("rho"), "n_recomputed": int(res["n"]),
                 "n_published": h4.get("n"), "passes": rho_ok}
    rec["passes"] &= rho_ok
    return rec


# --------------------------------------------------------------------------------------
# PG2: channel map (section 8)
# --------------------------------------------------------------------------------------
def pg2(map_record: dict, structures: Dict[str, Dict[str, dict]]) -> dict:
    """The map covers exactly the 30 Phase B question ids of v0.42's probe file (its record names the probe file's
    SHA-256), three per channel per category; every F-block frame of each wave's unit table maps to Q or C."""
    m = map_record["map"]
    map_ok = (map_record.get("source_sha256") == PROBES_SHA256 and map_record.get("n_frames") == 30
              and sorted(m) == ["v0.19", "v0.20", "v0.21", "v0.22", "v0.23"]
              and all(sorted(v.values()) == ["C", "C", "C", "Q", "Q", "Q"] for v in m.values()))
    rec = {"map": {"passes": map_ok, "source_sha256": map_record.get("source_sha256")}, "waves": {}}
    ok = map_ok
    for wn, units in structures.items():
        frames = defaultdict(set)
        unmapped = []
        for u in units.values():
            if u["block"] != "F":
                continue
            frames[u["category"]].add(u["frame"])
            if u["frame"] not in m.get(u["category"], {}):
                unmapped.append((u["category"], u["frame"]))
        w_ok = not unmapped
        rec["waves"][wn] = {"frames_per_category": {c: sorted(v) for c, v in sorted(frames.items())},
                            "unmapped": sorted(set(unmapped)), "passes": w_ok}
        ok &= w_ok
    rec["passes"] = ok
    return rec


# --------------------------------------------------------------------------------------
# PG4: Presence (section 8)
# --------------------------------------------------------------------------------------
def _rows_by_key(data: bytes) -> Dict[Tuple[str, str], dict]:
    out = {}
    for r in csv.DictReader(io.StringIO(data.decode("utf-8"))):
        out[(r["substrate"], r["brand"])] = r
    return out


def pg4(verdicts: dict, locked_table: bytes, sq_table: bytes, touched=TOUCHED_BY_CORRECTION) -> dict:
    """`P_t5_S0` of the locked table is the file v1.21's Stage C pinned (same SHA-256); the corrected table has the
    same units and differs from the locked one only in the rows the correction touches. READING: a row
    outside the touched set that differs is listed and doesn't fail the gate (section 8: 'any other difference is
    listed'); a different SHA-256, a different unit set or a missing P column fails it. Run after the lock only."""
    h = sha256_bytes(locked_table)
    pinned = (verdicts.get("inputs") or {}).get("t5_presence_sha256")
    A, B = _rows_by_key(locked_table), _rows_by_key(sq_table)
    cols_ok = all("P_t5_S0" in r and "P_t4_S0" in r for r in list(A.values())[:1] + list(B.values())[:1])
    same_units = set(A) == set(B)
    differing = sorted(k for k in set(A) & set(B) if A[k] != B[k])
    other = [k for k in differing if k not in touched]
    return {"locked_sha256": h, "pinned_by_v1_21_stage_c": pinned, "sha_matches": h == pinned,
            "same_units": same_units, "p_columns_present": cols_ok,
            "differing_rows": [f"{c}|{b}" for c, b in differing],
            "other_differences_listed": [f"{c}|{b}" for c, b in other],
            "passes": bool(h == pinned and same_units and cols_ok)}


# --------------------------------------------------------------------------------------
# PG5: records name their inputs (section 8)
# --------------------------------------------------------------------------------------
def _is_sha(x) -> bool:
    return isinstance(x, str) and len(x) == 64 and all(c in "0123456789abcdef" for c in x)


def pg5(map_record: dict, verdict_inputs: Dict[str, str], added_pins: Optional[Dict[str, str]] = None,
        required: Tuple[str, ...] = ("stage_j_sha256", "v1_21_verdicts_sha256", "units_t4_sha256",
                                     "units_t5_sha256", "channel_map_sha256", "presence_sq_sha256",
                                     "presence_locked_sha256")) -> dict:
    """The channel-map record names its source's SHA-256; a pinned added-window record names its unit table's and
    outcome table's SHA-256; the verdict file's inputs name a SHA-256 for every required input."""
    cm = _is_sha(map_record.get("source_sha256"))
    ad = added_pins is None or (_is_sha(added_pins.get("units_sha256")) and _is_sha(added_pins.get("outcomes_sha256")))
    missing = [k for k in required if not _is_sha(verdict_inputs.get(k))]
    return {"channel_map_names_source": cm, "added_record_names_inputs": ad, "verdict_inputs_missing": missing,
            "passes": bool(cm and ad and not missing)}


# --------------------------------------------------------------------------------------
# Exactly once (section 7) and the NOT RUN record (section 4.4, case 1)
# --------------------------------------------------------------------------------------
def tag_on_origin(tag: str = PREREG_TAG_V133, root: Path = ROOT, remote: str = "origin") -> bool:
    r = subprocess.run(["git", "-C", str(root), "ls-remote", "--tags", remote, f"refs/tags/{tag}"],
                       capture_output=True, text=True)
    return r.returncode == 0 and f"refs/tags/{tag}" in r.stdout


def head_commit(root: Path = ROOT) -> str:
    r = subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"], capture_output=True, text=True)
    return r.stdout.strip()


def scorer_matches_manifest(root: Path = ROOT) -> Tuple[bool, str, str]:
    """Section 7, 'Code written after the lock': the frozen scorer's SHA-256 against the lock manifest's line."""
    want = None
    for ln in (root / MANIFEST_REL).read_text(encoding="utf-8").splitlines():
        parts = ln.split()
        if len(parts) == 2 and parts[1] == SCORER_REL:
            want = parts[0]
    got = M.sha256_file(root / SCORER_REL)
    return bool(want is not None and got == want), got, str(want)


def begin_scoring(out_dir: Path, inputs_sha256: Dict[str, str], condition: Tuple[bool, str],
                  tag_check: Callable[[str], bool] = tag_on_origin, commit: Callable[[], str] = head_commit,
                  now: Callable[[], str] = _now,
                  scorer_check: Callable[[], Tuple[bool, str, str]] = scorer_matches_manifest) -> dict:
    """Section 7, 'Exactly once': refuses unless the tags v1.33-prereg-r1 and v1.33-kit-complete are on origin,
    the scorer's SHA-256 equals the lock manifest's, the run condition holds (v1.21's GATE PASS or Pablo's
    recorded decision), and neither SCORED_ONCE nor the verdict file exists; then writes SCORED_ONCE (commit,
    start time, every input's SHA-256) before any statistic. A crash after this is a DEVIATIONS entry, never a
    silent re-run."""
    out_dir = Path(out_dir)
    for tag in REQUIRED_TAGS:
        if not tag_check(tag):
            raise Halt(f"REFUSED: tag {tag} is not on origin (score only after the lock and the kit's completion)")
    s_ok, s_got, s_want = scorer_check()
    if not s_ok:
        raise Halt(f"REFUSED: scorer SHA-256 {s_got[:12]}... differs from the lock manifest's {s_want[:12]}...")
    ok, reason = condition
    if not ok:
        raise Halt(f"REFUSED (NOT RUN): {reason}; write the NOT RUN record instead")
    if (out_dir / SCORED_ONCE_NAME).exists() or (out_dir / VERDICTS_V133).exists():
        raise Halt("REFUSED: v1.33 has been scored once already")
    bad = [k for k, v in inputs_sha256.items() if not _is_sha(v)]
    if bad:
        raise Halt(f"REFUSED: inputs without a SHA-256: {bad}")
    rec = {"phase": M.PHASE_ID, "commit": commit(), "start_utc": now(), "run_condition": reason,
           "inputs_sha256": dict(sorted(inputs_sha256.items()))}
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / SCORED_ONCE_NAME).write_text(json.dumps(rec, indent=2) + "\n", encoding="utf-8")
    return rec


def write_not_run(out_dir: Path, reason: str, inputs_sha256: Dict[str, str], now: Callable[[], str] = _now) -> dict:
    """Section 4.4 case 1: the study verdict NOT RUN, with its reason; nothing is scored (a DEVIATIONS entry records
    it). Refuses if a verdict file exists."""
    out_dir = Path(out_dir)
    if (out_dir / VERDICTS_V133).exists():
        raise Halt("REFUSED: a v1.33 verdict file exists")
    rec = {"phase": M.PHASE_ID, "STUDY_VERDICT": "NOT RUN", "reason": reason, "written_utc": now(),
           "inputs_sha256": dict(sorted(inputs_sha256.items()))}
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / VERDICTS_V133).write_text(json.dumps(rec, indent=2) + "\n", encoding="utf-8")
    return rec
