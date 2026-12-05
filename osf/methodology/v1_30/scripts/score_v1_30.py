#!/usr/bin/env python3
"""score_v1_30.py: AIAS v1.30 scorer, DRAFT r4 (Note A, score-change split; Note B, transition tables).

Transcribes PRE_REGISTRATION_v1_30_DRAFT_r4.md. The prose is authoritative; a disagreement is a bug
to fix toward the prose. Section numbers below cite the draft.

Exactness (section 3.5b): every rate, mean, change, effect and sum of squares is exact. Observed values
are fractions.Fraction built from integer counts. Inside the 10,000-draw loops the same quantities are
held as integer numerators over the pair's one fixed denominator (numpy int64; float64 is used only for
the 0/1 swap matrix product, whose entries are small integers and therefore exact), and every
comparison, percentile and p-value is taken on those integers or on Fractions built from them. The
tests check the integer path against the Fraction path on synthetic data.

Modes (exactly one):
  --gates-structure   real pinned files: G0, G5, G6, G7 and the structural part of G4. Reads no value
                      column (section 12): hashes, identifier columns, row counts and answer presence only.
  --gates-values OUT --work DIR
                      the blind gate-only pass (section 7, choice 12): builds the world (the locked v0.41
                      loader and S-Q on t1-t3 included) in DIR, runs G0-G8 and writes only pass or fail and
                      counts. On any failure it reports the stage and the exception's class, nothing else;
                      the loader's stderr is never echoed; DIR (which must not exist) is removed afterwards
                      and its removal is checked and recorded. No statistic; nothing under outputs/.
  --dry-run DIR       synthetic world (tests/make_synthetic_v1_30.py) through the whole path: build,
                      G0-G8, Note A, Note B, every sensitivity, 10,000 draws per pair; prints the runtime.
  --run               the one real run (section 9 step 5): refuses unless tag v1.30-prereg-r1 is on origin,
                      the lock manifest verifies, the study folder equals the tag, the external anchor is
                      recorded, numpy is 2.4.4 and no output exists; runs the build and G0-G8 first and
                      writes the SCORED_ONCE record only after they pass, before any statistic.
No network except `git ls-remote` in --run; no model call.
"""
import argparse
import csv
import hashlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unicodedata
from collections import Counter, defaultdict
from decimal import Decimal
from fractions import Fraction as F
from math import lcm
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
STUDY = HERE.parent
PREREG = STUDY / "prereg"
ANCHOR = STUDY / "anchor"
OUTPUTS = STUDY / "outputs"
REPO_DEFAULT = Path("/Users/pablou/aias")
PREREG_TAG = "v1.30-prereg-r1"
NUMPY_PIN = "2.4.4"
HELPER = HERE / "extract_v41_waves_v1_30.py"

# ----------------------------------------------------------------------------- constants (sections 3, 4, 5, 10)
SUBS = ("v0.19", "v0.20", "v0.21", "v0.22", "v0.23")
SUBDIR = {s: "v" + s[-2:] for s in SUBS}
L6 = ("claude-opus-4-5", "claude-sonnet-4-5", "gpt-4o", "gpt-4o-mini", "gemini-2.5-flash", "gemini-2.5-flash-lite")
N3 = ("claude-fable-5-2", "gpt-6-astra", "gemini-4-argon")
V32_SLOTS = ("claude_opus", "claude_sonnet", "gpt_4o", "gpt_4o_mini", "gemini_flash", "gemini_flash_lite")
PROVIDERS = ("Anthropic", "OpenAI", "Google")
PROV_IDX = {"L6": ((0, 1), (2, 3), (4, 5)), "V32": ((0, 1), (2, 3), (4, 5)), "N3": ((0,), (1,), (2,))}
EDGES = (F(1, 6), F(1, 2), F(5, 6))
N_DRAWS = 10_000
SEEDS = {"S12": 130011, "S23": 130012, "L13": 130013, "S45": 130015, "S45_S1": 130016}
ALPHA = F(1, 20)
WAVES = ("t1", "t2", "t3", "t4", "t5")
PANEL_OF = {"t1": "L6", "t2": "L6", "t3": "L6", "t4": "N3", "t5": "N3"}
STEPS = {"S12": ("t1", "t2"), "S23": ("t2", "t3"), "S34": ("t3", "t4"), "S45": ("t4", "t5")}
SPANS = {"L13": ("S12", "S23"), "X35": ("S34", "S45"), "X15": ("S12", "S23", "S34", "S45")}
NULL_PAIRS = {"S12": ("t1", "t2"), "S23": ("t2", "t3"), "L13": ("t1", "t3"), "S45": ("t4", "t5")}
PERSISTENCE_SPANS = ("S12", "S23", "L13", "S45")
COI = {("v0.19", "Denon"), ("v0.20", "Eucerin"), ("v0.22", "Chevrolet"), ("v0.22", "BMW"),
       ("v0.22", "Bentley"), ("v0.23", "S03")}
ONCE_DROP = ("v0.21", "Rare Beauty")
SQ_EXPECTED_N = {"t1": 1, "t2": 0, "t3": 2, "t4": 46, "t5": 56}          # gate G4
SQ_EXPECTED_T13 = {"t1": {("v0.20", "Paula's Choice", "gpt-4o", "q3")}, "t2": set(),
                   "t3": {("v0.20", "Paula's Choice", "gpt-4o-mini", "q6"), ("v0.21", "L'Oréal Paris", "gpt-4o", "q1")}}
NOT_SCORED_FLOOR = {"L6": 33, "V32": 33, "N3": 49}                         # of 36, 36, 54 (section 5.2)
QUOTE_MAP = {"’": "'", "‘": "'"}                                  # quotes_v0_45.QUOTE_MAP
_QT = str.maketrans(QUOTE_MAP)
CAUTION = " (movement on this step as a whole is within the baseline)"
NO_CHANGE_TEXT = {"pi": "no change (same Presence at both waves)",
                  "P": "no change (same Presence score at both waves)"}           # section 4.3 rule 4
NOISE_PAIRS = ("S12", "S23", "L13", "S45")


class GateFailure(RuntimeError):
    pass


class Refused(RuntimeError):
    pass


def nkey(s):
    """Name key for matching names across files: NFC and the straight apostrophe."""
    return unicodedata.normalize("NFC", s).translate(_QT)


# ----------------------------------------------------------------------------- exact helpers
def fr(x):
    return f"{x.numerator}/{x.denominator}" if isinstance(x, F) else ("" if x is None else str(x))


def fmt3(x):
    """Three decimals, rounded half to even from the exact value; sign from the exact value (section 4.4)."""
    r = round(x * 1000)                       # Fraction.__round__: half to even
    body = f"{abs(r) // 1000}.{abs(r) % 1000:03d}"
    return body if x == 0 else ("+" if x > 0 else "-") + body


def nearest_rank(sorted_vals, q):
    """q-th percentile: value at rank ceil(q * N / 100), 1-based, of the ascending sort (section 10)."""
    n = len(sorted_vals)
    rank = -((-F(q) * n) // 100)
    return sorted_vals[int(rank) - 1]


def bh(ps):
    """Benjamini-Hochberg step-up on exact fractions: q_(i) = min_{j>=i} p_(j) m / j, capped at 1."""
    m = len(ps)
    order = sorted(range(m), key=lambda i: ps[i])
    q, run = [None] * m, F(1)
    for rank in range(m, 0, -1):
        i = order[rank - 1]
        run = min(run, ps[i] * m / rank)
        q[i] = min(run, F(1))
    return q


def band_of(v):
    """B0..B4 on an exact value of recall Presence; a value equal to an edge goes up (section 5.1)."""
    return 0 if v == 0 else 1 + sum(v >= e for e in EDGES)


BAND_BOUNDS = {0: (F(0), F(0)), 1: (F(0), EDGES[0]), 2: (EDGES[0], EDGES[1]), 3: (EDGES[1], EDGES[2]),
               4: (EDGES[2], F(1))}


def sticky_band(start, end_v, w):
    """Section 5.8: keep the start band unless the end value lies more than w beyond an edge of it."""
    lo, hi = BAND_BOUNDS[start]
    if start == 0:
        keep = end_v <= w
    elif start == 4:
        keep = end_v >= lo - w
    else:
        keep = lo - w <= end_v < hi + w
    return start if keep else band_of(end_v)


def quartile_flags(vals):
    """Section 5.5: top iff fewer than n/4 strictly higher; bottom iff fewer than n/4 strictly lower."""
    n = len(vals)
    top = [4 * sum(w > v for w in vals) < n for v in vals]
    bot = [4 * sum(w < v for w in vals) < n for v in vals]
    return top, bot


def rel_band(top, bot):
    """Three within-category bands from section 5.5's rule (S-REL, S-P): 2 top, 0 bottom, 1 middle;
    a unit that is both top and bottom (more than half the category tied with it) is middle."""
    return 1 if top == bot else (2 if top else 0)


def coarse(b):
    """Section 5.3: low (B0, B1), middle (B2, B3), high (B4)."""
    return 0 if b <= 1 else (1 if b <= 3 else 2)


# ----------------------------------------------------------------------------- data containers (section 3.4)
class WaveData:
    """One wave (or V32 arm) under one coding and one condition.
    k: (U, M) int64 per-unit, per-model named counts over questions and runs; X: (cells, U) int8 answer-level
    indicators in the cell order of section 10 (None for V32); recog: (U, M) list of 0/1/None (Phase A)."""

    def __init__(self, name, panel, models, runs, k, X=None, cells=None, recog=None, answered=None):
        self.name, self.panel, self.models, self.runs = name, panel, tuple(models), runs
        self.k = np.asarray(k, dtype=np.int64)
        self.X, self.cells, self.recog = X, cells, recog
        self.answered = answered or {}
        self.den = 6 * runs * len(models)

    @property
    def K(self):
        return self.k.sum(axis=1)

    def pi(self, u):
        return F(int(self.k[u].sum()), self.den)

    def q(self, u, p):
        idx = PROV_IDX[self.panel][p]
        return F(int(self.k[u, list(idx)].sum()), 6 * self.runs * len(idx))

    def rate(self, u, m):
        return F(int(self.k[u, m]), 6 * self.runs)

    def rec_share(self, u):
        """C_P / M on L6 and V32 (v0.41: a missing code counts 0); on N3 the share over coded models (v0.45)."""
        if self.recog is None:
            return None
        codes = [x for x in self.recog[u] if x is not None]
        return F(sum(codes), len(codes)) if codes else None

    def P(self, u):
        rs = self.rec_share(u)
        return None if rs is None else F(100, 3) * (rs + 2 * self.pi(u))


def value(w, u, measure):
    return w.pi(u) if measure == "pi" else w.P(u)


def affine(wa, wb, units, measure):
    """Integer form of a measure on a fixed-panel pair: value = (A_u + B * K_u) * scale, the same B and
    scale at both waves. pi: A = 0, B = 1, scale = 1/den. P = (100/3)(rec + 2K/den): with Lr the lcm of
    the recognition denominators, A = rec*den*Lr, B = 2*Lr, scale = 100/(3*den*Lr)."""
    assert wa.den == wb.den
    den = wa.den
    if measure == "pi":
        z = np.zeros(len(units), dtype=np.int64)
        return z, z.copy(), 1, F(1, den)
    recs = [(wa.rec_share(u), wb.rec_share(u)) for u in units]
    Lr = 1
    for ra, rb in recs:
        Lr = lcm(Lr, ra.denominator, rb.denominator)
    Aa = np.array([int(ra * den * Lr) for ra, _ in recs], dtype=np.int64)
    Ab = np.array([int(rb * den * Lr) for _, rb in recs], dtype=np.int64)
    return Aa, Ab, 2 * Lr, F(100, 3 * den * Lr)


# ----------------------------------------------------------------------------- sources and G0
class Source:
    """Pinned files: git objects at the pinned commit (or the byte-identical imported copy), each checked
    against its SHA-256 on every read (gate G0). `overrides` maps labels to synthetic files (dry run)."""

    def __init__(self, repo, overrides=None, manifests=None):
        self.repo = Path(repo)
        self.overrides = overrides or {}
        self.rec = {}
        manifests = manifests or [PREREG / "inputs_v1_30.json", PREREG / "inputs_t1_t3_v1_30.json"]
        for mf in manifests:
            d = json.loads(Path(mf).read_text())
            for r in d["inputs"]:
                self.rec[r["label"]] = r
            self.imported = getattr(self, "imported", []) + d.get("imported", [])
        self.read_log = {}

    def path_of(self, label):
        return self.rec[label]["path"]

    def read(self, label):
        if label in self.overrides:
            data = Path(self.overrides[label]).read_bytes()
            self.read_log[label] = hashlib.sha256(data).hexdigest()
            return data
        r = self.rec[label]
        data = subprocess.run(["git", "-C", str(self.repo), "show", f"{r['commit']}:{r['path']}"],
                              capture_output=True, check=True).stdout
        h = hashlib.sha256(data).hexdigest()
        if h != r["sha256"]:
            raise GateFailure(f"G0: {label} SHA-256 differs from the manifest")
        self.read_log[label] = h
        return data

    def g0(self):
        """Every pinned input and every imported copy has its recorded SHA-256."""
        bad = []
        for label in self.rec:
            if label in self.overrides:
                continue
            try:
                self.read(label)
            except (GateFailure, subprocess.CalledProcessError):
                bad.append(label)
        for i in self.imported:
            p = PREREG.parent / i["file"]
            if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest() != i["sha256"]:
                bad.append(i["file"])
        return {"gate": "G0", "passed": not bad, "checked": len(self.rec) + len(self.imported),
                "mismatches": len(bad)}


def csv_rows(data):
    return list(csv.DictReader(io.StringIO(data.decode("utf-8"))))


# ----------------------------------------------------------------------------- build (section 9 step 1)
CODE_LABELS = ("loader_score_v41", "helper_score_v0_31", "helper_score_v33", "matcher_score_v20",
               "matcher_score_v21", "matcher_score_v22", "content_v0_31", "content_v0_33",
               "registry_v0_20", "registry_v0_21", "registry_v0_22")


def raw_labels():
    out = []
    for w in ("t1", "t2", "t3"):
        out += [f"{w}_v19_phase_a_results", f"{w}_v19_phase_b_results", f"{w}_v19_phase_b_responses"]
        for s in ("20", "21", "22"):
            out += [f"{w}_v{s}_phase_a_results", f"{w}_v{s}_phase_b_results"]
        out += [f"{w}_v23_phase_a_scored", f"{w}_v23_phase_b_scored", f"{w}_v23_phase_b_raw"]
    return out


def sq_csv(data):
    """S-Q (section 3.5a) on a v0.20-v0.22 raw Phase B file: map U+2019 and U+2018 to U+0027 in the
    answer text (response_text) only; every other field and the row order are unchanged."""
    rd = csv.reader(io.StringIO(data.decode("utf-8"), newline=""))
    rows = list(rd)
    i = rows[0].index("response_text")
    for r in rows[1:]:
        r[i] = r[i].translate(_QT)
    buf = io.StringIO(newline="")
    csv.writer(buf, lineterminator="\n").writerows(rows)
    return buf.getvalue().encode("utf-8")


def materialize(src, root, sq=False):
    """Write the locked v0.41 loading path and its inputs, at their repository paths, into `root`."""
    for label in CODE_LABELS + tuple(raw_labels()):
        p = root / src.path_of(label)
        p.parent.mkdir(parents=True, exist_ok=True)
        data = src.read(label)
        if sq and label.endswith("_phase_b_results") and label[3:6] in ("v20", "v21", "v22"):
            data = sq_csv(data)
        p.write_bytes(data)
    return root


def _spawn(cmd, env):
    return subprocess.run(cmd, env=env, capture_output=True, text=True)


def run_helper(root, mode, out_json, extra=()):
    """Run the v0.41 loader (or the v0.22 matcher for G8) inside a HOME shim whose 'aias' is `root`. The shim
    sits beside out_json in the work folder. The helper's stderr is captured and never echoed, since the
    locked loader's assertion messages carry per-model counts; only the exit code is reported."""
    shim = Path(out_json).parent / f"home_shim_{Path(out_json).stem}"
    shim.mkdir()
    (shim / "aias").symlink_to(root.resolve())
    env = dict(os.environ, HOME=str(shim), AIAS_ROOT=str(root.resolve()))
    env.pop("_V41_HOME_SHIM", None)
    r = _spawn([sys.executable, str(HELPER), mode, str(out_json), *map(str, extra)], env)
    shutil.rmtree(shim)
    if r.returncode != 0:
        raise GateFailure(f"v0.41 loading path failed ({mode}): exit code {r.returncode}")
    return json.loads(Path(out_json).read_text())


def probe_maps(src):
    """v0.42 probe IDs per substrate, ascending as text, and the one-to-one map frame_id -> probe_id."""
    order, fmap = {}, {}
    for s in SUBS:
        rows = csv_rows(src.read(f"t4_coded_published_v{s[-2:]}"))
        pairs = {(r["probe_id"], r["frame_id"]) for r in rows}
        probes = sorted({p for p, _ in pairs})
        f2p = {f: p for p, f in pairs}
        if len(f2p) != len(pairs) or len({p for p, _ in pairs}) != len(pairs) or len(probes) != 6:
            raise GateFailure(f"build: frame map of {s} is not one to one")
        order[s], fmap[s] = probes, f2p
    return order, fmap


def l6_wave(name, helper_wave, units, uidx, order, fmap, answered):
    cells = [(s, m, p, 1) for s in SUBS for m in L6 for p in order[s]]
    X = np.zeros((len(cells), len(units)), dtype=np.int8)
    p2f = {s: {p: f for f, p in fmap[s].items()} for s in SUBS}
    for s in SUBS:
        frames = helper_wave[s]["frames"]
        for b, per_model in frames.items():
            u = uidx.get((s, b))
            if u is None:
                raise GateFailure(f"build: {name} {s}/{b} is not a registry unit")
            for m, fs in per_model.items():
                for f in fs:
                    if f not in fmap[s]:
                        raise GateFailure(f"build: {name} {s} frame {f} has no v0.42 probe ID")
    index = {c: i for i, c in enumerate(cells)}
    for s in SUBS:
        for b, per_model in helper_wave[s]["frames"].items():
            u = uidx[(s, b)]
            for m, fs in per_model.items():
                for f in fs:
                    X[index[(s, m, fmap[s][f], 1)], u] = 1
    k = np.zeros((len(units), 6), dtype=np.int64)
    for i, (s, m, p, r) in enumerate(cells):
        k[:, L6.index(m)] += X[i]
    recog = [[None] * 6 for _ in units]
    for s in SUBS:
        for b, vec in helper_wave[s]["recog"].items():
            if (s, b) in uidx:
                recog[uidx[(s, b)]] = [int(x) for x in vec]
    for u, (s, b) in enumerate(units):                    # v0.41 convention: a missing code counts 0
        if recog[u][0] is None:
            recog[u] = [0] * 6
    return WaveData(name, "L6", L6, 1, k, X, cells, recog, answered)


def n3_wave(name, rows_b, rows_a, cond, units, uidx, order):
    cells = [(s, m, p, r) for s in SUBS for m in N3 for p in order[s] for r in (1, 2, 3)]
    index = {c: i for i, c in enumerate(cells)}
    X = np.zeros((len(cells), len(units)), dtype=np.int8)
    seen = np.zeros((len(cells), len(units)), dtype=np.int16)
    calls = defaultdict(set)
    for s, rows in rows_b.items():
        for r in rows:
            if r["condition"] != cond:
                continue
            c = index[(s, r["model"], r["probe_id"], int(r["run"]))]
            u = uidx[(s, r["brand"])]
            X[c, u] = int(r["mentioned"])
            seen[c, u] += 1
            calls[(s, r["model"], int(r["run"]))].add(r["call_id"])
    for i, (s, m, p, r) in enumerate(cells):
        us = [u for u, (s2, _) in enumerate(units) if s2 == s]
        if not np.all(seen[i, us] == 1):
            raise GateFailure(f"build: {name} {cond} cell {(s, m, p, r)} lacks exactly one row per unit")
    k = np.zeros((len(units), 3), dtype=np.int64)
    for i, (s, m, p, r) in enumerate(cells):
        k[:, N3.index(m)] += X[i]
    recog = [[None] * 3 for _ in units]
    for s, rows in rows_a.items():
        for r in rows:
            if r["condition"] == "S0" and str(r["run"]) == "1" and r["model"] in N3:
                v = r.get("recognized")
                recog[uidx[(s, r["brand"])]][N3.index(r["model"])] = None if v in (None, "") else int(v)
    answered = {(s, m, cond, run): len(calls[(s, m, run)]) for s in SUBS for m in N3 for run in (1, 2, 3)}
    return WaveData(name, "N3", N3, 3, k, X, cells, recog, answered)


def answered_t13(root, w):
    """Answered Phase B calls per (substrate, model) from the raw files, as v0.41's MC_Completeness counts
    them: a non-empty answer with no error (v0.19 jsonl), a non-empty response_text (v0.20-v0.22), status
    ok and a non-empty response (v0.23 raw). Presence of an answer only; no answer is read further."""
    base = {"t1": root / "osf", "t2": root / "osf/v34/data", "t3": root / "osf/v41/data"}[w]
    v23 = {"t1": root / "osf/v23/data", "t2": root / "osf/v34/data/v23", "t3": root / "osf/v41/data/v23"}[w]
    out = Counter()
    for line in (base / "v19/phase_b_responses.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip():
            o = json.loads(line)
            if (o.get("response") or "").strip() and not o.get("error"):
                out[("v0.19", o.get("panel_model"))] += 1
    for s in ("v0.20", "v0.21", "v0.22"):
        with open(base / SUBDIR[s] / "phase_b_results.csv", newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if (r.get("response_text") or "").strip():
                    out[(s, r["model"])] += 1
    for r in json.loads((v23 / "v23_phase_b_raw.json").read_text(encoding="utf-8")):
        if r.get("status") == "ok" and (r.get("response") or "").strip():
            out[("v0.23", r.get("model_id"))] += 1
    return {(s, m): out.get((s, m), 0) for s in SUBS for m in L6}


def read_units(src):
    rows = csv_rows(src.read("t1_t3_three_wave_table"))
    units = [(r["substrate"], r["brand"]) for r in rows if r["wave"] == "t1"]
    return units, rows


def build_world(src, workdir, with_values=True):
    """Section 9 step 1. Returns the world: units, categories, every wave under both codings and both
    conditions, V32, and the records the gates need. with_values=False stops after the structural parts
    (units, answered counts, identifier maps), so --gates-structure reads no value column."""
    workdir = Path(workdir)
    units, table_rows = read_units(src)
    uidx = {u: i for i, u in enumerate(units)}
    cat = np.array([SUBS.index(s) for s, _ in units])
    order, fmap = probe_maps(src)
    pub = materialize(src, workdir / "tree_pub")
    world = {"units": units, "uidx": uidx, "cat": cat, "order": order, "fmap": fmap, "table_rows": table_rows,
             "answered": {w: answered_t13(pub, w) for w in ("t1", "t2", "t3")}, "waves": {}, "src": src}
    # t4 and t5 coded tables (identifier columns are structure; `mentioned` is read only with values)
    coded = {}
    for kind, (w, cod) in {"t4_coded_published": ("t4", "PUB"), "t4_coded_SQ": ("t4", "SQ"),
                           "t5_coded_published": ("t5", "PUB"), "t5_coded_SQ": ("t5", "SQ")}.items():
        coded[(w, cod)] = {s: csv_rows(src.read(f"{kind}_v{s[-2:]}")) for s in SUBS}
    world["coded_rows"] = coded
    for (w, cod), rows in coded.items():
        for s, rs in rows.items():
            cnt = defaultdict(set)
            for r in rs:
                cnt[(s, r["model"], r["condition"], int(r["run"]))].add(r["call_id"])
            for key, v in cnt.items():
                world["answered"].setdefault(f"{w}_{cod}", {})[key] = len(v)
    # V32 structure: answers per slot in each arm
    v32b = {arm: csv_rows(src.read(f"v032_phase_b_{arm}")) for arm in "AB"}
    world["answered"]["V32"] = {(arm, slot): sum(1 for r in v32b[arm] if r["slot"] == slot and
                                                   (r.get("response_text") or "").strip())
                                for arm in "AB" for slot in V32_SLOTS}
    world["v32_rows_b"] = v32b
    if not with_values:
        return world
    # t1-t3 through the locked v0.41 loading path, published and S-Q
    sqt = materialize(src, workdir / "tree_sq", sq=True)
    hp = run_helper(pub, "waves", workdir / "waves_pub.json")
    hs = run_helper(sqt, "waves", workdir / "waves_sq.json")
    world["helper"] = {"PUB": hp, "SQ": hs}
    for cod, h in (("PUB", hp), ("SQ", hs)):
        for w in ("t1", "t2", "t3"):
            world["waves"][(w, cod, "S0")] = l6_wave(w, h[w], units, uidx, order, fmap, world["answered"][w])
    rows_a = {"t4": {s: csv_rows(src.read(f"t4_phase_a_coded_v{s[-2:]}")) for s in SUBS},
              "t5": {s: csv_rows(src.read(f"t5_phase_a_coded_v{s[-2:]}")) for s in SUBS}}
    for (w, cod), rows in coded.items():
        for cond in ("S0", "S1"):
            world["waves"][(w, cod, cond)] = n3_wave(w, rows, rows_a[w], cond, units, uidx, order)
    # V32 (section 3.1): published per-unit, per-slot counts (G8 checks them), recognition from Phase A
    ver = json.loads(src.read("v032_verdicts_gate_G8_only"))["per_brand_cpc"]
    by_key = {nkey(b): u for u, (s, b) in enumerate(units) if s == "v0.22"}
    v32_units = [by_key[nkey(name)] for name in sorted(ver)]
    arms = {}
    for arm in "AB":
        k = np.array([ver[name][f"counts_{arm}"] for name in sorted(ver)], dtype=np.int64)
        pa = csv_rows(src.read(f"v032_phase_a_{arm}"))
        rec = {(nkey(r["brand"]), r["slot"]): 1 if str(r["recognized"]).strip().lower() == "yes" else 0 for r in pa}
        recog = [[rec.get((nkey(name), sl), 0) for sl in V32_SLOTS] for name in sorted(ver)]
        arms[arm] = WaveData(f"V32{arm}", "V32", V32_SLOTS, 1, k, None, None, recog)
    world["v32"] = {"A": arms["A"], "B": arms["B"], "units": v32_units, "names": sorted(ver),
                    "cells": {by_key[nkey(n)]: ver[n].get("cell", "") for n in ver}}
    world["closed_before"] = {u for u, c in world["v32"]["cells"].items() if str(c).upper() in ("D", "CELL D")}
    # S-S1 flag (v0.42 section 2.6) per model and wave, from the manipulation checks only
    flags = {}
    for w, label, key in (("t4", "t4_verdicts_mc_only", "manipulation_checks"),
                          ("t5", "t5_verdicts_mc_only", "manipulation_checks_t5")):
        ms = json.loads(src.read(label))[key]["MC_Search"]
        for m in N3:
            d = ms[m]
            flags[(w, m)] = {"s1_answered_calls": d["s1_answered_calls"], "with_search": d["with_search"],
                             "search_rarely_used": bool(d["flag_search_rarely_used"])}
    world["search_flags"] = flags
    # S-P-J1 (choice 19): J1's codes of the t4 v0.23 Phase A answers, keyed by call_id (v0.45's reading:
    # R0, empty or NONE -> 0, R_ERR -> not coded, any other level -> 1)
    t4c = json.loads(src.read("t5_judge_J1_record"))["t4_codes"]
    j1 = {}
    for r in rows_a["t4"]["v0.23"]:
        if r["condition"] == "S0" and str(r["run"]) == "1" and r["model"] in N3:
            lvl = str(t4c.get(r["call_id"], "R_ERR") or "").strip().upper()
            code = None if lvl == "R_ERR" else (0 if lvl in ("", "R0", "NONE") else 1)
            j1.setdefault(uidx[("v0.23", r["brand"])], [None] * 3)[N3.index(r["model"])] = code
    world["j1_t4_recog"] = j1
    return world


# ----------------------------------------------------------------------------- gates (section 7)
def printed_equal(x, s):
    """Exact value x equals the printed s at the printed precision: either the printed decimal is x rounded
    half to even to its own number of places, or s is the float nearest to x (a float repr)."""
    s = str(s).strip()
    if s == "":
        return False
    from decimal import Decimal
    d = Decimal(s)
    places = max(0, -d.as_tuple().exponent)
    if F(round(x * 10 ** places), 10 ** places) == F(d):
        return True
    return float(x) == float(s)


def gate_g1(world):
    rows = [r for r in world["table_rows"] if r["wave"] in ("t1", "t2", "t3")]
    mism = 0
    for r in rows:
        w = world["waves"][(r["wave"], "PUB", "S0")]
        u = world["uidx"][(r["substrate"], r["brand"])]
        if json.loads(r["k_per_model"]) != [int(x) for x in w.k[u]] or not printed_equal(w.pi(u), r["pi_hat"]):
            mism += 1
        if "C_P" in r and str(r["C_P"]).strip() != "" and int(float(r["C_P"])) != sum(w.recog[u]):
            mism += 1                                         # recognition parity (review R44 NS3)
    # the helper's own counts must agree with the answer-level cells built from its frames
    for cod in ("PUB", "SQ"):
        for wv in ("t1", "t2", "t3"):
            w = world["waves"][(wv, cod, "S0")]
            for s in SUBS:
                for b, vec in world["helper"][cod][wv][s]["counts"].items():
                    if [int(x) for x in vec] != [int(x) for x in w.k[world["uidx"][(s, b)]]]:
                        mism += 1
    return {"gate": "G1", "passed": mism == 0 and len(rows) == 336, "rows": len(rows), "mismatches": mism}


def gate_g2(world):
    src, units, uidx = world["src"], world["units"], world["uidx"]
    t3 = {(r["substrate"], r["brand"]): r for r in world["table_rows"] if r["wave"] == "t3"}
    mism, n = 0, 0
    for label, cod in (("t4_brand_table_published", "PUB"), ("t4_brand_table_corrected", "SQ")):
        for r in csv_rows(src.read(label)):
            u = uidx[(r["substrate"], r["brand"])]
            n += 1
            for cond in ("S0", "S1"):
                w = world["waves"][("t4", cod, cond)]
                for mi, m in enumerate(N3):
                    mism += not printed_equal(w.rate(u, mi), r[f"pi_{m}_{cond}"])
                mism += not printed_equal(w.pi(u), r[f"pi_N3_{cond}"])
            ref = t3[(r["substrate"], r["brand"])]
            mism += json.loads(r["t3_k_per_model"]) != json.loads(ref["k_per_model"])
            mism += Decimal(str(r["t3_pi_hat"]).strip()) != Decimal(str(ref["pi_hat"]).strip())
    return {"gate": "G2", "passed": mism == 0 and n == 224, "rows": n, "mismatches": mism}


def gate_g3(world):
    src, uidx = world["src"], world["uidx"]
    mism, n = 0, 0
    for label, cod in (("t5_unit_table_published", "PUB"), ("t5_unit_table_SQ", "SQ")):
        for r in csv_rows(src.read(label)):
            u = uidx[(r["substrate"], r["brand"])]
            n += 1
            for w in ("t4", "t5"):
                for cond in ("S0", "S1"):
                    mism += not printed_equal(world["waves"][(w, cod, cond)].pi(u), r[f"pi_{w}_{cond}"])
    return {"gate": "G3", "passed": mism == 0 and n == 224, "rows": n, "mismatches": mism}


def sq_diff(world, w, cond="S0"):
    a, b = world["waves"][(w, "PUB", cond)], world["waves"][(w, "SQ", cond)]
    d = b.X.astype(np.int16) - a.X.astype(np.int16)
    cells = [(a.cells[c], world["units"][u]) for c, u in zip(*np.nonzero(d))]
    wrong_way = int((d < 0).sum())
    return cells, wrong_way


def gate_g4(world, expected_n=SQ_EXPECTED_N, expected_t13=SQ_EXPECTED_T13):
    """S-Q changes exactly the cells on record, each from not named to named (both conditions at t4, t5)."""
    out, ok = {}, True
    p2f = {s: {p: f for f, p in world["fmap"][s].items()} for s in SUBS}
    for w in WAVES:
        conds = ("S0",) if w in ("t1", "t2", "t3") else ("S0", "S1")
        cells, wrong = [], 0
        for cond in conds:
            c, wr = sq_diff(world, w, cond)
            cells += [(cond,) + x for x in c]
            wrong += wr
        n_ok = len(cells) == expected_n[w] and wrong == 0
        if w in expected_t13:
            got = {(s, nkey(b), m, p2f[s][p]) for _, (s, m, p, r), (s2, b) in cells}
            want = {(s, nkey(b), m, f) for s, b, m, f in expected_t13[w]}
            n_ok = n_ok and got == want
        else:
            flips = json.loads(world["src"].read(f"{w}_flips_SQ"))
            want = {(c["substrate"], c["brand"], c["model"], c["condition"], c["frame_id"], int(c["run"]))
                    for c in flips["cells"] if str(c.get("phase", "B")).upper().endswith("B")}
            got = {(s, b, m, cond, p2f[s][p], r) for cond, (s, m, p, r), (s2, b) in cells}
            want = {(("v0." + x[0][-2:]) if not x[0].startswith("v0.") else x[0],) + x[1:] for x in want}
            n_ok = n_ok and got == want
        out[w] = {"changed": len(cells), "expected": expected_n[w], "wrong_direction": wrong, "match": n_ok}
        ok = ok and n_ok
    return {"gate": "G4", "passed": ok, "per_wave": {w: {"match": v["match"]} for w, v in out.items()},
            "mismatches": sum(not v["match"] for v in out.values()), "_detail_counts_only": out}


def gate_g4_structure(src):
    """The part of G4 that needs no value: the S-Q coded files have the same cells (keys) as the
    published files; v0.19, v0.22 and v0.23 files are byte-identical; the flip records hold 46 and 56
    cells (list lengths)."""
    bad = 0
    for w in ("t4", "t5"):
        for s in SUBS:
            pub, sq = src.read(f"{w}_coded_published_v{s[-2:]}"), src.read(f"{w}_coded_SQ_v{s[-2:]}")
            key = lambda r: (r["call_id"], r["brand"])
            bad += sorted(map(key, csv_rows(pub))) != sorted(map(key, csv_rows(sq)))
            if s in ("v0.19", "v0.22", "v0.23"):
                bad += pub != sq
        n = len(json.loads(src.read(f"{w}_flips_SQ"))["cells"])
        bad += n != SQ_EXPECTED_N[w]
    return {"gate": "G4 (structural part)", "passed": bad == 0, "mismatches": bad,
            "deferred_to_run": "cell-level diff and direction (reads `mentioned` and the t1-t3 answer text)"}


def gate_g5(world):
    bad, checked = 0, 0
    for w in ("t1", "t2", "t3"):
        for key, n in world["answered"][w].items():
            checked += 1
            bad += n != 6
    for w in ("t4", "t5"):
        for cod in ("PUB", "SQ"):
            d = world["answered"][f"{w}_{cod}"]
            for s in SUBS:
                for m in N3:
                    for cond in ("S0", "S1"):
                        for run in (1, 2, 3):
                            checked += 1
                            bad += d.get((s, m, cond, run), 0) != 6
    for key, n in world["answered"]["V32"].items():
        checked += 1
        bad += n != 6
    return {"gate": "G5", "passed": bad == 0, "checked": checked, "mismatches": bad}


def gate_g6(world):
    src, units = world["src"], set(world["units"])
    bad = 0
    for label in ("t4_brand_table_published", "t4_brand_table_corrected", "t5_unit_table_published",
                  "t5_unit_table_SQ"):
        bad += {(r["substrate"], r["brand"]) for r in csv_rows(src.read(label))} != units
    for w in WAVES:
        bad += {(r["substrate"], r["brand"]) for r in world["table_rows"] if r["wave"] == w} != units \
            if w in ("t1", "t2", "t3") else 0
    for (w, cod), rows in world["coded_rows"].items():
        for s, rs in rows.items():
            bad += {(s, r["brand"]) for r in rs} != {u for u in units if u[0] == s}
    ver = json.loads(src.read("v032_verdicts_gate_G8_only"))["per_brand_cpc"]
    bad += {nkey(n) for n in ver} != {nkey(b) for s, b in units if s == "v0.22"}
    for arm in "AB":
        bad += {nkey(r["brand"]) for r in csv_rows(src.read(f"v032_phase_a_{arm}"))} != {nkey(n) for n in ver}
    return {"gate": "G6", "passed": bad == 0, "mismatches": bad, "units": len(units)}


def gate_g8(world, workdir):
    """V32: the 72 Phase B answers re-coded with the v0.22 matcher of the locked v0.41 path give exactly
    counts_A and counts_B of v0.32's verdict file."""
    root = Path(workdir) / "tree_pub"
    names = world["v32"]["names"]
    for arm in "AB":
        p = Path(workdir) / f"v32_phase_b_{arm}.csv"
        p.write_bytes(world["src"].read(f"v032_phase_b_{arm}"))
    got = run_helper(root, "g8", Path(workdir) / "g8.json",
                     [Path(workdir) / "v32_phase_b_A.csv", Path(workdir) / "v32_phase_b_B.csv"])
    mism = 0
    for arm in "AB":
        w = world["v32"][arm]
        for i, name in enumerate(names):
            mism += got[arm].get(nkey(name)) != [int(x) for x in w.k[i]]
    return {"gate": "G8", "passed": mism == 0, "units": len(names), "mismatches": mism}


# ----------------------------------------------------------------------------- the swap draws (sections 4.5, 10)
def swap_draws(seed, n_cells, n_draws=N_DRAWS):
    """Draws 1..N in sequence; each is one rng.integers(0, 2, size=n_cells, dtype=int64) call; 1 = swap."""
    rng = np.random.default_rng(seed)
    S = np.empty((n_draws, n_cells), dtype=np.int8)
    for d in range(n_draws):
        S[d] = rng.integers(0, 2, size=n_cells, dtype=np.int64)
    return S


def swap_shift(S, Xa, Xb, units):
    """K*_a = K_a - shift, K*_b = K_b + shift, shift = S @ (X_a - X_b) over the chosen units. The float64
    product is exact: entries are 0/1 and -1/0/1, sums are integers far below 2**53."""
    Dm = Xa[:, units].astype(np.float64) - Xb[:, units].astype(np.float64)
    return np.rint(S.astype(np.float64) @ Dm).astype(np.int64)


# ----------------------------------------------------------------------------- per-draw statistics (integer)
def cat_groups(cat_of_units):
    """{c: positions} over the units of a context, in category order."""
    g = defaultdict(list)
    for i, c in enumerate(cat_of_units):
        g[int(c)].append(i)
    return {c: np.array(v) for c, v in sorted(g.items())}


def int_bands(V, kind, groups, thresholds=None):
    """Bands on integer-scaled values V (N x n). fixed: B0..B4 with integer thresholds; rel: three
    within-category quartile bands (rel_band)."""
    if kind == "fixed":
        t1, t2, t3 = thresholds
        return (V > 0).astype(np.int8) + (V >= t1) + (V >= t2) + (V >= t3)
    out = np.empty(V.shape, dtype=np.int8)
    for c, idx in groups.items():
        sub = V[:, idx]
        n = len(idx)
        hi = (sub[:, None, :] > sub[:, :, None]).sum(axis=2)
        lo = (sub[:, None, :] < sub[:, :, None]).sum(axis=2)
        top, bot = 4 * hi < n, 4 * lo < n
        out[:, idx] = np.where(top == bot, 1, np.where(top, 2, 0))
    return out


def quart_int(V, groups):
    top = np.zeros(V.shape, dtype=bool)
    bot = np.zeros(V.shape, dtype=bool)
    for c, idx in groups.items():
        sub = V[:, idx]
        n = len(idx)
        top[:, idx] = 4 * (sub[:, None, :] > sub[:, :, None]).sum(axis=2) < n
        bot[:, idx] = 4 * (sub[:, None, :] < sub[:, :, None]).sum(axis=2) < n
    return top, bot


def draw_stats(VA, VB, KA, groups, kind, thresholds, persistence):
    """Everything the notes need per draw, on integer arrays (N x n). Observed values are this
    function applied to one draw with no swap, so observed and null share one code path."""
    dV = VB - VA
    st = {"dV": dV, "S": {}, "nD": {}, "SSD": {}}
    for c, idx in groups.items():
        Sc = dV[:, idx].sum(axis=1)
        nD = len(idx) * dV[:, idx] - Sc[:, None]
        st["S"][c], st["nD"][c] = Sc, nD
        st["SSD"][c] = (nD.astype(np.int64) ** 2).sum(axis=1)
    ba, bb = int_bands(VA, kind, groups, thresholds), int_bands(VB, kind, groups, thresholds)
    st["ba"], st["bb"] = ba, bb
    mv = bb.astype(np.int64) - ba
    st["move"] = mv
    if persistence:
        ta, oa = quart_int(VA, groups)
        tb, ob = quart_int(VB, groups)
        st["top_a"], st["top_both"] = ta, ta & tb
        st["bot_a"], st["bot_both"] = oa, oa & ob
        st["zero_a"] = KA == 0
    return st


def sev_counts(st, idx):
    mv = st["move"][:, idx]
    return {"risers": (mv > 0).sum(axis=1), "fallers": (mv < 0).sum(axis=1), "unchanged": (mv == 0).sum(axis=1),
            "changed": (mv != 0).sum(axis=1), "move_sum": mv.sum(axis=1), "abs_move_sum": np.abs(mv).sum(axis=1),
            "two_plus": (np.abs(mv) >= 2).sum(axis=1)}


def pers_counts(st, idx):
    za = st["zero_a"][:, idx]
    return {"top": (st["top_both"][:, idx].sum(axis=1), st["top_a"][:, idx].sum(axis=1)),
            "bottom": (st["bot_both"][:, idx].sum(axis=1), st["bot_a"][:, idx].sum(axis=1)),
            "bottom_nonzero": ((st["bot_both"][:, idx] & ~za).sum(axis=1), (st["bot_a"][:, idx] & ~za).sum(axis=1))}


def share_list(num, den):
    return [F(int(a), int(b)) if b else None for a, b in zip(num, den)]


def pct_int(arr, div=1):
    """pct_summary for integer per-draw values divided by a fixed positive integer (exact, fast)."""
    v = np.sort(np.asarray(arr, dtype=np.int64))
    return {"n": len(v), "p2_5": F(int(nearest_rank(v, F(5, 2))), div), "p97_5": F(int(nearest_rank(v, F(195, 2))), div),
            "mean": F(int(v.sum()), len(v) * div)}


def pct_summary(vals):
    """2.5th and 97.5th nearest-rank percentiles of exact values (None values are left out)."""
    v = sorted(x for x in vals if x is not None)
    if not v:
        return {"n": 0}
    return {"n": len(v), "p2_5": nearest_rank(v, F(5, 2)), "p97_5": nearest_rank(v, F(195, 2)),
            "mean": sum(v, F(0)) / len(v)}


# ----------------------------------------------------------------------------- Note A, observed (sections 4.1-4.4)
def boundary_class(va, vb, measure):
    top = F(1) if measure == "pi" else F(100)
    if va == 0 and vb == 0:
        return "zero"
    if va == top and vb == top:
        return "full"
    return ""


BOUNDARY_TEXT = {"zero": "no change (not named at either wave)",
                 "full": "no change (named in every answer at both waves)"}


def observed_split(wa, wb, units, groups, measure):
    """Per position i of `units`: dP, dC, dD, the LOO pair, provider parts (pi) or the recognition and
    recall parts (P), and the boundary class. Exact Fractions."""
    va = [value(wa, u, measure) for u in units]
    vb = [value(wb, u, measure) for u in units]
    out = [None] * len(units)
    for c, idx in groups.items():
        n = len(idx)
        Ca = sum((va[i] for i in idx), F(0)) / n
        Cb = sum((vb[i] for i in idx), F(0)) / n
        dC = Cb - Ca
        prov_cat = None
        if measure == "pi":
            prov_cat = [F(1, 3) * (sum((wb.q(units[i], p) for i in idx), F(0)) / n
                                   - sum((wa.q(units[i], p) for i in idx), F(0)) / n) for p in range(3)]
        else:
            ra = [wa.rec_share(units[i]) for i in idx]
            rb = [wb.rec_share(units[i]) for i in idx]
            pa = [wa.pi(units[i]) for i in idx]
            pb = [wb.pi(units[i]) for i in idx]
            rec_cat = F(100, 3) * (sum(rb, F(0)) - sum(ra, F(0))) / n
            pi_cat = F(200, 3) * (sum(pb, F(0)) - sum(pa, F(0))) / n
        for j, i in enumerate(idx):
            dP = vb[i] - va[i]
            loo_dC = ((sum((vb[x] for x in idx), F(0)) - vb[i]) - (sum((va[x] for x in idx), F(0)) - va[i])) / (n - 1)
            rec = {"va": va[i], "vb": vb[i], "dP": dP, "dC": dC, "dD": dP - dC, "loo_dC": loo_dC,
                   "loo_dD": dP - loo_dC, "boundary": boundary_class(va[i], vb[i], measure)}
            if measure == "pi":
                own = [F(1, 3) * (wb.q(units[i], p) - wa.q(units[i], p)) - prov_cat[p] for p in range(3)]
                rec["prov_cat"], rec["prov_own"] = prov_cat, own
                rec["prov_own_loo"] = [o * F(n, n - 1) for o in own]
            else:
                rec["rec_cat"] = rec_cat
                rec["rec_own"] = F(100, 3) * (rb[j] - ra[j]) - rec_cat
                rec["pi_cat"] = pi_cat
                rec["pi_own"] = F(200, 3) * (pb[j] - pa[j]) - pi_cat
            out[i] = rec
    return out


def ss_parts(split, groups):
    per = {}
    for c, idx in groups.items():
        n = len(idx)
        ssc = n * split[idx[0]]["dC"] ** 2
        ssd = sum((split[i]["dD"] ** 2 for i in idx), F(0))
        per[c] = {"SS_C": ssc, "SS_D": ssd, "share_C": ssc / (ssc + ssd) if ssc + ssd else None}
        assert sum((split[i]["dP"] ** 2 for i in idx), F(0)) == ssc + ssd           # no cross term (4.1)
    tc = sum((v["SS_C"] for v in per.values()), F(0))
    td = sum((v["SS_D"] for v in per.values()), F(0))
    return per, {"SS_C": tc, "SS_D": td, "share_C": tc / (tc + td) if tc + td else None}


def provider_note(dD, own):
    """Section 4.4: a provider is named when its unit-specific part has the sign of dD and at least half
    of its size; several qualifying providers are named, larger first; none when dD = 0."""
    if dD == 0 or own is None:
        return ""
    q = [(abs(o), p) for p, o in enumerate(own) if o != 0 and (o > 0) == (dD > 0) and 2 * abs(o) >= abs(dD)]
    if not q:
        return ""
    q.sort(key=lambda t: (-t[0], t[1]))
    return "; mostly " + " and ".join(PROVIDERS[p] for _, p in q)


def line(kind, rec, label, measure, caution=False, span_parts=None):
    head = "Presence" if measure == "pi" else "Presence score"
    if rec["boundary"]:
        return BOUNDARY_TEXT[rec["boundary"]]
    if span_parts:
        (pn, cv), (inter, br) = span_parts
        txt = (f"{head} {fmt3(rec['dP'])}: category average {fmt3(rec['dC'])} (PANEL {fmt3(pn)} and CATEGORY "
               f"{fmt3(cv)}); this brand beside it {fmt3(rec['dD'])} (INTERACTION {fmt3(inter)} and BRAND "
               f"{fmt3(br)}, no noise test)")
    else:
        a, b = ("PANEL", "INTERACTION") if kind == "panel" else ("CATEGORY", "BRAND")
        txt = (f"{head} {fmt3(rec['dP'])}: category average {fmt3(rec['dC'])} ({a}); this brand beside it "
               f"{fmt3(rec['dD'])} ({b}, {label})")
    txt += provider_note(rec["dD"], rec.get("prov_own"))
    return txt + (CAUTION if caution else "") + "."


# ----------------------------------------------------------------------------- one context (primary or a sensitivity)
def ctx_wave(world, ctx, t):
    return world["waves"][(t, ctx["coding"], ctx["cond"] if t in ("t4", "t5") else "S0")]


def table_counts(ba, bb, idx, nb, ns_a=(), ns_b=()):
    """(nb+1) x (nb+1) counts: rows start band, columns end band, last row/column 'not scored'."""
    T = [[0] * (nb + 1) for _ in range(nb + 1)]
    for i in idx:
        r = nb if i in ns_a else int(ba[i])
        c = nb if i in ns_b else int(bb[i])
        T[r][c] += 1
    return T


def row_shares(T):
    return [[F(x, sum(row)) for x in row] if sum(row) >= 5 else None for row in T]


def severity_exact(ba, bb, idx):
    mv = [int(bb[i]) - int(ba[i]) for i in idx]
    n = len(mv)
    r, f = sum(m > 0 for m in mv), sum(m < 0 for m in mv)
    return {"n": n, "risers": r, "fallers": f, "unchanged": n - r - f, "risers_to_fallers": f"{r} : {f}",
            "avg_band_move": F(sum(mv), n), "mean_abs_band_move": F(sum(abs(m) for m in mv), n),
            "share_two_plus": F(sum(abs(m) >= 2 for m in mv), n), "changed": r + f}


def analyze(world, ctx, draws, n_draws=N_DRAWS):
    """Note A and Note B for one context. ctx: name, coding (SQ/PUB), cond (S0/S1), units (omnibus indices),
    measure (pi/P), bands (fixed/rel), pairs (subset of steps/spans/V32)."""
    units, measure, kind = list(ctx["units"]), ctx["measure"], ctx["bands"]
    cat = world["cat"][units]
    groups = cat_groups(cat)
    pos = {u: i for i, u in enumerate(units)}
    names = [world["units"][u] for u in units]
    res = {"context": ctx["name"], "pairs": {}, "units": names}
    W = {t: ctx_wave(world, ctx, t) for t in WAVES}
    if ctx.get("j1"):
        W["t4"] = with_recog(W["t4"], world["j1_t4_recog"])
    if measure == "P":                                    # units without a P at some wave leave S-P
        keep = [u for u in units if all(W[t].P(u) is not None for t in WAVES)]
        res["units_without_P"] = [world["units"][u] for u in units if u not in keep]
        units = keep
        cat = world["cat"][units]
        groups = cat_groups(cat)
        pos = {u: i for i, u in enumerate(units)}
    nb = 5 if kind == "fixed" else 3
    steps = {}
    for name, (a, b) in list(STEPS.items()) + [("L13", ("t1", "t3"))]:
        if name not in ctx["pairs"] and not (name != "L13" and set(ctx["pairs"]) & {"X35", "X15"}):
            continue
        steps[name] = observed_split(W[a], W[b], units, groups, measure)
    for name in [p for p in ctx["pairs"] if p in steps or p in ("X35", "X15", "V32")]:
        res["pairs"][name] = pair_result(world, ctx, name, steps, W, units, groups, pos, draws, n_draws, nb)
    return res


def pair_waves(name):
    if name in STEPS:
        return STEPS[name]
    if name == "L13":
        return ("t1", "t3")
    if name == "X35":
        return ("t3", "t5")
    if name == "X15":
        return ("t1", "t5")
    return None


def span_split(steps, name, units, Wa, Wb, measure):
    """X35 and X15: each effect is the exact sum of its steps' effects (section 4.1)."""
    parts = SPANS[name]
    out = []
    for i, u in enumerate(units):
        pn = steps["S34"][i]["dC"]
        cv = sum((steps[s][i]["dC"] for s in parts if s != "S34"), F(0))
        br = sum((steps[s][i]["dD"] for s in parts if s != "S34"), F(0))
        inter = steps["S34"][i]["dD"]
        va, vb = value(Wa, u, measure), value(Wb, u, measure)
        dP = vb - va
        rec = {"va": va, "vb": vb, "dP": dP, "dC": pn + cv, "dD": inter + br, "PANEL": pn, "CATEGORY": cv,
               "BRAND": br, "INTERACTION": inter, "residual": dP - (pn + cv + br + inter),
               "boundary": boundary_class(va, vb, measure)}
        if measure == "pi":
            rec["prov_own"] = [sum((steps[s][i]["prov_own"][p] for s in parts), F(0)) for p in range(3)]
        out.append(rec)
    return out


def bands_exact(Wx, units, groups, measure, kind):
    vals = [value(Wx, u, measure) for u in units]
    if kind == "fixed":
        return [band_of(v) for v in vals]
    out = [None] * len(units)
    for c, idx in groups.items():
        top, bot = quartile_flags([vals[i] for i in idx])
        for j, i in enumerate(idx):
            out[i] = rel_band(top[j], bot[j])
    return out


def not_scored(world, ctx, W, t, units):
    """Section 5.2: positions of units whose substrate is not scored at wave t (fewer than 33 of 36
    answered on L6, fewer than 49 of 54 on N3 in the context's condition)."""
    w = W[t]
    if w.panel == "L6":
        ans = world["answered"][t]
        per_sub = {s: sum(ans.get((s, m), 0) for m in L6) for s in SUBS}
    else:
        ans = world["answered"][f"{t}_{ctx['coding']}"]
        per_sub = {s: sum(n for (s2, m, cond, run), n in ans.items() if s2 == s and cond == ctx["cond"])
                   for s in SUBS}
    bad = {s for s, n in per_sub.items() if n < NOT_SCORED_FLOOR[w.panel]}
    return {i for i, u in enumerate(units) if world["units"][u][0] in bad}


def null_block(world, ctx, name, W, a, b, units, groups, measure, kind, draws, n_draws, split, persistence):
    seed = SEEDS["S45_S1"] if (name == "S45" and ctx["cond"] == "S1") else SEEDS[name]
    Sd = draws(seed, W[a].X.shape[0])
    shift = swap_shift(Sd, W[a].X, W[b].X, units)
    Ka, Kb = W[a].K[units], W[b].K[units]
    Aa, Ab, B, scale = affine(W[a], W[b], units, measure)
    thr = None
    if kind == "fixed":
        den = W[a].den
        thr = (den // 6, den // 2, 5 * den // 6)
        assert 6 * thr[0] == den and 2 * thr[1] == den and 6 * thr[2] == 5 * den
    VA0, VB0 = (Aa + B * Ka)[None, :], (Ab + B * Kb)[None, :]
    st0 = draw_stats(VA0, VB0, Ka[None, :], groups, kind, thr, persistence)
    KA, KB = Ka[None, :] - shift, Kb[None, :] + shift
    st = draw_stats(Aa + B * KA, Ab + B * KB, KA, groups, kind, thr, persistence)
    N = shift.shape[0]
    out = {"seed": seed, "draws": N, "n_cells": int(W[a].X.shape[0])}
    # Note A: p_D, p_C, SS_D null
    pD, pC = {}, {}
    Lc = 1
    for c, idx in groups.items():
        Lc = lcm(Lc, len(idx))
    pooled = np.zeros(N, dtype=object)
    pooled0 = 0
    per_cat_ss = {}
    for c, idx in groups.items():
        cnt = (np.abs(st["nD"][c]) >= np.abs(st0["nD"][c][0])[None, :]).sum(axis=0)
        for j, i in enumerate(idx):
            pD[i] = F(1 + int(cnt[j]), N + 1)
            # the integer path must equal the exact Fraction path (observed)
            assert F(int(st0["nD"][c][0][j]), len(idx)) * scale == split[i]["dD"]
        pC[c] = F(1 + int((np.abs(st["S"][c]) >= abs(int(st0["S"][c][0]))).sum()), N + 1)
        f = (Lc // len(idx)) ** 2
        pooled = pooled + st["SSD"][c].astype(object) * f
        pooled0 += int(st0["SSD"][c][0]) * f
        sc = sorted(int(x) for x in st["SSD"][c])
        unit = scale ** 2 / len(idx) ** 2
        per_cat_ss[c] = {"null_mean_SS_D": F(sum(sc), N) * unit, "null_p95_SS_D": nearest_rank(sc, 95) * unit,
                         "observed_SS_D": int(st0["SSD"][c][0]) * unit}
    unit = scale ** 2 / Lc ** 2
    srt = sorted(int(x) for x in pooled)
    out["SS_D_pooled"] = {"observed": pooled0 * unit, "null_mean": F(sum(srt), N) * unit,
                          "null_p95": nearest_rank(srt, 95) * unit}
    out["SS_D_per_category"] = per_cat_ss
    out["reading_rule_1_within"] = pooled0 * unit <= out["SS_D_pooled"]["null_p95"]
    out["pD"], out["pC"] = pD, pC
    # Note B: expected tables, severity and persistence percentiles
    nbands = 5 if kind == "fixed" else 3
    exp = {}
    for scope, idx in [("pooled", np.arange(len(units)))] + [(SUBS[c], idx) for c, idx in groups.items()]:
        code = st["ba"][:, idx].astype(np.int64) * nbands + st["bb"][:, idx]
        cnt = np.bincount(code.ravel(), minlength=nbands * nbands)
        exp[scope] = [[F(int(cnt[r * nbands + c2]), N) for c2 in range(nbands)] for r in range(nbands)]
        sv = sev_counts(st, idx)
        n = len(idx)
        exp[scope + "|pct"] = {
            "risers": pct_int(sv["risers"]), "fallers": pct_int(sv["fallers"]),
            "changed": pct_int(sv["changed"]), "avg_band_move": pct_int(sv["move_sum"], n)}
        if persistence:
            pc = pers_counts(st, idx)
            exp[scope + "|pct"].update({k: pct_summary(share_list(*v)) for k, v in pc.items()})
    out["noteB_null"] = exp
    # section 5.8 noise widths, per observed start band (fixed bands, recall Presence)
    if kind == "fixed" and measure == "pi":
        nonb = [i for i in range(len(units)) if not split[i]["boundary"] and split[i]["dP"] != 0]
        start = [int(x) for x in st0["ba"][0]]
        absd = np.abs(st["dV"])
        widths = {}
        for k in range(5):
            cols = [i for i in nonb if start[i] == k]
            if cols:
                v = np.sort(absd[:, cols].ravel())
                widths[k] = int(nearest_rank(v, 95)) * scale
        allv = np.sort(absd[:, nonb].ravel()) if nonb else None
        out["noise_widths"] = {"per_start_band": {f"B{k}": v for k, v in widths.items()},
                               "pooled": int(nearest_rank(allv, 95)) * scale if allv is not None and len(allv) else None}
    return out


def replicate_baseline(world, ctx, W, units, groups, kind):
    """Sections 4.6 and 5.7 (S45 only): single runs of N3 (n/18 grid); 6 within-wave and 9 cross-wave
    run pairs; mean SS_D, share of units changing band and mean absolute band move; X - W."""
    def run_K(w, r):
        rows = [i for i, c in enumerate(w.cells) if c[3] == r]
        return w.X[rows][:, units].sum(axis=0).astype(np.int64)
    K = {(t, r): run_K(W[t], r) for t in ("t4", "t5") for r in (1, 2, 3)}
    within = [(("t4", a), ("t4", b)) for a, b in ((1, 2), (1, 3), (2, 3))] + \
             [(("t5", a), ("t5", b)) for a, b in ((1, 2), (1, 3), (2, 3))]
    cross = [(("t4", a), ("t5", b)) for a in (1, 2, 3) for b in (1, 2, 3)]
    thr = (3, 9, 15)

    def stats(pairs):
        acc = defaultdict(lambda: F(0))
        for x, y in pairs:
            st = draw_stats(K[x][None, :], K[y][None, :], K[x][None, :], groups, kind, thr, False)
            for c, idx in groups.items():
                ssd = F(int(st["SSD"][c][0]), (18 * len(idx)) ** 2)
                acc[("SS_D", SUBS[c])] += ssd
                acc[("SS_D", "pooled")] += ssd
                mv = st["move"][0, idx]
                acc[("changed", SUBS[c])] += F(int((mv != 0).sum()), len(idx))
                acc[("abs_move", SUBS[c])] += F(int(np.abs(mv).sum()), len(idx))
            mv = st["move"][0]
            acc[("changed", "pooled")] += F(int((mv != 0).sum()), len(units))
            acc[("abs_move", "pooled")] += F(int(np.abs(mv).sum()), len(units))
        return {k: v / len(pairs) for k, v in acc.items()}
    Wm, Xm = stats(within), stats(cross)
    return {f"{k[0]}|{k[1]}": {"W": Wm[k], "X": Xm[k], "X_minus_W": Xm[k] - Wm[k]} for k in Wm}


def pair_result(world, ctx, name, steps, W, units, groups, pos, draws, n_draws, nb):
    measure, kind = ctx["measure"], ctx["bands"]
    out = {"pair": name}
    if name == "V32":
        keep = set(units)
        vpos = [i for i, u in enumerate(world["v32"]["units"]) if u in keep]
        Wa, Wb = world["v32"]["A"], world["v32"]["B"]
        if measure == "P" and any(Wa.P(i) is None or Wb.P(i) is None for i in vpos):
            vpos = [i for i in vpos if Wa.P(i) is not None and Wb.P(i) is not None]
        g = {3: np.arange(len(vpos))}
        split_full = observed_split(Wa, Wb, vpos, g, measure)
        unit_ids = [world["v32"]["units"][i] for i in vpos]
        kindp, null = "panel", None
        ba, bb = bands_exact(Wa, vpos, g, measure, kind), bands_exact(Wb, vpos, g, measure, kind)
        out_units, gg = unit_ids, g
        ns_a = ns_b = set()
    else:
        a, b = pair_waves(name)
        Wa, Wb = W[a], W[b]
        if name in ("X35", "X15"):
            split_full = span_split(steps, name, units, Wa, Wb, measure)
        else:
            split_full = steps[name]
        kindp = "panel" if name == "S34" else ("span" if name in ("X35", "X15") else "fixed")
        null = None
        if name in NULL_PAIRS:
            null = null_block(world, ctx, name, W, a, b, units, groups, measure, kind, draws, n_draws, split_full,
                              name in PERSISTENCE_SPANS)
        ba, bb = bands_exact(Wa, units, groups, measure, kind), bands_exact(Wb, units, groups, measure, kind)
        out_units, gg = units, groups
        ns_a, ns_b = not_scored(world, ctx, W, a, units), not_scored(world, ctx, W, b, units)
        if name == "L13":                                    # residual against the sum of S12 and S23
            for i in range(len(units)):
                r = split_full[i]
                r["residual"] = r["dP"] - (steps["S12"][i]["dC"] + steps["S23"][i]["dC"]
                                            + steps["S12"][i]["dD"] + steps["S23"][i]["dD"])
                assert r["dC"] == steps["S12"][i]["dC"] + steps["S23"][i]["dC"]
    # ---- Note A
    # section 4.3 rule 4: on the pairs with a noise label, a unit with dP = 0 gets the fixed line, no label,
    # and leaves the BH family, its count and the widths; its p_D stays in the file, unlabelled
    unchanged = {i for i in range(len(out_units))
                 if null and not split_full[i]["boundary"] and split_full[i]["dP"] == 0}
    rows = []
    nonb = [i for i in range(len(out_units)) if not split_full[i]["boundary"] and i not in unchanged]
    labels, q = {}, {}
    if null:
        ps = [null["pD"][i] for i in nonb]
        qs = bh(ps)
        q = {i: qq for i, qq in zip(nonb, qs)}
    caution = bool(null and null["reading_rule_1_within"])
    for i, u in enumerate(out_units):
        r = split_full[i]
        c = int(world["cat"][u])
        unch = i in unchanged
        if null and not r["boundary"] and not unch:
            lab_bh = "beyond noise" if q[i] < ALPHA else "within noise"
            lab_un = "beyond noise" if null["pD"][i] < ALPHA else "within noise"
        else:
            lab_bh = lab_un = "" if (r["boundary"] or unch) else "no noise test"
        span_parts = ((r["PANEL"], r["CATEGORY"]), (r["INTERACTION"], r["BRAND"])) if kindp == "span" else None
        txt = NO_CHANGE_TEXT[measure] if unch else line(
            "panel" if kindp == "panel" else "fixed", r, lab_bh if null else "no noise test", measure,
            caution and not r["boundary"], span_parts)
        row = {"context": ctx["name"], "pair": name, "substrate": world["units"][u][0], "brand": world["units"][u][1],
               "boundary": r["boundary"] or ("unchanged" if unch else ""), "value_start": fr(r["va"]), "value_end": fr(r["vb"]),
               "dP": fr(r["dP"]), "dP_display": fmt3(r["dP"]), "category_part": fr(r["dC"]),
               "unit_part": fr(r["dD"]), "residual": fr(r.get("residual", r["dP"] - r["dC"] - r["dD"])),
               "p_D": fr(null["pD"][i]) if null and not r["boundary"] else "",
               "BH_q": fr(q[i]) if i in q else "",
               "p_C": fr(null["pC"][c]) if null else "", "label_BH": lab_bh, "label_unadjusted": lab_un,
               "line": txt}
        if kindp == "span":
            row.update({k: fr(r[k]) for k in ("PANEL", "CATEGORY", "BRAND", "INTERACTION")})
        if "loo_dC" in r:
            row.update({"loo_category_part": fr(r["loo_dC"]), "loo_unit_part": fr(r["loo_dD"])})
        if measure == "pi" and r.get("prov_own") is not None:
            for p, pn in enumerate(PROVIDERS):
                row[f"{pn}_own"] = fr(r["prov_own"][p])
                if r.get("prov_cat") is not None:
                    row[f"{pn}_category"] = fr(r["prov_cat"][p])
        if measure == "P" and "rec_own" in r:
            row.update({"recognition_category": fr(r["rec_cat"]), "recognition_own": fr(r["rec_own"]),
                        "recall_category": fr(r["pi_cat"]), "recall_own": fr(r["pi_own"]),
                        "recognition_noise_label": "no noise test"})       # section 8, S-P (R44 NS3)
        if r["boundary"] or unch:              # section 4.3 (1), (4): no split, no provider part, no label
            keep = ("context", "pair", "substrate", "brand", "boundary", "value_start", "value_end",
                    "dP", "dP_display", "residual", "line") + (("p_D",) if unch else ())
            for key in list(row):
                if key not in keep:
                    row[key] = ""
        labels[u] = (lab_bh, lab_un)
        rows.append(row)
    resid = max((abs(F(row["residual"])) if row["residual"] else F(0)) for row in rows)
    if resid != 0:
        raise GateFailure(f"Note A: residual {resid} on {name} (a code fault; section 4.9)")
    m = len(nonb)
    summ = {"pair": name, "kind": kindp, "units": len(out_units),
            "boundary_units": sum(1 for i in range(len(out_units)) if split_full[i]["boundary"]),
            "unchanged_units_rule_4": len(unchanged),
            "unchanged_by_category": dict(Counter(SUBS[int(world["cat"][out_units[i]])] for i in unchanged)),
            "boundary_by_category": dict(Counter(SUBS[int(world["cat"][out_units[i]])] for i in range(len(out_units))
                                                 if split_full[i]["boundary"])),
            "largest_abs_residual": resid,
            "unit_weighted_mean_category_part": sum((split_full[i]["dC"] for i in range(len(out_units))), F(0)) / len(out_units)}
    if kindp != "span":
        per, pooled = ss_parts(split_full, gg)
        summ["SS"] = {"pooled": pooled, **{SUBS[c]: v for c, v in per.items()}}
    if null:
        summ.update({"units_beyond_noise_unadjusted": sum(null["pD"][i] < ALPHA for i in nonb),
                     "units_beyond_noise_BH": sum(q[i] < ALPHA for i in nonb),
                     "expected_unadjusted_under_global_null": ALPHA * m, "m_unit_tests": m,
                     "SS_D_null": null["SS_D_pooled"], "SS_D_null_per_category": null["SS_D_per_category"],
                     "reading_rule_1_within_baseline": null["reading_rule_1_within"],
                     "p_C": {SUBS[c]: v for c, v in null["pC"].items()}, "seed": null["seed"], "draws": null["draws"]})
    if name == "S45" and measure == "pi":
        summ["replicate_baseline"] = replicate_baseline(world, ctx, W, units, groups, kind)
    out["noteA_rows"], out["noteA_summary"], out["labels"] = rows, summ, labels
    # ---- Note B
    tabs, sev = {}, {}
    scopes = [("pooled", list(range(len(out_units))))] + [(SUBS[c], list(idx)) for c, idx in gg.items()]
    for scope, idx in scopes:
        T = table_counts(ba, bb, idx, nb, ns_a, ns_b)
        tabs[scope] = {"plain": T, "row_shares": row_shares(T)}
        if kind == "fixed":
            Tc = table_counts([coarse(x) for x in ba], [coarse(x) for x in bb], idx, 3, ns_a, ns_b)
            tabs[scope]["coarse"], tabs[scope]["coarse_row_shares"] = Tc, row_shares(Tc)
        sev[scope] = severity_exact(ba, bb, idx)
        if kind == "rel":                                     # choice 13: each band's size per wave
            sev[scope]["band_sizes"] = {"start": [sum(1 for i in idx if ba[i] == k) for k in range(3)],
                                        "end": [sum(1 for i in idx if bb[i] == k) for k in range(3)]}
        sev[scope]["closed_before_start_registry"] = sum(1 for i in idx if out_units[i] in world.get("closed_before", set()))
        sev[scope]["closed_during_span_program_record"] = "none recorded"
        if null:
            ex = null["noteB_null"][scope]
            tabs[scope]["null_expected"] = ex
            tabs[scope]["observed_minus_expected"] = [[T[r][c2] - ex[r][c2] for c2 in range(nb)] for r in range(nb)]
            pc = null["noteB_null"][scope + "|pct"]
            sev[scope]["null_percentiles"] = pc
            ch = sev[scope]["changed"]
            sev[scope]["reading_rule_1"] = ("more than the baseline" if ch > pc["changed"]["p97_5"] else
                                            "less than the baseline" if ch < pc["changed"]["p2_5"] else
                                            "within the baseline")
    if null and name in PERSISTENCE_SPANS:
        pers = persistence_exact(Wa, Wb, out_units, gg, measure)
        out["persistence"] = pers
    if null and kind == "fixed" and measure == "pi" and null.get("noise_widths"):
        w_by = null["noise_widths"]["per_start_band"]
        ends = [value(Wb, u, measure) for u in out_units]
        sb = [sticky_band(ba[i], ends[i], w_by.get(f"B{ba[i]}", F(0))) for i in range(len(out_units))]
        for scope, idx in scopes:
            tabs[scope]["sticky"] = table_counts(ba, sb, idx, nb, ns_a, ns_b)
            sev[scope]["sticky_held_in_B1_at_zero"] = sum(1 for i in idx if ba[i] == 1 and ends[i] == 0 and sb[i] == 1)
        out["noise_widths"] = null["noise_widths"]
    out["noteB_tables"], out["severity"] = tabs, sev
    out["bands"] = {u: (int(ba[i]), int(bb[i])) for i, u in enumerate(out_units)}
    return out


def persistence_exact(Wa, Wb, units, groups, measure):
    va = [value(Wa, u, measure) for u in units]
    vb = [value(Wb, u, measure) for u in units]
    zero_a = [Wa.pi(u) == 0 for u in units]
    res, tot = {}, defaultdict(lambda: [0, 0])
    for c, idx in groups.items():
        ta, oa = quartile_flags([va[i] for i in idx])
        tb, ob = quartile_flags([vb[i] for i in idx])
        d = {"top": (sum(x and y for x, y in zip(ta, tb)), sum(ta)),
             "bottom": (sum(x and y for x, y in zip(oa, ob)), sum(oa)),
             "bottom_nonzero": (sum(x and y and not zero_a[i] for x, y, i in zip(oa, ob, idx)),
                                sum(x and not zero_a[i] for x, i in zip(oa, idx)))}
        res[SUBS[c]] = {k: {"num": n, "den": dn, "share": F(n, dn) if dn else None, "quartile_size": dn}
                        for k, (n, dn) in d.items()}
        for k, (n, dn) in d.items():
            tot[k][0] += n
            tot[k][1] += dn
    res["pooled"] = {k: {"num": n, "den": dn, "share": F(n, dn) if dn else None} for k, (n, dn) in tot.items()}
    return res


# ----------------------------------------------------------------------------- contexts (section 8) and the run
ALL_PAIRS = ("S12", "S23", "S34", "S45", "L13", "X35", "X15", "V32")


def contexts(world, with_v32=True):
    U = list(range(len(world["units"])))
    pairs = ALL_PAIRS if with_v32 else ALL_PAIRS[:-1]
    base = {"coding": "SQ", "cond": "S0", "units": U, "measure": "pi", "bands": "fixed", "pairs": pairs}
    coi = [u for u in U if world["units"][u] not in COI]
    once = [u for u in U if world["units"][u] != ONCE_DROP]
    out = [dict(base, name="primary"), dict(base, name="S-PUB", coding="PUB"), dict(base, name="S-COI", units=coi),
           dict(base, name="S-ONCE", units=once), dict(base, name="S-REL", bands="rel"),
           dict(base, name="S-S1", cond="S1", pairs=("S45",)), dict(base, name="S-P", measure="P", bands="rel")]
    if world.get("j1_t4_recog"):                               # choice 19: S45, spirits, judge held constant
        spirits = [u for u in U if world["units"][u][0] == "v0.23"]
        out.append(dict(base, name="S-P-J1", measure="P", bands="rel", pairs=("S45",), units=spirits, j1=True))
    return out


def with_recog(w, override):
    """A copy of wave w whose recognition codes are replaced for the units in override."""
    rec = [list(x) for x in w.recog]
    for u, codes in override.items():
        rec[u] = list(codes)
    return WaveData(w.name, w.panel, w.models, w.runs, w.k, w.X, w.cells, rec, w.answered)


def trending(world, res):
    """Section 5.4: on L6 over t1, t2, t3, the share of units whose band fell at least once and never rose
    (trending down), and the mirror (trending up); pooled and per category."""
    if "S12" not in res["pairs"] or "S23" not in res["pairs"]:
        return None
    b12, b23 = res["pairs"]["S12"]["bands"], res["pairs"]["S23"]["bands"]
    out = defaultdict(lambda: [0, 0, 0])
    for u, (x1, x2) in b12.items():
        _, x3 = b23[u]
        down = (x2 < x1 or x3 < x2) and x2 <= x1 and x3 <= x2
        up = (x2 > x1 or x3 > x2) and x2 >= x1 and x3 >= x2
        for scope in ("pooled", world["units"][u][0]):
            out[scope][0] += 1
            out[scope][1] += down
            out[scope][2] += up
    return {k: {"n": n, "trending_down": F(d, n), "trending_up": F(up, n)} for k, (n, d, up) in out.items()}


def differences(world, prim, sens):
    """Units and pairs whose label or band move differs from the primary (section 8)."""
    out = []
    for name, pr in sens["pairs"].items():
        p0 = prim["pairs"].get(name)
        if not p0:
            continue
        for u, lab in pr["labels"].items():
            if u in p0["labels"] and p0["labels"][u][0] != lab[0]:
                out.append({"pair": name, "unit": list(world["units"][u]), "what": "label",
                            "primary": p0["labels"][u][0], "sensitivity": lab[0]})
        for u, (a, b) in pr["bands"].items():
            if u in p0["bands"] and (p0["bands"][u][1] - p0["bands"][u][0]) != (b - a):
                out.append({"pair": name, "unit": list(world["units"][u]), "what": "band move",
                            "primary": p0["bands"][u][1] - p0["bands"][u][0], "sensitivity": b - a})
    return out


def make_draws(n_draws):
    cache = {}

    def draws(seed, n_cells):
        if (seed, n_cells) not in cache:
            cache[(seed, n_cells)] = swap_draws(seed, n_cells, n_draws)
        return cache[(seed, n_cells)]
    return draws


def score_all(world, n_draws=N_DRAWS, with_v32=True):
    draws = make_draws(n_draws)
    results = {}
    for ctx in contexts(world, with_v32):
        r = analyze(world, ctx, draws, n_draws)
        r["trending"] = trending(world, r)
        results[ctx["name"]] = r
    prim = results["primary"]
    for name, r in results.items():
        if name != "primary":
            r["differences_from_primary"] = differences(world, prim, r)
    # S-LOO: same draws; the leave-one-out unit part is n/(n-1) times the primary one in every draw, so
    # its p-values and labels equal the primary's (checked here); its split values are in every row.
    loo_bad = 0
    for name, pr in prim["pairs"].items():
        for row in pr["noteA_rows"]:
            if row.get("loo_unit_part") and row["unit_part"]:
                n = len([u for u in world["units"] if u[0] == row["substrate"]]) if name != "V32" else 24
                loo_bad += F(row["loo_unit_part"]) != F(row["unit_part"]) * F(n, n - 1)
    results["S-LOO"] = {"context": "S-LOO", "labels_differing_from_primary": [], "identity_failures": loo_bad,
                        "note": "category level without unit b; split values in the loo_* columns of every row"}
    results["S-S1"]["search_flags"] = {f"{w}|{m}": v for (w, m), v in world.get("search_flags", {}).items()}
    return results


SEEN_BEFORE_LOCK = [
    "S12 merged floor cell ('B0 or B1' to 'B0 or B1'), pooled: 56 of 57 published (v0.34)",
    "S23 merged floor cell, pooled and per category (v0.41 H_Phantom_LongPersistence, 56/58)",
    "S34 merged floor cell (v0.42 erratum: 43 of 58 published; 42 of 58 with t4 corrected)",
    "S45 merged floor cell (v0.45 section 2.8 item 3; paper r1)",
    "S34 unit-weighted mean of PANEL (+0.046 published; +0.051 with t4 corrected, t3 as published)",
    "S45 unit-weighted mean of CATEGORY (-0.003, v0.45 paper section 3.2)",
    "S45 reading under section 4.9 rule 1 and section 5.9 rule 1 (v0.45 H_Stab_Drift CONFIRMED, SR 0.997)",
    "V32 split and table (functions of v0.32's published counts_A and counts_B)",
    "Section 5.8 noise widths (index rules v1.0 line 57: a neighbouring figure on P)",
    "S-P on S45, automotive: recognition part zero (v0.22 Phase A coded tables identical at t4 and t5, by hash)"]


def jsonable(o):
    if isinstance(o, F):
        return {"exact": fr(o), "display": float(o)}
    if isinstance(o, dict):
        return {str(k) if not isinstance(k, tuple) else "|".join(map(str, k)): jsonable(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [jsonable(v) for v in o]
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.bool_,)):
        return bool(o)
    if isinstance(o, set):
        return sorted(jsonable(v) for v in o)
    return o


def write_outputs(results, world, outdir, gates):
    outdir = Path(outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    written = []
    for name, r in results.items():
        tag = "" if name == "primary" else f"_{name}"
        if "pairs" not in r:
            p = outdir / f"v130_note_a_summary{tag}.json"
            p.write_text(json.dumps(jsonable(r), indent=1, ensure_ascii=False))
            written.append(p)
            continue
        rows = [row for pr in r["pairs"].values() for row in pr["noteA_rows"]]
        cols = []
        for row in rows:
            cols += [k for k in row if k not in cols]
        p = outdir / f"v130_note_a_units{tag}.csv"
        with open(p, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=cols)
            w.writeheader()
            w.writerows(rows)
        written.append(p)
        sa = {"context": name, "gates": gates, "seen_before_lock": SEEN_BEFORE_LOCK,
              "pairs": {k: v["noteA_summary"] for k, v in r["pairs"].items()},
              "units_without_P": r.get("units_without_P"), "differences_from_primary": r.get("differences_from_primary")}
        p = outdir / f"v130_note_a_summary{tag}.json"
        p.write_text(json.dumps(jsonable(sa), indent=1, ensure_ascii=False))
        written.append(p)
        trows = []
        for pn, pr in r["pairs"].items():
            for scope, t in pr["noteB_tables"].items():
                for kindt in ("plain", "coarse", "sticky", "null_expected"):
                    if kindt not in t:
                        continue
                    for i, row in enumerate(t[kindt]):
                        for j, x in enumerate(row):
                            trows.append({"context": name, "pair": pn, "scope": scope, "table": kindt,
                                          "from": i, "to": j, "count": fr(x) if isinstance(x, F) else x})
        p = outdir / f"v130_note_b_tables{tag}.csv"
        with open(p, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["context", "pair", "scope", "table", "from", "to", "count"])
            w.writeheader()
            w.writerows(trows)
        written.append(p)
        sb = {"context": name, "seen_before_lock": SEEN_BEFORE_LOCK, "trending": r.get("trending"),
              "search_flags": r.get("search_flags"),
              "pairs": {k: {"severity": v["severity"], "persistence": v.get("persistence"),
                            "noise_widths": v.get("noise_widths"),
                            "row_shares": {s: t.get("row_shares") for s, t in v["noteB_tables"].items()},
                            "replicate_baseline": v["noteA_summary"].get("replicate_baseline")}
                        for k, v in r["pairs"].items()}}
        p = outdir / f"v130_note_b_summary{tag}.json"
        p.write_text(json.dumps(jsonable(sb), indent=1, ensure_ascii=False))
        written.append(p)
    return written


# ----------------------------------------------------------------------------- gate G7 (synthetic only)
def synthetic_world(seed=130099, n_per_cat=(16, 24, 24, 24, 24), zero_units=3, full_units=1):
    """An in-memory world on synthetic answers (no file): five waves on L6/N3, S0 and S1, both codings
    equal, V32 on the fourth category. Some units are never named (boundary) or always named."""
    rng = np.random.default_rng(seed)
    units = [(SUBS[c], f"u{c}_{i:02d}") for c, n in enumerate(n_per_cat) for i in range(n)]
    cat = np.array([SUBS.index(s) for s, _ in units])
    order = {s: [f"q{j}" for j in range(1, 7)] for s in SUBS}
    world = {"units": units, "uidx": {u: i for i, u in enumerate(units)}, "cat": cat, "order": order,
             "fmap": {s: {p: p for p in order[s]} for s in SUBS}, "waves": {}, "answered": {}}
    base = rng.uniform(0, 1, size=len(units))
    for c in range(5):
        idx = np.where(cat == c)[0]
        base[idx[:zero_units]] = 0.0
        base[idx[zero_units:zero_units + full_units]] = 1.0
    for t in WAVES:
        panel = PANEL_OF[t]
        models, runs = (L6, 1) if panel == "L6" else (N3, 3)
        for cond in (("S0",) if panel == "L6" else ("S0", "S1")):
            cells = [(s, m, p, r) for s in SUBS for m in models for p in order[s] for r in range(1, runs + 1)]
            X = np.zeros((len(cells), len(units)), dtype=np.int8)
            drift = rng.normal(0, 0.15, size=len(units))
            pr = np.clip(base + np.where((base > 0) & (base < 1), drift, 0), 0, 1)
            for i, (s, m, p, r) in enumerate(cells):
                us = np.where(cat == SUBS.index(s))[0]
                X[i, us] = (rng.uniform(size=len(us)) < pr[us]).astype(np.int8)
            k = np.zeros((len(units), len(models)), dtype=np.int64)
            for i, (s, m, p, r) in enumerate(cells):
                k[:, models.index(m)] += X[i]
            recog = [[int(rng.uniform() < 0.8) for _ in models] for _ in units]
            for cod in ("SQ", "PUB"):
                world["waves"][(t, cod, cond)] = WaveData(t, panel, models, runs, k, X, cells, recog)
        if panel == "L6":
            world["answered"][t] = {(s, m): 6 for s in SUBS for m in L6}
        else:
            for cod in ("SQ", "PUB"):
                world["answered"][f"{t}_{cod}"] = {(s, m, cond, r): 6 for s in SUBS for m in N3
                                                    for cond in ("S0", "S1") for r in (1, 2, 3)}
    v22 = [u for u, (s, _) in enumerate(units) if s == "v0.22"]
    arms = {}
    for arm in "AB":
        k = np.array([[rng.integers(0, 7) if base[u] not in (0.0,) else 0 for _ in V32_SLOTS] for u in v22])
        arms[arm] = WaveData(f"V32{arm}", "V32", V32_SLOTS, 1, k, None, None, [[1] * 6 for _ in v22])
    world["v32"] = {"A": arms["A"], "B": arms["B"], "units": v22, "names": [units[u][1] for u in v22], "cells": {}}
    world["closed_before"] = set(v22[:2])
    return world


def gate_g7(n_draws=200):
    """Section 7 G7 on synthetic counts only."""
    bad = []
    world = synthetic_world()
    ctx = contexts(world)[0]
    draws = make_draws(n_draws)
    res = analyze(world, ctx, draws, n_draws)                      # raises on any residual != 0
    for name in ("S12", "S23", "S34", "S45", "L13", "X35", "X15"):
        if res["pairs"][name]["noteA_summary"]["largest_abs_residual"] != 0:
            bad.append(f"residual {name}")
    # coins all tails reproduce the observed values; all heads exchange the two waves
    wa, wb = world["waves"][("t4", "SQ", "S0")], world["waves"][("t5", "SQ", "S0")]
    U = list(range(len(world["units"])))
    for heads in (0, 1):
        S = np.full((1, wa.X.shape[0]), heads, dtype=np.int8)
        sh = swap_shift(S, wa.X, wb.X, U)[0]
        KA, KB = wa.K - sh, wb.K + sh
        want = (wb.K, wa.K) if heads else (wa.K, wb.K)
        if not (np.array_equal(KA, want[0]) and np.array_equal(KB, want[1])):
            bad.append(f"swap heads={heads}")
    # boundary units carry the fixed line and leave the BH family
    for name in ("S12", "S45"):
        rows = res["pairs"][name]["noteA_rows"]
        for r in rows:
            want = NO_CHANGE_TEXT["pi"] if r["boundary"] == "unchanged" else BOUNDARY_TEXT.get(r["boundary"])
            if r["boundary"] and (r["line"] != want or r["BH_q"] != ""):
                bad.append(f"boundary {name}")
                break
            if not r["boundary"] and r["dP"] == "0/1":           # rule 4: dP = 0 never keeps a label
                bad.append(f"rule 4 {name}")
                break
        m = res["pairs"][name]["noteA_summary"]["m_unit_tests"]
        if m != sum(1 for r in rows if not r["boundary"]):
            bad.append(f"BH family {name}")
    # tie-keeping quartiles, sticky rule, nearest rank, band edges
    vals = [F(x, 36) for x in [9, 8, 7, 6, 6, 6, 5, 4, 3, 3, 2, 0, 0, 0, 0, 0]]
    top, bot = quartile_flags(vals)
    if [i for i, t in enumerate(top) if t] != [0, 1, 2, 3, 4, 5] or [i for i, b in enumerate(bot) if b] != [11, 12, 13, 14, 15]:
        bad.append("quartile ties")
    w = F(1, 36)
    if not (sticky_band(2, F(1, 2), w) == 2 and sticky_band(2, F(1, 2) + F(1, 18), w) == 3 and sticky_band(0, F(1, 54), w) == 0
            and sticky_band(0, F(1, 18), w) == 1 and sticky_band(4, F(5, 6) - F(1, 36), w) == 4):
        bad.append("sticky")
    xs = list(range(1, 10001))
    if not (nearest_rank(xs, 95) == 9500 and nearest_rank(xs, F(5, 2)) == 250 and nearest_rank(xs, F(195, 2)) == 9750):
        bad.append("nearest rank")
    if [band_of(x) for x in (F(0), F(1, 54), F(1, 6), F(1, 2), F(5, 6), F(1))] != [0, 1, 2, 3, 4, 4]:
        bad.append("band edges")
    return {"gate": "G7", "passed": not bad, "mismatches": len(bad), "failed": bad, "synthetic_draws": n_draws}


# ----------------------------------------------------------------------------- modes
def git_out(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)


def gates_structure(repo, outfile, workdir):
    src = Source(repo)
    t0 = time.time()
    g = {"G0": src.g0(), "G4_structure": gate_g4_structure(src)}
    world = build_world(src, workdir, with_values=False)
    g["G5"] = gate_g5(world)
    g["G6"] = gate_g6(world)
    g["G7"] = gate_g7()
    for name, need in (("G1", "t1-t3 answer text matched by the locked v0.41 path; k_per_model and pi_hat of "
                               "v41_three_wave_table.csv"),
                       ("G2", "`mentioned` of the t4 coded Phase B files (both codings); the pi_* and t3_* columns "
                              "of both v0.42 brand tables"),
                       ("G3", "`mentioned` of the t4 and t5 coded files (both codings); the pi_t4_* and pi_t5_* "
                              "columns of both v0.45 unit tables"),
                       ("G4_cells", "`mentioned` of every coded file and the t1-t3 answer text under both codings; "
                                    "the cell lists of flips_t4_SQ.json and flips_t5_SQ.json"),
                       ("G8", "v0.32's 72 Phase B answer texts matched by score_v22; counts_A and counts_B of "
                              "v32_verdicts.json")):
        g[name] = {"gate": name, "status": "DEFERRED to the run (needs values)", "needs": need}
    g["runtime_s"] = round(time.time() - t0, 1)
    g["blindness"] = ("read: hashes, identifier columns, row counts, answer presence (empty or not), JSON keys and "
                      "list lengths; no value column")
    Path(outfile).write_text(json.dumps(jsonable(g), indent=1, ensure_ascii=False) + "\n")
    return g


GATE_KEYS = ("gate", "passed", "mismatches", "rows", "checked", "units")


def only_counts(gates):
    """What the blind gate-only pass may print: pass or fail and counts of checks and mismatches."""
    out = {}
    for k, v in gates.items():
        out[k] = {kk: vv for kk, vv in v.items() if kk in GATE_KEYS}
        if "per_wave" in v:
            out[k]["per_wave_pass"] = {w: bool(x.get("match")) for w, x in v["per_wave"].items()}
    return out


def run_gates(src, world, work):
    """G0-G7 (any failure halts) and G8 (a failure only removes V32), as in section 7."""
    gates = {"G0": src.g0(), "G1": gate_g1(world), "G2": gate_g2(world), "G3": gate_g3(world),
             "G4": gate_g4(world), "G5": gate_g5(world), "G6": gate_g6(world), "G7": gate_g7()}
    gates["G8"] = gate_g8(world, work)
    return gates


def gates_values(src, workdir):
    """The blind gate-only pass (choice 12), stage by stage. Every exception, of any class, becomes its stage
    and its class name; no message, traceback or value is kept. Returns counts and pass flags only."""
    import warnings
    out = {"stages_completed": [], "gates": {}, "stopped": None}
    stage = "build"
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            world = build_world(src, workdir)
            out["stages_completed"].append("build")
            fns = {"G0": src.g0, "G1": lambda: gate_g1(world), "G2": lambda: gate_g2(world),
                   "G3": lambda: gate_g3(world), "G4": lambda: gate_g4(world), "G5": lambda: gate_g5(world),
                   "G6": lambda: gate_g6(world), "G7": gate_g7, "G8": lambda: gate_g8(world, workdir)}
            for g in ("G0", "G1", "G2", "G3", "G4", "G5", "G6", "G7", "G8"):
                stage = g
                out["gates"][g] = only_counts({g: fns[g]()})[g]
                out["stages_completed"].append(g)
    except Exception as e:                                    # noqa: BLE001 (blind by design)
        out["stopped"] = {"stage": stage, "error_class": type(e).__name__}
    return out


def remove_work(work):
    """Remove a work folder and confirm that it is gone."""
    try:
        shutil.rmtree(work)
    except Exception:                                         # noqa: BLE001
        pass
    return not Path(work).exists()


def worktree_of_scorer():
    return Path(subprocess.run(["git", "-C", str(HERE), "rev-parse", "--show-toplevel"],
                               capture_output=True, text=True).stdout.strip())


def run_guard(repo):
    """Section 9 step 5: refuse unless numpy is pinned, the tag is on origin, the lock manifest verifies, the
    study folder in the scorer's own worktree equals the tag, the anchor is recorded and no output exists."""
    if np.__version__ != NUMPY_PIN:
        raise Refused(f"numpy {np.__version__} != {NUMPY_PIN}")
    r = git_out(repo, "ls-remote", "--tags", "origin", f"refs/tags/{PREREG_TAG}")
    if r.returncode != 0 or PREREG_TAG not in r.stdout:
        raise Refused(f"tag {PREREG_TAG} is not on origin")
    wt = worktree_of_scorer()
    man = PREREG / "LOCK_MANIFEST_v1_30.sha256"
    if not man.exists():
        raise Refused("lock manifest missing (prereg/LOCK_MANIFEST_v1_30.sha256)")
    for ln in man.read_text().splitlines():
        if ln.strip():
            want, rel = ln.split(None, 1)
            p = wt / rel.strip()
            if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest() != want:
                raise Refused(f"lock manifest: {rel.strip()} differs from the locked file")
    rel_study = STUDY.relative_to(wt)
    covered = [str(rel_study / "prereg"), str(rel_study / "scripts")]     # anchor/ and outputs*/ come later
    d = git_out(wt, "diff", "--quiet", f"refs/tags/{PREREG_TAG}", "--", *covered)
    u = git_out(wt, "status", "--porcelain", "--untracked-files=all", "--", *covered)
    if d.returncode != 0 or u.stdout.strip():
        raise Refused(f"prereg/ or scripts/ differs from tag {PREREG_TAG}")
    anc = ANCHOR / "osf_anchor_v1_30.json"
    if not anc.exists() or not json.loads(anc.read_text()).get("recorded"):
        raise Refused("external anchor not recorded (anchor/osf_anchor_v1_30.json)")
    if OUTPUTS.exists() and any(OUTPUTS.iterdir()):
        raise Refused("outputs/ is not empty: the study runs exactly once")


def main(argv=None):
    ap = argparse.ArgumentParser(description="v1.30 scorer (DRAFT r4)")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--gates-structure", metavar="OUT_JSON")
    g.add_argument("--gates-values", metavar="OUT_JSON")
    g.add_argument("--dry-run", metavar="DIR")
    g.add_argument("--run", action="store_true")
    ap.add_argument("--repo", default=str(REPO_DEFAULT))
    ap.add_argument("--n-draws", type=int, default=N_DRAWS, help="dry run only")
    ap.add_argument("--work", metavar="DIR", help="work folder; required with --gates-values; must not exist")
    a = ap.parse_args(argv)
    repo = Path(a.repo)
    try:
        if a.gates_structure:
            work = Path(a.work) if a.work else Path(tempfile.mkdtemp(prefix="v130_gates_"))
            work.mkdir(parents=True, exist_ok=True)
            try:
                g = gates_structure(repo, a.gates_structure, work)
            finally:
                if not remove_work(work):
                    print(f"[v1.30] work folder not removed: {work}", file=sys.stderr)
            for k, v in g.items():
                if isinstance(v, dict):
                    print(k, v.get("passed", v.get("status")), "mismatches:", v.get("mismatches", "-"))
            return 0 if all(v.get("passed", True) for v in g.values() if isinstance(v, dict)) else 2
        if a.gates_values:
            if not a.work:
                raise Refused("--gates-values needs --work DIR (a folder that does not exist yet)")
            work = Path(a.work)
            if work.exists():
                raise Refused("--work DIR must not exist")
            res = {"stages_completed": [], "gates": {}, "stopped": None}
            try:
                work.mkdir(parents=True)
                res = gates_values(Source(repo), work)
            except BaseException as e:                       # noqa: BLE001 (blind by design)
                res["stopped"] = {"stage": "setup", "error_class": type(e).__name__}
            finally:
                res["work_folder"] = str(work)
                res["work_folder_removed"] = remove_work(work)
            Path(a.gates_values).write_text(json.dumps(jsonable(res), indent=1) + "\n")
            for k, v in res["gates"].items():
                print(k, "pass" if v["passed"] else "FAIL", "mismatches:", v.get("mismatches"))
            if res["stopped"]:
                print(f"stopped at stage {res['stopped']['stage']}: {res['stopped']['error_class']}")
            print("work folder removed:", res["work_folder_removed"])
            ok = (not res["stopped"] and res["work_folder_removed"]
                  and all(v["passed"] for k, v in res["gates"].items() if k != "G8"))
            return 0 if ok else 2
        if a.dry_run:
            sys.path.insert(0, str(HERE / "tests"))
            import make_synthetic_v1_30 as MS
            return MS.dry_run(Path(a.dry_run), repo, a.n_draws)
        run_guard(repo)
        src = Source(repo)
        work = Path(a.work) if a.work else Path(tempfile.mkdtemp(prefix="v130_run_"))
        work.mkdir(parents=True, exist_ok=True)
        world = build_world(src, work)
        gates = run_gates(src, world, work)
        failed = [k for k, v in gates.items() if k != "G8" and not v["passed"]]
        if failed:                                            # nothing is written: the one run is not used up
            remove_work(work)
            raise GateFailure(f"gates failed: {failed} (log a DEVIATIONS entry before any fix)")
        wt = worktree_of_scorer()
        OUTPUTS.mkdir(parents=True, exist_ok=True)
        rec = {"commit": git_out(wt, "rev-parse", "HEAD").stdout.strip(),
               "tag_commit": git_out(wt, "rev-parse", f"refs/tags/{PREREG_TAG}^{{commit}}").stdout.strip(),
               "start_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "numpy": np.__version__,
               "python": sys.version.split()[0], "inputs": {k: v["sha256"] for k, v in src.rec.items()},
               "gates": only_counts(gates)}
        (OUTPUTS / "SCORED_ONCE_v1_30.json").write_text(json.dumps(rec, indent=1) + "\n")
        results = score_all(world, N_DRAWS, with_v32=gates["G8"]["passed"])
        write_outputs(results, world, OUTPUTS, gates)
        if not remove_work(work):
            print(f"[v1.30] work folder not removed: {work}", file=sys.stderr)
        return 0
    except Refused as e:
        print(f"[v1.30] refused: {e}", file=sys.stderr)
        return 3
    except GateFailure as e:
        print(f"[v1.30] GATE FAILURE, halted: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
