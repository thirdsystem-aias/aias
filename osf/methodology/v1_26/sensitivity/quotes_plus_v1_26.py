#!/usr/bin/env python3
"""
quotes_plus_v1_26.py - AIAS(TM) v1.26 coding sensitivity S-Q+ (DEVIATIONS Entry 3, in
osf/methodology/v1_26/postlock/DEVIATIONS_continued_v1_26.md). NOT part of the locked pipeline: v1.26's registered coding
and its one registered scoring run (outputs/v126_verdicts.json) stay primary. This wrapper imports score_v1_26.py (and
through it Paper A's score_v1_12.py and v0.42's coder) unchanged, checks each against its pin, never takes the --run
path, never writes outside osf/methodology/v1_26/sensitivity/ and refuses to overwrite. No model call, no network
(local git only).

Entry 3, step by step:
 (1) Text map: normalize_sq_plus below (NFC, six apostrophe forms -> U+0027, four typographic hyphens -> U+002D), on
     the `text` field of a copy of every record and nothing else. Fifteen other characters are counted, not mapped.
 (2) Both waves, one map: v1.26's v126_raw.jsonl and Paper A's v112_raw.jsonl (SHA-256 e23b6652...6c11).
 (3) Coding: score_v1_26.run_code (Paper A's --code, v0.42's coder) on the mapped copies. Paper A check 1: Paper A's
     mapped mentions table has SHA-256 c7b8272c...ebf3 (the program's S-Q table, commit 779da4c).
 (4) Scoring: score_v1_26.score, unchanged, with the module variable A_CODED set to Paper A's S-Q coded folder for the
     sensitivity runs only. Paper A check 2: Paper A's N3 Cov* recomputed from that folder equals
     v112_unit_table_SQ.csv (779da4c; SHA-256 7f206a3c...fcab8) column cov_star_N3 for all 112 units (rated status
     exact, |diff| < 0.01).
 (5) Once, after the registered run. Reproduction first: re-code and re-score without the map (scratch only) and
     compare with the registered files (coded cells and every label exact; numbers |registered - reproduced| < 0.01).
 (6) Two-character map of v1.12 Entry 2 (quotes_v1_12.py at 779da4c: U+2019, U+2018 -> U+0027): both waves are coded
     with it; cells that differ between that coding and S-Q+ are counted per wave. If at least 1 in either wave, the
     two-character map is also scored once (v126_verdicts_SQ.json, v126_unit_table_SQ.csv), else nothing more.
 (7) This file and its synthetic tests are committed, with their SHA-256 in Entry 3, before the real run; the real
     run refuses unless Entry 3 at HEAD names this file's and the tests' SHA-256.

Outputs (sensitivity/): SQPLUS_ONCE_v1_26.json (marker, written first), mapped/ (four mapped copies), coded_SQplus/
{v126,paperA}/, coded_SQ/{v126,paperA}/, v126_verdicts_SQplus.json, v126_unit_table_SQplus.csv,
sqplus_cells_v1_26.csv, sqplus_record_v1_26.json and, under (6) only, v126_verdicts_SQ.json and v126_unit_table_SQ.csv.
"""
from __future__ import annotations

import argparse
import collections
import csv
import hashlib
import json
import math
import platform
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]                       # <repo>/osf/methodology/v1_26/sensitivity -> <repo>
sys.path.insert(0, str(ROOT / "osf/methodology/v1_26/scripts"))
import score_v1_26 as S  # noqa: E402  (locked; imported unchanged)

A = S.A

# BEGIN SQ_PLUS (DEVIATIONS Entry 3 step (1), exactly)
import unicodedata

SQ_APOSTROPHES = (0x2019, 0x2018, 0x02BC, 0x201B, 0x2032, 0xFF07)   # -> U+0027
SQ_HYPHENS = (0x2010, 0x2011, 0x2012, 0x2013)                       # -> U+002D
SQ_TABLE = {**{c: 0x27 for c in SQ_APOSTROPHES}, **{c: 0x2D for c in SQ_HYPHENS}}

def normalize_sq_plus(text: str) -> str:
    return unicodedata.normalize("NFC", text).translate(SQ_TABLE)
# END SQ_PLUS

# The program's S-Q (v1.12 Entry 2; quotes_v1_12.py at 779da4c), copied: U+2019 and U+2018 -> U+0027, nothing else.
QUOTE_MAP = {"’": "'", "‘": "'"}
_SQ_TABLE = str.maketrans(QUOTE_MAP)


def normalize_sq(text: str) -> str:
    return text.translate(_SQ_TABLE)


COUNTED = (0x00AD, 0x2014, 0x2015, 0x2212, 0x2043, 0xFE63, 0xFF0D, 0x00B4, 0x0060, 0x2035,
           0x200B, 0x200C, 0x200D, 0x2060, 0xFEFF)            # counted per answer, never mapped
MAPPED = SQ_APOSTROPHES + SQ_HYPHENS
REPRO_TOL = 0.01
IGNORED_LEAVES = (r"^\.inputs\.raw$",)

V126 = ROOT / "osf/methodology/v1_26"
V112 = ROOT / "osf/methodology/v1_12"
SQ_COMMIT = "779da4cb89948ed65b72e9a210f5dd40b0372812"
PINS = {
    "v126_raw_sha256": "ecfe12be669496fc443933cccbba5e5664acba6219d1e03d2ddd3a2657b49c32",
    "v112_raw_sha256": "e23b66526b8e745a1d59098c2389daefbd07cc40e6bd271424a0eb7117106c11",
    "paper_a_primary_mentions_sha256": "f40dfd27ff9a192d382b893e2bd67a7c8bef262bbfe90ea655c70a7bc211f006",
    "sq_mentions_sha256": "c7b8272c3eba0f90753e15903a9f563d957983d387f00f80989d83505333ebf3",
    "sq_unit_table_sha256": "7f206a3ced7474720facbc9525b539c65ecbb54445a0dbd6894de909658fcab8",
    "sq_unit_table_path": "osf/methodology/v1_12/sensitivity/v112_unit_table_SQ.csv",
    "quotes_v1_12_path": "osf/methodology/v1_12/sensitivity/quotes_v1_12.py",
    "anchor_deviations_sha256": "b08cc7eee11fb537fd62191b4ad29b5f363a8e26d30d3131d1fa399e34800e27",
    "postlock": "osf/methodology/v1_26/postlock/DEVIATIONS_continued_v1_26.md",
}
OUT_DIR = V126 / "sensitivity"
MARKER = "SQPLUS_ONCE_v1_26.json"
OUTPUTS = {"marker": MARKER, "mapped": "mapped", "coded_plus": "coded_SQplus", "coded_sq": "coded_SQ",
           "verdicts_plus": "v126_verdicts_SQplus.json", "table_plus": "v126_unit_table_SQplus.csv",
           "cells": "sqplus_cells_v1_26.csv", "record": "sqplus_record_v1_26.json",
           "verdicts_sq": "v126_verdicts_SQ.json", "table_sq": "v126_unit_table_SQ.csv"}
TESTS = ["H33_Retest", "H33_W1", "H33_W2", "H33_Sep_W1", "H33_Sep_W2", "H33_NF_W1", "H33_NF_W2"]


class Refused(RuntimeError):
    pass


def _now():
    return datetime.now(timezone.utc).isoformat()


def sha256_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def function_source():
    """The text between the BEGIN SQ_PLUS / END SQ_PLUS lines of this file (its SHA-256 goes to the record)."""
    lines = Path(__file__).read_text(encoding="utf-8").splitlines(keepends=True)
    i = next(k for k, ln in enumerate(lines) if ln.startswith("# BEGIN SQ_PLUS"))
    j = next(k for k, ln in enumerate(lines) if ln.startswith("# END SQ_PLUS"))
    return "".join(lines[i + 1:j])


def _git(*args, binary=False):
    r = subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, timeout=120)
    if r.returncode != 0:
        return None
    return r.stdout if binary else r.stdout.decode("utf-8").strip()


# --------------------------------------------------------------------------- step (1): map copies, counts
def map_records(records, fn):
    """Copies with fn applied to `text` (only when it is a string); the inputs are not modified."""
    return [dict(r, text=fn(r["text"])) if isinstance(r.get("text"), str) else dict(r) for r in records]


def check_text_only(orig, mapped):
    """Each mapped record differs from its raw record in the `text` field only; returns the number of texts changed."""
    if len(orig) != len(mapped):
        raise Refused("mapped copy has a different number of records")
    changed = 0
    for a, b in zip(orig, mapped):
        if set(a) != set(b) or any(a[k] != b[k] for k in a if k != "text"):
            raise Refused(f"mapped record {a.get('call_id')} differs outside the text field")
        changed += a.get("text") != b.get("text")
    return changed


def write_jsonl(records, path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records), encoding="utf-8")
    return path


def _arm(rec, wave):
    if wave == "PaperA":
        return "PaperA"
    return rec.get("arm") or (rec.get("probe_id") or "").split("-")[0]


def char_counts(records, wave):
    """Over deduplicated answered calls: per character (mapped and counted), the number of answers holding it, by
    model and arm; and the answers changed by NFC alone."""
    per = {f"U+{c:04X}": collections.Counter() for c in MAPPED + COUNTED}
    nfc = collections.Counter()
    n = collections.Counter()
    for r in A.dedupe_calls(records):
        if not A.is_answered(r):
            continue
        key = f"{r.get('model_requested')}|{_arm(r, wave)}"
        n[key] += 1
        t = r["text"]
        for c in MAPPED + COUNTED:
            if chr(c) in t:
                per[f"U+{c:04X}"][key] += 1
        if unicodedata.normalize("NFC", t) != t:
            nfc[key] += 1
    return {"answers": dict(sorted(n.items())),
            "mapped": {k: {"total": sum(v.values()), "by_model_arm": dict(sorted(v.items()))}
                       for k, v in per.items() if int(k[2:], 16) in MAPPED},
            "counted_not_mapped": {k: {"total": sum(v.values()), "by_model_arm": dict(sorted(v.items()))}
                                   for k, v in per.items() if int(k[2:], 16) in COUNTED},
            "changed_by_nfc": {"total": sum(nfc.values()), "by_model_arm": dict(sorted(nfc.items()))}}


# --------------------------------------------------------------------------- comparisons
def _cells(rows):
    return {(r["call_id"], r["brand"]): r for r in rows}


def mention_diffs(a_rows, b_rows):
    a, b = _cells(a_rows), _cells(b_rows)
    out = []
    for k in sorted(set(a) | set(b)):
        va = int(a[k]["mentioned"]) if k in a else None
        vb = int(b[k]["mentioned"]) if k in b else None
        if va != vb:
            out.append((k, va, vb))
    return out


def _leaves(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from _leaves(v, f"{p}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from _leaves(v, f"{p}[{i}]")
    else:
        yield p, o


def _isnum(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


class Tally:
    """Labels (non-numeric values) exact; numbers |registered - reproduced| < tol (v1.12 Entry 3's rule)."""

    def __init__(self, tol=REPRO_TOL):
        self.tol, self.n, self.same, self.labels, self.beyond, self.within, self.max = tol, 0, 0, [], [], [], 0.0

    def number(self, key, x, y):
        self.n += 1
        fx, fy = float(x), float(y)
        if fx == fy or (fx != fx and fy != fy):
            self.same += 1
            return
        d = abs(fx - fy)
        if math.isfinite(d) and d < self.tol:
            self.within.append([key, x, y, d])
            self.max = max(self.max, d)
        else:
            self.beyond.append([key, x, y, d if math.isfinite(d) else repr(d)])

    def label(self, key, x, y):
        self.n += 1
        if x == y and type(x) is type(y):
            self.same += 1
        else:
            self.labels.append([key, x, y])

    def result(self):
        return {"compared": self.n, "identical": self.same, "non_numeric_differ": len(self.labels),
                "numbers_beyond_tolerance": len(self.beyond), "numbers_within_tolerance": len(self.within),
                "max_abs_diff": self.max, "differences": {"non_numeric": self.labels[:50],
                                                          "beyond_tolerance": self.beyond[:50],
                                                          "within_tolerance": self.within}}


def compare_json(reg, rep, ignore=IGNORED_LEAVES):
    t = Tally()
    la, lb = dict(_leaves(reg)), dict(_leaves(rep))
    pats = [re.compile(x) for x in ignore]
    for k in sorted(set(la) | set(lb)):
        if any(p.search(k) for p in pats):
            continue
        x, y = la.get(k, "<absent>"), lb.get(k, "<absent>")
        if _isnum(x) and _isnum(y):
            t.number(k, x, y)
        else:
            t.label(k, x, y)
    return t.result()


def _parse(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def compare_csv(pa, pb, keys=("substrate", "brand")):
    t = Tally()
    Ra = {tuple(r[k] for k in keys): r for r in A.read_csv_rows(pa)}
    Rb = {tuple(r[k] for k in keys): r for r in A.read_csv_rows(pb)}
    for k in sorted(set(Ra) | set(Rb)):
        if k not in Ra or k not in Rb:
            t.label("|".join(k) + "|<row>", k in Ra, k in Rb)
            continue
        for c in sorted(set(Ra[k]) | set(Rb[k])):
            x, y = Ra[k].get(c, "<absent>"), Rb[k].get(c, "<absent>")
            key = "|".join(k) + "|" + c
            if x == y:
                t.label(key, x, y)
            elif _parse(x) is not None and _parse(y) is not None:
                t.number(key, x, y)
            else:
                t.label(key, x, y)
    return t.result()


def passes(c):
    return c["non_numeric_differ"] == 0 and c["numbers_beyond_tolerance"] == 0


def paper_a_check2(sq_unit_table_csv):
    """Paper A's N3 Cov* recomputed from S.A_CODED against v112_unit_table_SQ.csv, column cov_star_N3."""
    ans, brands, design = S.paper_a_inputs()
    cs, _ = S.cov_maps(ans, brands, design["ceps"], S.PANELS["N3"])
    ut = {(r["substrate"], r["brand"]): r["cov_star_N3"] for r in A.read_csv_rows(sq_unit_table_csv)}
    bad, maxd = [], 0.0
    for u in sorted(set(cs) | set(ut)):
        a = cs.get(u)
        b = ut.get(u)
        b = float(b) if b not in (None, "") else None
        if (a is None) != (b is None):
            bad.append({"unit": list(u), "recomputed": a, "published": b, "why": "rated status"})
        elif a is not None:
            d = abs(a - b)
            maxd = max(maxd, d)
            if not d < REPRO_TOL:
                bad.append({"unit": list(u), "recomputed": a, "published": b, "why": "number"})
    return {"units_published": len(ut), "units_recomputed": len(cs), "rated": sum(v is not None for v in cs.values()),
            "max_abs_diff": maxd, "mismatches": bad, "pass": not bad and len(ut) == 112}


def comparison_rows(reg, sens, label):
    rows = []
    for h in TESTS:
        tr, ts = reg["tests"].get(h, {}), sens["tests"].get(h, {})
        rows.append({"test": h, "registered": reg["verdicts"].get(h), label: sens["verdicts"].get(h),
                     "rho_registered": tr.get("rho_w"), f"rho_{label}": ts.get("rho_w"),
                     "p_registered": tr.get("p_perm"), f"p_{label}": ts.get("p_perm"),
                     "n_registered": tr.get("n"), f"n_{label}": ts.get("n")})
    rows.append({"test": "overall (study verdict)", "registered": reg["verdicts"].get("overall"),
                 label: sens["verdicts"].get("overall")})
    for arm in S.ARMS:
        rows.append({"test": f"MC_Situation_{arm}", "registered": reg.get("MC_Situation", {}).get(arm, {}).get("passed"),
                     label: sens.get("MC_Situation", {}).get(arm, {}).get("passed")})
    for r in rows:
        r["same"] = "same" if r["registered"] == r[label] else "coding-sensitive"

    def deltas(d):
        t = d["tests"]
        rT = t["H33_Retest"].get("rho_w")
        out = {"rho_T": rT, "rho_W1": t["H33_W1"].get("rho_w"), "rho_W2": t["H33_W2"].get("rho_w")}
        for k in ("W1", "W2"):
            rk = t[f"H33_{k}"].get("rho_w")
            out[f"Delta_{k}"] = (rT - rk) if (_isnum(rT) and _isnum(rk)) else None
        return out
    return {"rows": rows, "statistics": {"registered": deltas(reg), label: deltas(sens)},
            "all_labels_same": all(r["same"] == "same" for r in rows)}


# --------------------------------------------------------------------------- the pipeline
def outputs_present(out_dir):
    return [n for n in OUTPUTS.values() if (Path(out_dir) / n).exists()]


def score_into(raw, coded, a_coded, scratch_out, n_perm, n_boot):
    """score_v1_26.score unchanged, with A_CODED set for this call only (Entry 3 step (4))."""
    old = S.A_CODED
    S.A_CODED = Path(a_coded)
    try:
        return S.score(raw, coded, scratch_out, n_perm=n_perm, n_boot=n_boot)
    finally:
        S.A_CODED = old


def pipeline(src, out_dir, scratch, n_perm=A.N_PERM, n_boot=A.N_BOOT, guards=None, log=print, marker=None):
    """src: v126_raw, registered_coded, registered_verdicts, registered_unit_table, v112_raw, paper_a_coded,
    sq_unit_table (local paths) and, optionally, v126_raw_sha256. Writes only into out_dir; refuses to overwrite."""
    out_dir, scratch = Path(out_dir), Path(scratch)
    there = [n for n in outputs_present(out_dir) if n != MARKER]
    if there:
        raise Refused(f"S-Q+ outputs exist ({there}): S-Q+ runs once and never overwrites")
    rec = {"phase": "v1.26 coding sensitivity S-Q+ (DEVIATIONS Entry 3)", "started_utc": _now(), "guards": guards,
           "marker": marker,
           "environment": {"python": platform.python_version(), "unidata_version": unicodedata.unidata_version},
           "definition": {"function_source": function_source(), "function_sha256":
                          sha256_bytes(function_source().encode("utf-8")),
                          "apostrophes_to_U+0027": [f"U+{c:04X}" for c in SQ_APOSTROPHES],
                          "hyphens_to_U+002D": [f"U+{c:04X}" for c in SQ_HYPHENS], "nfc": True,
                          "counted_not_mapped": [f"U+{c:04X}" for c in COUNTED],
                          "two_character_map_SQ": {"U+2019": "U+0027", "U+2018": "U+0027"}},
           "wrapper_sha256": sha256_file(__file__)}
    # pins on the inputs
    ins = {"v126_raw": sha256_file(src["v126_raw"]), "v112_raw": sha256_file(src["v112_raw"]),
           "paper_a_primary_mentions": sha256_file(Path(src["paper_a_coded"]) / "v112_mentions.csv"),
           "sq_unit_table": sha256_file(src["sq_unit_table"]),
           "registered_mentions": sha256_file(Path(src["registered_coded"]) / "v112_mentions.csv"),
           "registered_verdicts": sha256_file(src["registered_verdicts"]),
           "registered_unit_table": sha256_file(src["registered_unit_table"])}
    if src.get("v126_raw_sha256") and ins["v126_raw"] != src["v126_raw_sha256"]:
        raise Refused("v126_raw.jsonl is not the registered raw file")
    if ins["v112_raw"] != PINS["v112_raw_sha256"]:
        raise Refused("Paper A's raw file differs from its pin")
    if ins["paper_a_primary_mentions"] != PINS["paper_a_primary_mentions_sha256"]:
        raise Refused("Paper A's primary coded table differs from its pin")
    if ins["sq_unit_table"] != PINS["sq_unit_table_sha256"]:
        raise Refused("v112_unit_table_SQ.csv differs from its pin")
    reg_coding = json.loads((Path(src["registered_coded"]) / "coding_record_v1_26.json").read_text(encoding="utf-8"))
    if reg_coding["raw_sha256"] != ins["v126_raw"]:
        raise Refused("the registered coded files were not made from this raw file")
    rec["inputs_sha256"] = ins
    rec["inputs"] = {k: str(v) for k, v in src.items()}
    raw126, raw112 = A.read_jsonl(src["v126_raw"]), A.read_jsonl(src["v112_raw"])
    reg_rows, reg_registry = A.read_coded(src["registered_coded"])
    pa_rows, _pa_reg = A.read_coded(src["paper_a_coded"])

    # step (5): reproduction first, in scratch, without the map
    rep_coded, rep_out = scratch / "reproduction/coded", scratch / "reproduction/out"
    S.run_code(src["v126_raw"], rep_coded)
    rr, rreg = A.read_coded(rep_coded)
    code_diff = mention_diffs(reg_rows, rr)
    score_into(src["v126_raw"], rep_coded, src["paper_a_coded"], rep_out, n_perm, n_boot)
    reg_doc = json.loads(Path(src["registered_verdicts"]).read_text(encoding="utf-8"))
    rep_doc = json.loads((rep_out / "v126_verdicts.json").read_text(encoding="utf-8"))
    rep = {"rule": "coded cells and every label exact; numbers |registered - reproduced| < 0.01 (v1.12 Entry 3)",
           "coded_cells_differ": len(code_diff), "coded_rows": [len(reg_rows), len(rr)],
           "registry_same": rreg == reg_registry,
           "verdicts": compare_json(reg_doc, rep_doc, IGNORED_LEAVES),
           "unit_table": compare_csv(src["registered_unit_table"], rep_out / "v126_unit_table.csv"),
           "ignored_leaves": list(IGNORED_LEAVES)}
    rep["passed"] = (rep["coded_cells_differ"] == 0 and len(reg_rows) == len(rr) and rep["registry_same"]
                     and passes(rep["verdicts"]) and passes(rep["unit_table"]))
    rec["reproduction"] = rep
    if not rep["passed"]:
        scratch.mkdir(parents=True, exist_ok=True)
        (scratch / "reproduction_failed.json").write_text(json.dumps(rep, indent=1, default=str), encoding="utf-8")
        raise Refused(f"reproduction failed (S-Q+ not run; record in {scratch / 'reproduction_failed.json'}): "
                      f"cells {rep['coded_cells_differ']}, registry {rep['registry_same']}, verdict labels "
                      f"{rep['verdicts']['non_numeric_differ']}/{rep['verdicts']['numbers_beyond_tolerance']}, table "
                      f"{rep['unit_table']['non_numeric_differ']}/{rep['unit_table']['numbers_beyond_tolerance']}")
    log(f"[S-Q+] reproduction passed: 0 coded cells differ; max |diff| verdicts {rep['verdicts']['max_abs_diff']}, "
        f"unit table {rep['unit_table']['max_abs_diff']}")

    # steps (1)-(3) for both maps, both waves
    out_dir.mkdir(parents=True, exist_ok=True)
    mapped_dir = out_dir / OUTPUTS["mapped"]
    maps = {"SQplus": (normalize_sq_plus, OUTPUTS["coded_plus"]), "SQ": (normalize_sq, OUTPUTS["coded_sq"])}
    coded, mapped_info = {}, {}
    for name, (fn, cdir) in maps.items():
        for wave, raw, fname in (("v126", raw126, f"v126_raw_{name}.jsonl"), ("paperA", raw112, f"v112_raw_{name}.jsonl")):
            m = map_records(raw, fn)
            changed = check_text_only(raw, m)
            p = write_jsonl(m, mapped_dir / fname)
            cd = out_dir / cdir / wave
            S.run_code(p, cd)
            coded[(name, wave)] = cd
            mapped_info[f"{name}/{wave}"] = {"file": f"{OUTPUTS['mapped']}/{fname}", "sha256": sha256_file(p),
                                             "records": len(m), "texts_changed": changed,
                                             "differs_in_text_field_only": True,
                                             "mentions_sha256": sha256_file(cd / "v112_mentions.csv")}
            log(f"[S-Q+] {name} {wave}: {changed} texts changed; coded -> {cd}")
    rec["mapped_copies"] = mapped_info
    rec["counts"] = {"v126": char_counts(raw126, "v126"), "paperA": char_counts(raw112, "PaperA")}

    # Paper A check 1
    c1 = {n: sha256_file(coded[(n, "paperA")] / "v112_mentions.csv") for n in maps}
    rec["paper_a_check_1"] = {"expected": PINS["sq_mentions_sha256"], "got": c1,
                              "pass": all(v == PINS["sq_mentions_sha256"] for v in c1.values())}
    if not rec["paper_a_check_1"]["pass"]:
        raise Refused(f"Paper A check 1 failed: {c1} (S-Q+ stops; DEVIATIONS entry before any fix)")
    # Paper A check 2 (S-Q+ folder)
    old = S.A_CODED
    S.A_CODED = coded[("SQplus", "paperA")]
    try:
        c2 = paper_a_check2(src["sq_unit_table"])
    finally:
        S.A_CODED = old
    rec["paper_a_check_2"] = {"SQplus": c2}
    if not c2["pass"]:
        raise Refused(f"Paper A check 2 failed: {json.dumps(c2, default=str)[:1500]}")
    log(f"[S-Q+] Paper A checks pass (check 2 max |diff| {c2['max_abs_diff']})")

    # step (4): score S-Q+
    plus_out = scratch / "sqplus_out"
    score_into(mapped_dir / "v126_raw_SQplus.jsonl", coded[("SQplus", "v126")], coded[("SQplus", "paperA")], plus_out,
               n_perm, n_boot)
    shutil.copyfile(plus_out / "v126_verdicts.json", out_dir / OUTPUTS["verdicts_plus"])
    shutil.copyfile(plus_out / "v126_unit_table.csv", out_dir / OUTPUTS["table_plus"])
    plus_doc = json.loads((out_dir / OUTPUTS["verdicts_plus"]).read_text(encoding="utf-8"))
    rec["comparison_SQplus"] = comparison_rows(reg_doc, plus_doc, "SQplus")
    log(f"[S-Q+] scored: {plus_doc['verdicts']}")

    # cells
    rows = {("registered", "v126"): reg_rows, ("registered", "paperA"): pa_rows}
    for n in maps:
        for w in ("v126", "paperA"):
            rows[(n, w)] = A.read_coded(coded[(n, w)])[0]
    probe_arm = {p["probe_id"]: p["arm"] for p in S.load_v126_probes()}
    cell_rows, summary = [], {}
    for w in ("v126", "paperA"):
        R, Q, P = (_cells(rows[("registered", w)]), _cells(rows[("SQ", w)]), _cells(rows[("SQplus", w)]))
        if not (set(R) == set(Q) == set(P)):
            raise Refused(f"the coded tables of wave {w} hold different cells")
        ext_only = sum(int(Q[k]["mentioned"]) != int(P[k]["mentioned"]) for k in R)
        n_reg_plus = 0
        by = collections.defaultdict(collections.Counter)
        for k in sorted(R):
            vr, vq, vp = int(R[k]["mentioned"]), int(Q[k]["mentioned"]), int(P[k]["mentioned"])
            if vr == vq == vp:
                continue
            r = R[k]
            arm = probe_arm.get(r["probe_id"], "?") if w == "v126" else "PaperA"
            if vr != vp:
                n_reg_plus += 1
                d = f"{vr}->{vp}"
                for dim, val in (("arm", arm), ("model", r["model"]), ("category", r["substrate"]),
                                 ("brand", f"{r['substrate']}|{r['brand']}"), ("question", r["probe_id"]),
                                 ("direction", d)):
                    by[dim][val] += 1
            cell_rows.append({"wave": "Paper A" if w == "paperA" else "v1.26", "call_id": r["call_id"],
                              "substrate": r["substrate"], "brand": r["brand"], "model": r["model"], "arm": arm,
                              "probe_id": r["probe_id"], "run": r["run"], "registered": vr, "SQ": vq, "SQplus": vp,
                              "changed_by": ("two-character map" if vq != vr and vq == vp else
                                             "extension only" if vq == vr and vp != vr else
                                             "both (differ between SQ and SQplus)")})
        summary[w] = {"cells": len(R), "registered_vs_SQplus": n_reg_plus,
                      "registered_vs_SQ": sum(int(R[k]["mentioned"]) != int(Q[k]["mentioned"]) for k in R),
                      "SQ_vs_SQplus_extension_only": ext_only,
                      "by": {k: dict(sorted(v.items())) for k, v in by.items()}}
    with open(out_dir / OUTPUTS["cells"], "w", newline="", encoding="utf-8") as f:
        cols = ["wave", "call_id", "substrate", "brand", "model", "arm", "probe_id", "run", "registered", "SQ",
                "SQplus", "changed_by"]
        wr = csv.DictWriter(f, fieldnames=cols)
        wr.writeheader()
        for r in cell_rows:
            wr.writerow(r)
    rec["cells"] = summary

    # affected categories: every unit, Cov* per arm and panel under both codings
    affected = sorted({r["substrate"] for r in cell_rows if r["registered"] != r["SQplus"]})
    t_reg = {(r["substrate"], r["brand"]): r for r in A.read_csv_rows(src["registered_unit_table"])}
    t_plus = {(r["substrate"], r["brand"]): r for r in A.read_csv_rows(out_dir / OUTPUTS["table_plus"])}
    units = []
    for u in sorted(set(t_reg) | set(t_plus)):
        if u[0] not in affected:
            continue
        a, b = t_reg.get(u, {}), t_plus.get(u, {})
        ccols = [c for c in (a or b) if c.startswith("cov_star_")]
        if not any(a.get(c) not in (None, "") or b.get(c) not in (None, "") for c in ccols):
            continue
        units.append({"unit": list(u), **{f"{c}|registered": a.get(c) for c in ccols},
                      **{f"{c}|SQplus": b.get(c) for c in ccols}})
    rec["affected_categories"] = affected
    rec["affected_category_units"] = units

    # step (6)
    ext = {w: summary[w]["SQ_vs_SQplus_extension_only"] for w in summary}
    rec["step6"] = {"cells_changed_only_by_extension": ext, "two_character_map_scored": any(v >= 1 for v in ext.values())}
    if rec["step6"]["two_character_map_scored"]:
        old = S.A_CODED
        S.A_CODED = coded[("SQ", "paperA")]
        try:
            c2q = paper_a_check2(src["sq_unit_table"])
        finally:
            S.A_CODED = old
        rec["paper_a_check_2"]["SQ"] = c2q
        if not c2q["pass"]:
            raise Refused(f"Paper A check 2 failed for the two-character map: {json.dumps(c2q, default=str)[:1500]}")
        sq_out = scratch / "sq_out"
        score_into(mapped_dir / "v126_raw_SQ.jsonl", coded[("SQ", "v126")], coded[("SQ", "paperA")], sq_out,
                   n_perm, n_boot)
        shutil.copyfile(sq_out / "v126_verdicts.json", out_dir / OUTPUTS["verdicts_sq"])
        shutil.copyfile(sq_out / "v126_unit_table.csv", out_dir / OUTPUTS["table_sq"])
        sq_doc = json.loads((out_dir / OUTPUTS["verdicts_sq"]).read_text(encoding="utf-8"))
        rec["comparison_SQ"] = comparison_rows(reg_doc, sq_doc, "SQ")
        log(f"[S-Q+] two-character map scored too: {sq_doc['verdicts']}")
    else:
        rec["step6"]["statement"] = "S-Q+ equals the program's S-Q on these answers; nothing more is scored"

    rec["finished_utc"] = _now()
    rec["outputs"] = {}
    for n in sorted(out_dir.rglob("*")):
        if n.is_file() and n.name != OUTPUTS["record"] and "__pycache__" not in n.parts and n.suffix != ".py":
            rec["outputs"][str(n.relative_to(out_dir))] = sha256_file(n)
    (out_dir / OUTPUTS["record"]).write_text(json.dumps(rec, indent=1, ensure_ascii=False, default=str) + "\n",
                                             encoding="utf-8")
    return rec


# --------------------------------------------------------------------------- guards of the real run
def real_guards():
    g = {}
    if not (S.SCORED_ONCE_PATH.exists() and S.VERDICTS_PATH.exists()):
        raise Refused("the registered scoring run comes first (SCORED_ONCE and v126_verdicts.json must exist)")
    if (OUT_DIR / MARKER).exists():
        raise Refused(f"{MARKER} exists: S-Q+ runs once")
    if outputs_present(OUT_DIR):
        raise Refused(f"S-Q+ outputs exist: {outputs_present(OUT_DIR)}")
    g["anchor_deviations_sha256"] = sha256_file(V126 / "anchor/DEVIATIONS.md")
    if g["anchor_deviations_sha256"] != PINS["anchor_deviations_sha256"]:
        raise Refused("anchor/DEVIATIONS.md differs from its lock hash")
    me, tests = sha256_file(__file__), sha256_file(HERE / "tests/test_quotes_plus_v1_26.py")
    entry = _git("show", f"HEAD:{PINS['postlock']}")
    if not entry or not re.search(r"^## Entry 3\b", entry, re.M) or "S-Q+" not in entry or me not in entry \
            or tests not in entry:
        raise Refused("DEVIATIONS Entry 3 (naming this wrapper's and its tests' SHA-256) is not committed at HEAD")
    for rel in (Path(__file__).resolve().relative_to(ROOT),
                (HERE / "tests/test_quotes_plus_v1_26.py").resolve().relative_to(ROOT)):
        if _git("status", "--porcelain", "--", str(rel)):
            raise Refused(f"{rel} differs from HEAD")
    g["wrapper_sha256"], g["tests_sha256"] = me, tests
    g["head"] = _git("rev-parse", "HEAD")
    man = (V126 / "prereg/LOCK_MANIFEST_v1_26.sha256").read_text().splitlines()
    listed = [ln.split()[0] for ln in man if ln.strip().endswith("osf/methodology/v1_26/scripts/score_v1_26.py")]
    g["score_v1_26"] = {"sha256": sha256_file(S.__file__), "manifest": listed}
    if listed != [g["score_v1_26"]["sha256"]]:
        raise Refused("score_v1_26.py differs from the v1.26 lock manifest")
    g["W-P0"] = S.parity_w_p0()
    g["coder"] = A.verify_coder()
    g["coder_at_v042_tag"] = A.coder_blob_at_tag()
    if not (g["W-P0"]["pass"] and g["coder"]["match"] and g["coder_at_v042_tag"]["match"]):
        raise Refused(f"pins: W-P0 {g['W-P0']['pass']}, coder {g['coder']['match']}, tag {g['coder_at_v042_tag']}")
    q = _git("show", f"{SQ_COMMIT}:{PINS['quotes_v1_12_path']}")
    g["two_character_map_source"] = bool(q) and 'QUOTE_MAP = {"’": "\'", "‘": "\'"}' in q
    if not g["two_character_map_source"]:
        raise Refused("quotes_v1_12.py at 779da4c does not hold the two-character map copied here")
    return g


def materialise_sq_unit_table(scratch):
    b = _git("show", f"{SQ_COMMIT}:{PINS['sq_unit_table_path']}", binary=True)
    if b is None:
        raise Refused("cannot read v112_unit_table_SQ.csv at 779da4c")
    p = Path(scratch) / "v112_unit_table_SQ.csv"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(b)
    return p


def real_src(scratch):
    return {"v126_raw": S.RAW_PATH, "v126_raw_sha256": PINS["v126_raw_sha256"], "registered_coded": S.CODED_DIR,
            "registered_verdicts": S.VERDICTS_PATH, "registered_unit_table": S.OUT_DIR / "v126_unit_table.csv",
            "v112_raw": V112 / "data/v112_raw.jsonl", "paper_a_coded": V112 / "data/coded",
            "sq_unit_table": materialise_sq_unit_table(scratch)}


def main(argv=None):
    ap = argparse.ArgumentParser(description="v1.26 S-Q+ (DEVIATIONS Entry 3)")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--run", action="store_true", help="the real run (once; after Entry 3 is committed)")
    g.add_argument("--synthetic", metavar="SRC_JSON", help="JSON map of local input paths (tests only)")
    ap.add_argument("--out", help="output folder (synthetic only)")
    ap.add_argument("--draws", type=int, help="permutation/bootstrap draws (synthetic only)")
    a = ap.parse_args(argv)
    try:
        if a.run:
            if a.out or a.draws:
                raise Refused("--out and --draws are for synthetic runs only")
            guards = real_guards()
            OUT_DIR.mkdir(parents=True, exist_ok=True)
            marker = {"phase": "v1.26 S-Q+", "head": guards["head"], "started_utc": _now(),
                      "wrapper_sha256": guards["wrapper_sha256"], "raw_sha256": sha256_file(S.RAW_PATH),
                      "note": "S-Q+ runs once (DEVIATIONS Entry 3 step (5)); a crash after this is a DEVIATIONS entry"}
            (OUT_DIR / MARKER).write_text(json.dumps(marker, indent=2) + "\n", encoding="utf-8")
            scratch = Path(tempfile.mkdtemp(prefix="v126_sqplus_"))
            rec = pipeline(real_src(scratch), OUT_DIR, scratch, guards=guards, marker=marker)
            print(json.dumps({"SQplus": rec["comparison_SQplus"], "cells": {w: {k: v for k, v in c.items()
                              if k != "by"} for w, c in rec["cells"].items()}, "step6": rec["step6"]},
                             ensure_ascii=False, default=str))
            return 0
        src = json.loads(Path(a.synthetic).read_text(encoding="utf-8"))
        if not a.out or Path(a.out).resolve() == OUT_DIR.resolve():
            raise Refused("--synthetic needs --out, never the real sensitivity folder")
        if Path(src["v126_raw"]).resolve() == S.RAW_PATH.resolve():
            raise Refused("--synthetic never reads the real v1.26 record")
        scratch = Path(tempfile.mkdtemp(prefix="v126_sqplus_syn_"))
        n = a.draws or A.N_PERM
        pipeline(src, Path(a.out), scratch, n_perm=n, n_boot=n, guards={"synthetic": True})
        return 0
    except Refused as e:
        print(f"[S-Q+] REFUSED: {e}", file=sys.stderr)
        return 3
    except S.Refused as e:
        print(f"[S-Q+] REFUSED (scorer): {e}", file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())
