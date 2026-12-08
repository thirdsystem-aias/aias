"""Synthetic fixtures for the v1.33 kit tests, shaped like v1.21's real outputs and built with v1.21's own writers
(write_stage_j, stage_j_core, read_stage_j, stage_c_core, _write_json). No real data is read.

Layout written under a temporary folder (V133_TEST_TMP if set, else the system's temporary folder):
  t4/prereg/units_v1_15.csv, t5/prereg/units_v1_21.csv  (v1.11-format unit tables: structural columns + filler)
  out/unit_outcomes_t4_v1_21.csv, out/unit_outcomes_t5_v1_21.csv, out/stage_j_v1_21.json, out/v1_21_verdicts.json
Answer ids carry no wave (as in the real unit tables), so the same id occurs at t4 and t5.
"""
import csv
import hashlib
import io
import json
import os
import tempfile
from pathlib import Path

import numpy as np

import score_v1_33 as M

CATS = ["v0.19", "v0.20", "v0.21", "v0.22", "v0.23"]
MODELS = [("claude-fable-5-2", "anthropic"), ("gpt-6-astra", "openai"), ("gemini-4-argon", "google")]
ROLES = {"J1": "claude-opus-5-5", "J2": "gpt-6.1-sol"}
UNIT_HEADER = ["unit_id", "block", "set", "panel", "wave", "category", "category_label", "brand", "brand_display",
               "model", "provider", "frame", "channel", "run_idx", "answer_id", "unit_type", "question", "text",
               "chars", "request_chars", "cut", "bare", "judged", "j2", "selfcon", "human"]


def tmp_root() -> Path:
    base = os.environ.get("V133_TEST_TMP")
    if base:
        Path(base).mkdir(parents=True, exist_ok=True)
    return Path(tempfile.mkdtemp(prefix="v133_", dir=base or None))


def view(v):
    T = M._v121()
    return {"status": T.VALID, "valence": int(v), "evaluative": True, "refers": True}


def valence_fn_random(seed, n_brands, lean_sd=0.8, noise=0.7):
    rng = np.random.default_rng(seed)
    level = {(c, f"B{b}"): float(rng.standard_normal()) for c in CATS for b in range(n_brands)}
    lean = {(c, f"B{b}"): float(lean_sd * rng.standard_normal()) for c in CATS for b in range(n_brands)}

    def f(rng2, wave, cat, frame, ch, brand):
        s = 0.5 if ch == "C" else -0.5
        x = level[(cat, brand)] + s * lean[(cat, brand)] + noise * rng2.standard_normal()
        return int(np.clip(np.rint(x), -2, 2))
    return f, level


def make_wave(seed, wave, valence, n_brands=6, per_answer=4, cmap=None, cats=CATS, skip=None):
    """Canonical rows (every role filled) and unit-structure dicts for one wave: per category 6 questions x 3 models x
    3 runs. valence(rng, wave, cat, frame, channel, brand) -> int in -2..2. skip(cat, frame, channel) -> True drops
    that question's answers (empty channel cases)."""
    cmap = cmap or M.load_channel_map()
    rng = np.random.default_rng(seed)
    rows, units = [], []
    for cat in cats:
        for frame, ch in sorted(cmap[cat].items()):
            if skip and skip(cat, frame, ch):
                continue
            for model, prov in MODELS:
                for run in (1, 2, 3):
                    aid = f"{cat}|{frame}|{model}|r{run}"
                    picks = sorted(rng.choice(n_brands, min(per_answer, n_brands), replace=False))
                    for b in picks:
                        brand = f"B{b}"
                        v1 = valence(rng, wave, cat, frame, ch, brand)
                        v2 = int(np.clip(v1 + rng.integers(-1, 2) * (rng.random() < 0.2), -2, 2))
                        uid = f"{wave}|{aid}|{brand}"
                        rows.append({"unit_id": uid, "wave": wave, "category": cat, "brand": brand, "answer_id": aid,
                                     "model": model, "provider": prov, "J1": view(v1), "J2": view(v2),
                                     "J1att": view(v1), "J2att": view(v2),
                                     "J1rep": {"status": None, "valence": None}, "J2rep": {"status": None, "valence": None}})
                        units.append({"unit_id": uid, "block": "F", "set": f"F {wave} {cat}", "panel": "N3", "wave": wave,
                                      "category": cat, "category_label": cat, "brand": brand, "brand_display": brand,
                                      "model": model, "provider": prov, "frame": frame, "channel": "",
                                      "run_idx": str(run), "answer_id": aid, "unit_type": "F", "question": "(synthetic)",
                                      "text": "(synthetic)", "chars": "10", "request_chars": "10", "cut": "0",
                                      "bare": "0", "judged": "1", "j2": "1", "selfcon": "0", "human": "0"})
    return rows, units


def unit_table_bytes(units) -> bytes:
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=UNIT_HEADER, lineterminator="\n")
    w.writeheader()
    for u in units:
        w.writerow(u)
    return buf.getvalue().encode("utf-8")


def build_v121_outputs(seed=133900, n_brands=6, draws=9, valence=None):
    """Writes a v1.21-shaped output folder with v1.21's own functions; returns paths, hashes and the synthetic P."""
    T = M._v121()
    root = tmp_root()
    valence = valence or valence_fn_random(seed, n_brands)[0]
    r4, u4 = make_wave(seed + 1, "t4", valence, n_brands)
    r5, u5 = make_wave(seed + 2, "t5", valence, n_brands)
    dirs, shas = {}, {}
    for wn, units in (("t4", u4), ("t5", u5)):
        d = root / wn
        p = d / T.WAVE_FILES[wn][0]
        p.parent.mkdir(parents=True, exist_ok=True)
        b = unit_table_bytes(units)
        p.write_bytes(b)
        dirs[wn], shas[wn] = d, hashlib.sha256(b).hexdigest()
    out = root / "out"
    D = T.Draws(draws, draws, draws)
    extra = {"inputs": {wn: {"dir": str(dirs[wn]), "units_sha256": shas[wn]} for wn in ("t4", "t5")},
             "roles_t4": ROLES}
    T.write_stage_j(out, {"t4": r4, "t5": r5}, lambda ws: T.stage_j_core(ws, ROLES, D, extra))
    sj, waves = T.read_stage_j(out)
    rng = np.random.default_rng(seed + 3)
    P = {wn: {(c, f"B{b}"): float(rng.normal()) for c in CATS for b in range(n_brands)} for wn in ("t4", "t5")}
    C = {wn: {(c, f"B{b}"): float(rng.normal()) for c in CATS for b in range(n_brands)} for wn in ("t4", "t5")}
    doc = T.stage_c_core(waves, P, C, ROLES, D, sj, misses={}, sensitivities=False)
    locked = presence_table_bytes(P)
    doc["inputs"] = {"stage_j_sha256": M.sha256_file(out / T.STAGE_J_NAME),
                     "t5_presence_sha256": hashlib.sha256(locked).hexdigest()}
    T._write_json(out / T.VERDICTS_NAME, doc)
    return {"root": root, "out": out, "dirs": dirs, "units_sha256": shas, "rows": {"t4": r4, "t5": r5},
            "units": {"t4": u4, "t5": u5}, "P": P, "presence_locked": locked}


def presence_table_bytes(P, override=None):
    """A v0.45-shaped unit table (substrate, brand, ..., P_t4_S0, P_t5_S0) from synthetic P."""
    cols = ["substrate", "brand", "pi_t4_S0", "pi_t4_S1", "pi_t5_S0", "pi_t5_S1", "phi_t4_S0", "phi_partition_t4_S0",
            "phi_t5_S0", "phi_partition_t5_S0", "P_t4_S0", "P_t5_S0"]
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(cols)
    for (c, b) in sorted(P["t5"]):
        p4, p5 = P["t4"][(c, b)], P["t5"][(c, b)]
        if override and (c, b) in override:
            p5 = override[(c, b)]
        w.writerow([c, b, "", "", "", "", "", "", "", "", f"{p4:.6f}", f"{p5:.6f}"])
    return buf.getvalue().encode("utf-8")
