#!/usr/bin/env python3
"""Scorer for AIAS v0.50 (#62): predictive validity on v0.50's own pulls and v0.43's monthly snapshots.
Pre-registration: osf/v50/prereg/PRE_REGISTRATION_v0_50_DRAFT_r1.md (the locked text will carry tag
v0.50-prereg-r1). Sub-commands:

  build-pnew   registries/pnew_v0_50.csv from the frozen v1.12 table: the exact decimal text of
               P_comparator, never recomputed (s2 tie rule); prints its SHA-256
  gates        V-P0, V-P1, V-P2(a), V-P3 and V-P5 (reads no Google Trends value). V-P4 reads v0.43's
               Stage 1 pulls (weeks to 2026-11-07) and runs only with --include-vp4, at the lock
  dry-run      the whole pipeline on SYNTHETIC pulls only: every raw dir must hold _SYNTHETIC.json and
               lie outside osf/v43/data and osf/v50/data; never writes SCORED_ONCE
  run          the one scoring run (guards of s7 "Exactly once"); writes SCORED_ONCE before any statistic

v0.43's trends_common_v0_43.py and score_v0_43.py are imported unchanged (V-P0 checks their SHA-256).
A lag test is v0.43's run_stat and verdict applied to X' = -X with the same generator (r0 identity check).
"""
import argparse
import csv
import datetime as dt
import hashlib
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../.."))
V43_SCRIPTS = os.path.abspath(os.path.join(HERE, "../../v43/scripts"))
sys.path.insert(0, V43_SCRIPTS)
import trends_common_v0_43 as tc  # noqa: E402
import score_v0_43 as s43  # noqa: E402

TAG = "v0.50-prereg-r1"
D = dt.date
B = D(2026, 11, 7)
E = {1: D(2026, 12, 5), 2: D(2027, 1, 2), 3: D(2027, 1, 30)}
PRIOR = D(2026, 8, 15)
EARLY = D(2026, 10, 10)            # S-EarlyLevel: W(2026-10-10) = 2026-09-13 .. 2026-10-10
LAST_SAT = D(2027, 1, 30)          # no week after this Saturday enters any computation
LAST_WEEK_START = LAST_SAT - dt.timedelta(days=6)
RANGE = (D(2025, 5, 4), D(2027, 1, 30))
ECHO_E = [D(2025, 11, 8), D(2026, 8, 15), D(2026, 11, 7), D(2026, 12, 5), D(2027, 1, 2), D(2027, 1, 30)]
SUBSTRATES = s43.SUBSTRATES
MIN_N, MIN_N_PART = 60, 30
SEEDS = {"primary": 500041, "momentum": 500042, "seasonal": 500043, "legacy": 500044,
         "consistency": 500045, "coverage": 500046, "grounding": 500047, "mc": 500048,
         "descriptive": 500049, "sensitivity": 500050, "bridge": 500051, "legacy_bridge": 500052}
# Choice 14 (DRAFT r2), fixed at the lock and frozen by the lock manifest: "early" = answer (i), every test's level
# control is the level over W(2026-10-10) and two bridge pairs keep the level over B; "base" = answer (ii), r1's
# design with the two-sided level-control clause.
PRIMARY_LEVEL = "early"
PS_LABEL = "PARTLY SEEN: meets the CONFIRMED rule"
OWN_PULLS = ["v50_pull_1", "v50_pull_2", "v50_pull_3"]
SNAPSHOTS = {"S_Jan": "snapshot_2027-01-01", "S_Feb": "snapshot_2027-02-01",
             "S_Mar": "snapshot_2027-03-01", "S_Apr": "snapshot_2027-04-01"}
NEVER = ("stage2_", "snapshot_2026-12-01", "main1", "main2", "main3", "sizing")
S_COI = {("v0.19", "Denon"), ("v0.20", "Eucerin"), ("v0.22", "BMW"), ("v0.22", "Bentley"),
         ("v0.22", "Chevrolet"), ("v0.23", "S03")}
GB_SOURCE = {"tag": "v1.22-stage1-scored", "commit": "c0b92d2",
             "path": "osf/methodology/v1_22/outputs/stage1/v122_stage1.json", "key": "verdicts.GB",
             "value": "MARGINAL"}
READ = {("CONFIRMED", "FALSIFIED"): "R1", ("CONFIRMED", "UNDETERMINED"): "R1",
        ("MARGINAL", "FALSIFIED"): "R2", ("MARGINAL", "UNDETERMINED"): "R2",
        ("FALSIFIED", "CONFIRMED"): "R3", ("UNDETERMINED", "CONFIRMED"): "R3",
        ("FALSIFIED", "MARGINAL"): "R4", ("UNDETERMINED", "MARGINAL"): "R4",
        ("FALSIFIED", "FALSIFIED"): "R5", ("FALSIFIED", "UNDETERMINED"): "R6",
        ("UNDETERMINED", "FALSIFIED"): "R7", ("UNDETERMINED", "UNDETERMINED"): "R8"}


class FirewallError(Exception):
    pass


class Refused(Exception):
    pass


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def stage(h):
    return {"prior": PRIOR, "base": B, "end": E[h]}


def level_stage(e):
    """Stage dictionary used only to read the level rank at W(e) (its Y is not used)."""
    return {"prior": None, "base": e, "end": E[3] if e < E[3] else e}


def windows_needed(kind):
    yb = [tc.shift_weeks(x, -52) for x in (B, E[1], E[2], E[3])]
    if kind == "S_Jan":
        return [B, E[1], PRIOR, EARLY, yb[0], yb[1]]
    return [B, E[1], E[2], E[3], PRIOR, EARLY] + yb


def f(x):
    return float(x) if x not in ("", None) else None


def read_json(p):
    with open(p, encoding="utf-8") as fh:
        return json.load(fh)


# ------------------------------------------------------------------ firewall and parsing
class Firewall:
    """MC_Firewall: (a) only listed folders are opened; (b) no week after 2027-01-30 survives parsing;
    (c) nothing under stage2_*, the December snapshot or Stage 1's pulls is opened."""

    def __init__(self, synthetic, allowed):
        self.synthetic, self.allowed = synthetic, set(allowed)
        self.opened, self.last_week, self.dropped = [], {}, {}

    def check_dir(self, d):
        name = os.path.basename(os.path.normpath(d))
        base = name[:-len("_makeup")] if name.endswith("_makeup") else name
        if any(base.startswith(x) for x in NEVER) or "stage2_" in d:
            raise FirewallError(f"folder {d} is never opened by v0.50")
        if self.synthetic:
            ad = os.path.abspath(d)
            for real in ("osf/v43/data", "osf/v50/data"):
                if ad.startswith(os.path.abspath(os.path.join(ROOT, real))):
                    raise FirewallError(f"dry-run refuses a real data folder: {d}")
            if not os.path.exists(os.path.join(d, "_SYNTHETIC.json")):
                raise FirewallError(f"dry-run refuses {d}: no _SYNTHETIC.json marker")
            return
        if base not in self.allowed:
            raise FirewallError(f"folder {d} is not on the allowed list {sorted(self.allowed)}")

    def open_record(self, path):
        self.check_dir(os.path.dirname(path))
        self.opened.append(path)
        return read_json(path)


def truncate(ser):
    """Drop every week whose Saturday is after 2027-01-30 (before any chaining, sum or rank)."""
    keep = [i for i, w in enumerate(ser.weeks) if w <= LAST_WEEK_START]
    weeks = [ser.weeks[i] for i in keep]
    partial = [ser.partial[i] for i in keep]
    vals = [{w: v[w] for w in weeks if w in v} for v in ser.values]
    return tc.Series(weeks, partial, vals, ser.queries), (weeks[-1] if weeks else None), len(ser.weeks) - len(keep)


def load_pull(fw, pull_dir, bundles, kind, makeup_dir=None):
    """One pull: {sub: [Series|None]}, plus request records for MC_Weekly, MC_Spacing and the record."""
    out, meta = {}, {"requests": 0, "ok": 0, "missing": 0, "resent": 0, "mc_weekly_failed": 0,
                     "makeup_used": 0, "first_utc": None, "last_utc": None, "files": 0}
    for s in SUBSTRATES:
        sers = []
        for j, units in enumerate(bundles[s]["main_bundles"]):
            fn = os.path.join(pull_dir, f"{s}_b{j}.json")
            rec = fw.open_record(fn) if os.path.exists(fn) else None
            if rec is not None and rec.get("status") != "ok" and makeup_dir:
                mfn = os.path.join(makeup_dir, f"{s}_b{j}.json")
                if os.path.exists(mfn):
                    mrec = fw.open_record(mfn)
                    if mrec.get("status") == "ok":
                        rec = mrec
                        meta["makeup_used"] += 1
            if rec is None:
                meta["missing"] += 1
                sers.append(None)
                continue
            if rec.get("units") != units:
                raise SystemExit(f"{fn}: units differ from the locked bundles")
            meta["requests"] += 1
            meta["files"] += 1
            meta["resent"] += int(rec.get("n_attempts", 1)) - 1
            for a in rec.get("attempts", []):
                t = a.get("utc")
                if t:
                    meta["first_utc"] = min(meta["first_utc"] or t, t)
                    meta["last_utc"] = max(meta["last_utc"] or t, t)
            if rec.get("status") != "ok":
                meta["missing"] += 1
                sers.append(None)
                continue
            ser, last, dropped = truncate(tc.parse_timeseries(rec["attempts"][-1]["response"]))
            fw.last_week[fn], fw.dropped[fn] = (last.isoformat() if last else None), dropped
            a, b = rec["params"]["date"].split()
            ok, reasons = tc.mc_weekly(ser, D.fromisoformat(a), min(D.fromisoformat(b), LAST_SAT),
                                       windows_needed(kind), n_terms=len(units))
            if not ok:
                meta["mc_weekly_failed"] += 1
                meta["missing"] += 1
                sers.append(None)
                continue
            meta["ok"] += 1
            sers.append(ser)
        out[s] = sers
    return out, meta


def per_pull_stats(bundles, sers, st):
    return {s: tc.pull_stats(bundles[s]["main_bundles"], sers[s], st) for s in SUBSTRATES}


def combine(pulls_stats, min_pulls=2):
    return {s: tc.combine_pulls([p[s]["units"] for p in pulls_stats], min_pulls=min_pulls) for s in SUBSTRATES}


# ------------------------------------------------------------------ registries and predictors
REG = {  # frozen copies (osf/v50/registries/INPUTS_MANIFEST_v0_50.json gives source ref and commit)
    "units": ("osf/v43/registries/units_v0_43.csv", "89122a5acbd1c7d04194f7c9534e23226ddd2eced4ba042d49c46b7654b174b8"),
    "bundles": ("osf/v43/registries/bundles_v0_43.json", "7d6b08ca28e203c8953f8b6d84c7473d7a496110cae902db52d6c27f48b315c7"),
    "terms": ("osf/v43/registries/terms_v0_43.json", "2e83420f2c693f394aa4cea5003c6b3a29545a7a732fcf6c12e482e27952bb56"),
    "v112": ("osf/v50/registries/inputs/v112_unit_table.csv", "06b7875042ee5f5c17676cab604a9d58ffd1a15102f1edc5d5f075bfd16e97b0"),
    "v112_SQ": ("osf/v50/registries/inputs/v112_unit_table_SQ.csv", "7f206a3ced7474720facbc9525b539c65ecbb54445a0dbd6894de909658fcab8"),
    "v113": ("osf/v50/registries/inputs/v1_13_verdicts.json", "896f08d3c00abd0828e01bb775c6f041d10565a413ae5bcc53ef504f29f1cd57"),
}
PNEW = "osf/v50/registries/pnew_v0_50.csv"
CROSSWALK = "osf/v50/registries/inputs/g_star_crosswalk_v0_50.csv"  # dropped in r2: never built, D8 NOT COMPUTED


def read_csv(p):
    with open(p, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def build_pnew(root, out=None):
    """S4: X is the stored column, written by exact decimal text; equal text = a tie (average ranks)."""
    rows = read_csv(os.path.join(root, REG["v112"][0]))
    units = read_csv(os.path.join(root, REG["units"][0]))
    by = {(r["substrate"], r["brand"]): r["P_comparator"] for r in rows}
    out = out or os.path.join(root, PNEW)
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["substrate", "unit", "P_new"])
        for u in units:
            w.writerow([u["substrate"], u["unit"], by[(u["substrate"], u["unit"])]])
    return out, sha256(out)


def v113_key(sub, unit):
    return f"v{sub.split('.')[1]}|{unit}"


def load_predictors_real(root):
    """Predictor table from the frozen inputs (never recomputed). Keys (substrate, unit)."""
    units = read_csv(os.path.join(root, REG["units"][0]))
    pnew = {(r["substrate"], r["unit"]): r["P_new"] for r in read_csv(os.path.join(root, PNEW))}
    v = {(r["substrate"], r["brand"]): r for r in read_csv(os.path.join(root, REG["v112"][0]))}
    q = {(r["substrate"], r["brand"]): r for r in read_csv(os.path.join(root, REG["v112_SQ"][0]))}
    g = read_json(os.path.join(root, REG["v113"][0]))["units"]
    cw_path = os.path.join(root, CROSSWALK)
    if os.path.exists(cw_path):
        gkey = {(r["substrate"], r["unit"]): r["v113_key"] for r in read_csv(cw_path)}
    else:  # v1.13 keys v0.20-v0.22 by cell code: without the crosswalk no G* is joined (D8 NOT COMPUTED)
        direct = {(u["substrate"], u["unit"]): v113_key(u["substrate"], u["unit"]) for u in units}
        gkey = direct if all(x in g for x in direct.values()) else {}
    out = {}
    for u in units:
        k = (u["substrate"], u["unit"])
        a, b, gg = v[k], q[k], g.get(gkey.get(k), {})
        out[k] = {"P_new": f(pnew[k]), "P_t3": f(u["P_t3"]), "Cs_t3": f(u["C_star_t3"]),
                  "Cs_t4": f(a["C_star_comparator"]), "Cov_t4": f(a["cov_star"]) if a["rated"] == "1" else None,
                  "pi_t4": f(a["pi_hat_N3_S0"]),
                  "G_t4": (float(gg["G_star"]) if gg.get("rated") and gg.get("G_star") is not None else None),
                  "P_new_SQ": f(b["P_comparator"]), "Cs_t4_SQ": f(b["C_star_comparator"]),
                  "Cov_t4_SQ": f(b["cov_star"]) if b["rated"] == "1" else None}
    return out


def load_predictors_csv(path):
    out = {}
    for r in read_csv(path):
        out[(r["substrate"], r["unit"])] = {k: f(v) for k, v in r.items() if k not in ("substrate", "unit")}
    return out


def load_registries(units_p, bundles_p, terms_p):
    units = read_csv(units_p)
    bundles = read_json(bundles_p)["substrates"]
    kinds = {k: v["kind"] for k, v in read_json(terms_p)["chosen"].items()} if terms_p and os.path.exists(terms_p) else {}
    return units, bundles, kinds


# ------------------------------------------------------------------ statistics (v0.43's functions)
def gen(seed, i=None):
    return np.random.default_rng(seed if i is None else [seed, i])


def run_one(rows, x, y, zs, seed, i, B_perm, B_boot, min_n, boot=True):
    rng = None if i is None else gen(seed, i)
    st = s43.run_stat(rows, (x, y, list(zs)), seed, B_perm, B_boot, rng=rng, boot=boot)
    st["spec"] = {"x": x, "y": y, "controls": list(zs)}
    if st.get("rho") is None or st.get("p_one") is None:
        st.update(verdict="UNDETERMINED", labels=[], reason=f"n={st['n']}" if st["n"] < min_n else "rho undefined")
        return st
    hi = (st.get("ci90") or [None, None])[1]
    st.update(s43.verdict(st["rho"], st["p_one"], st["p_two"], hi, st["n"], min_n))
    st["min_n"] = min_n
    return st


def neg_rows(rows, x):
    key = "neg_" + x
    return [dict(r, **{key: (-r[x] if r.get(x) is not None else None)}) for r in rows], key


def run_pair(rows, x, y, zs, seed, i, B_perm, B_boot, min_n):
    """Lead test on X and lag test on -X with the same generator (same draws and resamples)."""
    lead = run_one(rows, x, y, zs, seed, i, B_perm, B_boot, min_n)
    nr, nx = neg_rows(rows, x)
    lag = run_one(nr, nx, y, zs, seed, i, B_perm, B_boot, min_n)
    lag["rho_in_X_orientation"] = (-lag["rho"]) if lag.get("rho") is not None else None
    return lead, lag


def weighted_rho(rows, x, y, zs, wkey):
    """S-Weighted: pooled residual correlation weighted by the unit's level rank L over B, normalised
    within substrate to sum to the substrate's unit count (point estimate; no verdict)."""
    need = [x, y] + list(zs) + [wkey]
    rows = [r for r in rows if all(r.get(k) is not None for k in need)]
    ry, rx, ww = [], [], []
    for s in SUBSTRATES:
        rs = [r for r in rows if r["sub"] == s]
        if len(rs) < 2:
            continue
        v = {k: np.array([r[k] for r in rs], float)[None, :] for k in [x, y] + list(zs)}
        a, b = s43.stratum_resid(v, (x, y, list(zs)))
        w = np.array([r[wkey] for r in rs], float)
        ry.append(a[0]), rx.append(b[0]), ww.append(w * len(w) / w.sum())
    if not ry:
        return {"n": 0, "rho": None}
    a, b, w = np.concatenate(ry), np.concatenate(rx), np.concatenate(ww)
    a, b = a - np.average(a, weights=w), b - np.average(b, weights=w)
    rho = float(np.sum(w * a * b) / np.sqrt(np.sum(w * a * a) * np.sum(w * b * b)))
    return {"n": len(rows), "rho": rho}


def apply_partly_seen(t):
    if t.get("verdict") == "CONFIRMED":
        t["verdict"] = "MARGINAL"
        t["labels"] = list(t.get("labels", [])) + ["PARTLY SEEN: meets the CONFIRMED rule"]
    return t


def fmt(x, nd=3):
    return "n/a" if x is None else f"{x:.{nd}f}".replace("-", "−")


SENT = {
    "R1": "Brands with higher current-panel Presence in November gained more US search interest over the next 12 weeks than brands of the same category and search level, the pattern the lead account predicts ({s}).",
    "R2": "The association was in the lead direction but short of the pre-registered bar ({s}).",
    "R3": "Brands with higher current-panel Presence in November lost more US search interest over the next 12 weeks than brands of the same category and search level, the pattern the lag account predicts ({s}).",
    "R4": "The association was in the lag direction but short of the pre-registered bar ({s}).",
    "R5": "The 12-week association lies between −0.10 and 0.10 ({s}).",
    "R6": "The lead account is not supported at 12 weeks; the data don't establish the lag direction either ({s}).",
    "R7": "The lag account is not supported at 12 weeks; the data don't establish the lead direction either ({s}).",
    "R8": "At 12 weeks the data support neither account and rule out neither ({s}).",
    "R9": "Too few brands had a measurable change in search interest (n = {n}).",
    "R1p": "The association was in the lead direction and met the pre-registered bar; under this run's label no CONFIRMED is issued ({s}).",
    "R3p": "The association was in the lag direction and met the pre-registered bar; under this run's label no CONFIRMED is issued ({s}).",
}


OTHER_LABEL = {"L": "the four weeks to 7 November 2026", "L_early": "the four weeks to 10 October 2026"}


def reading(lead, lag, early, partly_seen=False, void=None, flags=(), clause=True, other_lag=None,
            other_label="the four weeks to 10 October 2026", two_sided=False,
            ps_label="Partly seen (3 of 12 outcome weeks)"):
    """The fixed reading of a pair (s4.2). `early` is the lead test's rho under the other level control (None
    prints no second rho when other_label is None); `clause` applies the one-sided level-control clause to R1 and
    R2; `two_sided` (choice 14 (ii)) adds a sentence when R6, R7 or R8 meets a lag CONFIRMED under the other level
    (`other_lag`). A test that met its CONFIRMED rule in a partly-seen run prints R1p or R3p."""
    if void:
        return {"code": "R0", "sentence": f"VOID: {void}"}
    n = lead.get("n")
    nr = False
    if n is None or n < MIN_N:
        code = "R9"
        text = SENT["R9"].format(n=n)
    else:
        lv = "CONFIRMED" if PS_LABEL in lead.get("labels", []) else lead["verdict"]
        gv = "CONFIRMED" if PS_LABEL in lag.get("labels", []) else lag["verdict"]
        code = READ.get((lv, gv))
        if code is None:
            raise AssertionError(f"impossible pair {lv}/{gv}")
        if code == "R1" and lv != lead["verdict"]:
            code = "R1p"
        if code == "R3" and gv != lag["verdict"]:
            code = "R3p"
        ci = lead.get("ci90") or [None, None]
        s = (f"ρ = {fmt(lead.get('rho'))}, 90% interval {fmt(ci[0])} to {fmt(ci[1])}, two-sided p = "
             f"{fmt(lead.get('p_two'), 4)}, n = {n}")
        if other_label:
            s += f"; with the level from {other_label}, ρ = {fmt(early)}"
        text = SENT[code].format(s=s)
        if (lv, gv) == ("CONFIRMED", "UNDETERMINED"):
            text += " The lag-side interval is wide."
        if (lv, gv) == ("UNDETERMINED", "CONFIRMED"):
            text += " The lead-side interval is wide."
        if clause and code in ("R1", "R1p", "R2"):
            nr = early is None or early < 0.10
            if early is None:
                text += " The level control could not be computed."
            elif early < 0.10:
                text += " The association was not robust to the level control."
        if two_sided and code in ("R6", "R7", "R8") and other_lag == "CONFIRMED":
            text += " The lag direction was stronger under the level control."
    if partly_seen:
        text = ps_label + ": " + text
    if flags:
        text += " Flags: " + "; ".join(flags) + "."
    return {"code": code, "sentence": text, "not_robust_to_level_control": bool(nr)}


# ------------------------------------------------------------------ assembly
def assemble(fw, units, bundles, kinds, pred, primary_dirs, makeup_dirs=None, as_of=None):
    """Parse the primary pulls, apply MC_Spacing, combine, and build one row per unit."""
    makeup_dirs = makeup_dirs or {}
    loaded = []
    for d in primary_dirs:
        sers, meta = load_pull(fw, d, bundles, "primary", makeup_dirs.get(d))
        loaded.append((d, sers, meta))
    loaded.sort(key=lambda t: t[2]["first_utc"] or "")
    spacing, kept, last = [], [], None
    for d, sers, meta in loaded:
        ok = True
        if meta["ok"] == 0:  # a pull with no usable request is not a primary pull (s6.4 item 3)
            spacing.append({"pull": os.path.basename(d), "hours_after_previous": None, "ok": False,
                            "reason": "no usable request"})
            continue
        if last is not None and meta["first_utc"]:
            gap = (dt.datetime.fromisoformat(meta["first_utc"]) - dt.datetime.fromisoformat(last)).total_seconds() / 3600
            ok = gap >= 24.0
            spacing.append({"pull": os.path.basename(d), "hours_after_previous": round(gap, 3), "ok": ok})
        if ok:
            kept.append((d, sers, meta))
            last = meta["last_utc"] or last
    st = {h: [per_pull_stats(bundles, s, stage(h)) for _, s, _ in kept] for h in (1, 2, 3)}
    comb = {h: combine(st[h]) for h in (1, 2, 3)}
    early = combine([per_pull_stats(bundles, s, level_stage(EARLY)) for _, s, _ in kept])
    echo = {e: combine([per_pull_stats(bundles, s, level_stage(e)) for _, s, _ in kept]) for e in ECHO_E}
    rows = []
    for u in units:
        s, unit = u["substrate"], u["unit"]
        c = {h: comb[h][s].get(unit, {}) for h in (1, 2, 3)}
        r = {"sub": s, "unit": unit, "cell": u.get("cell", ""), "kind": kinds.get(f"{s}|{unit}"),
             "Y1": c[1].get("Y"), "Y2": c[2].get("Y"), "Y3": c[3].get("Y"),
             "Y1_SA": c[1].get("Y_SA"), "Y2_SA": c[2].get("Y_SA"), "Y3_SA": c[3].get("Y_SA"),
             "Yp3": c[3].get("Yp"), "M": c[3].get("M"), "L": c[3].get("L"),
             "L_early": early[s].get(unit, {}).get("L"), "Y_pulls": c[3].get("Y_pulls")}
        for e in ECHO_E:
            r["Lv_" + e.isoformat()] = echo[e][s].get(unit, {}).get("L")
        r.update(pred.get((s, unit), {}))
        rows.append(r)
    chain = {os.path.basename(d): {s: {"links_held": int(sum(p[s]["links"])), "links": len(p[s]["links"])}
                                   for s in SUBSTRATES} for (d, _, _), p in zip(kept, st[3])}
    return rows, {"loaded": [(os.path.basename(d), m) for d, _, m in loaded],
                  "kept": [os.path.basename(d) for d, _, _ in kept], "spacing": spacing, "chain": chain}


def level_key():
    """The level control of every v0.50 test except the bridge pairs (choice 14)."""
    return "L_early" if PRIMARY_LEVEL == "early" else "L"


def pairs():  # (lead name, lag name, x, y, controls, seed key)
    z = level_key()
    p = [("H62_Lead", "H62_Lag", "P_new", "Y3", [z], "primary"),
         ("H62_Lead_Mom", "H62_Lag_Mom", "P_new", "Y3", [z, "M"], "momentum"),
         ("H62_Lead_SA", "H62_Lag_SA", "P_new", "Y3_SA", [z], "seasonal"),
         ("H62_Legacy_Lead", "H62_Legacy_Lag", "P_t3", "Y3", [z], "legacy")]
    if PRIMARY_LEVEL == "early":  # the base-window forms, read beside Stage 2 (s4.5)
        p += [("H62_Bridge_Lead", "H62_Bridge_Lag", "P_new", "Y3", ["L"], "bridge"),
              ("H62_Legacy_Bridge_Lead", "H62_Legacy_Bridge_Lag", "P_t3", "Y3", ["L"], "legacy_bridge")]
    return p


def parts():
    z = level_key()
    return [("H62_Consistency", "Cs_t4", "Y3", [z, "P_new"], "consistency"),
            ("H62_Coverage", "Cov_t4", "Y3", [z, "P_new"], "coverage")]


def slim(st):
    return {k: st[k] for k in ("n", "n_per_substrate", "rho", "p_one", "p_two", "ci90", "ci95", "boot_valid")
            if k in st}


def manipulation_checks(rows, kinds, info, B_perm):
    conc = s43.run_stat([dict(r, Lc=r["L"]) for r in rows], ("P_new", "Lc", []), SEEDS["mc"], B_perm, 0,
                        gen(SEEDS["mc"]), boot=False)
    conc_ok = bool(conc.get("rho") is not None and conc["rho"] >= 0.30 and conc.get("p_one", 1) < 0.05)
    yp = [{"sub": r["sub"], "Y_pulls": r["Y_pulls"]} for r in rows if r.get("Y_pulls")]
    rel, pairs = s43.pooled_spearman_pairs(yp, [r["Y_pulls"] for r in yp]) if yp else (None, [])
    rel_ok = bool(rel is not None and rel >= 0.70)
    share = (sum(1 for v in kinds.values() if v == "topic") / len(kinds)) if kinds else None
    weekly = {name: {k: m[k] for k in ("requests", "ok", "missing", "resent", "mc_weekly_failed", "makeup_used")}
              for name, m in info["loaded"]}
    mc = {"MC_Concurrent": dict(slim(conc), pass_=conc_ok),
          "MC_PullReliability": {"mean_pairwise_pooled_spearman": rel, "pairs": pairs, "pass_": rel_ok},
          "MC_Weekly": weekly, "MC_Terms": {"share_topic": share, "pass_": share is not None and share >= 0.5},
          "MC_Chain": info["chain"], "MC_Spacing": info["spacing"]}
    flags = []
    if not conc_ok:
        flags.append("criterion doubtful")
    if not rel_ok:
        flags.append("outcome unreliable")
    if share is not None and share < 0.5:
        flags.append("mostly plain search terms")
    if len(info["kept"]) == 2:
        flags.append("two pulls")
    return mc, flags


def main_tests(rows, B_perm, B_boot, partly_seen):
    tests = {}
    for lead_n, lag_n, x, y, zs, key in pairs():
        lead, lag = run_pair(rows, x, y, zs, SEEDS[key], None, B_perm, B_boot, MIN_N)
        tests[lead_n], tests[lag_n] = lead, lag
    for name, x, y, zs, key in parts():
        tests[name] = run_one(rows, x, y, zs, SEEDS[key], None, B_perm, B_boot, MIN_N_PART)
    tests["H62_Grounding"] = {"verdict": "NOT IN FORCE", "labels": [], "seed": SEEDS["grounding"],
                              "reason": f"v1.22 GB = {GB_SOURCE['value']} ({GB_SOURCE['key']} at {GB_SOURCE['commit']}, "
                                        f"tag {GB_SOURCE['tag']}); shown as descriptive D8; seed 500047 unused"}
    if partly_seen:
        for t in tests.values():
            apply_partly_seen(t)
    return tests


def sensitivities(rows, B_perm, B_boot, main):
    """Seed 500050: the i-th computation (in this order) uses generator [500050, i]; a lag twin shares i."""
    out, i = {}, 0
    tests_all = [("pair",) + p for p in pairs() if p[5] not in ("bridge", "legacy_bridge")] + \
        [("one",) + p for p in parts()]

    def run_set(label, rws, which, swap=None):
        nonlocal i
        res = {}
        for t in tests_all:
            if t[0] == "pair":
                _, ln, gn, x, y, zs, _k = t
                if which == "presence" or which == "all":
                    zz = [swap.get(z, z) for z in zs] if swap else zs
                    xx = swap.get(x, x) if swap else x
                    lead, lag = run_pair(rws, xx, y, zz, SEEDS["sensitivity"], i, B_perm, B_boot, MIN_N)
                    i += 1
                    res[ln], res[gn] = lead, lag
            elif which == "all":
                _, nm, x, y, zs, _k = t
                zz = [swap.get(z, z) for z in zs] if swap else zs
                xx = swap.get(x, x) if swap else x
                res[nm] = run_one(rws, xx, y, zz, SEEDS["sensitivity"], i, B_perm, B_boot, MIN_N_PART)
                i += 1
        for k, v in res.items():
            v["changes_verdict"] = v.get("verdict") != main.get(k, {}).get("verdict")
        out[label] = res

    run_set("S-COI", [r for r in rows if (r["sub"], r["unit"]) not in S_COI], "all")
    sq = [dict(r, P_new=r.get("P_new_SQ"), Cs_t4=r.get("Cs_t4_SQ"), Cov_t4=r.get("Cov_t4_SQ")) for r in rows]
    run_set("S-Q", sq, "all")
    run_set("S-Defunct", [r for r in rows if not (r["sub"] == "v0.22" and r["cell"] == "D")], "all")
    run_set("S-Topic", [r for r in rows if r.get("kind") == "topic"], "all")
    if PRIMARY_LEVEL == "base":  # under (i) the bridge pairs carry the other level
        run_set("S-EarlyLevel", rows, "presence", swap={"L": "L_early"})
    out["S-Weighted"] = {ln: weighted_rho(rows, x, y, zs, "L") for ln, _gn, x, y, zs, _k in pairs()}
    return out


def descriptives(rows, B_perm, B_boot, extra):
    """Seed 500049: the i-th computation (in this order) uses generator [500049, i]."""
    sd, d, i = SEEDS["descriptive"], {}, 0

    def one(rws, x, y, zs, boot=True, label=None):
        nonlocal i
        st = run_one(rws, x, y, zs, sd, i, B_perm, B_boot if boot else 0, 3, boot=boot)
        i += 1
        o = slim(st)
        if label:
            o["label"] = label
        return o

    z = level_key()
    d["D1_horizon"] = {}
    for h in (1, 2, 3):
        lab = "predictor measured inside the outcome period" if h == 1 else None
        d["D1_horizon"][f"{4 * h}w"] = {"level": one(rows, "P_new", f"Y{h}", [z], label=lab),
                                        "momentum": one(rows, "P_new", f"Y{h}", [z, "M"], label=lab),
                                        "seasonal": one(rows, "P_new", f"Y{h}_SA", [z], label=lab)}
    d["D2_per_substrate"] = {}
    for lead_n, _lag, x, y, zs, _k in pairs():
        d["D2_per_substrate"][lead_n] = {s: one([r for r in rows if r["sub"] == s], x, y, zs, boot=False) for s in SUBSTRATES}
    for name, x, y, zs, _k in parts():
        d["D2_per_substrate"][name] = {s: one([r for r in rows if r["sub"] == s], x, y, zs, boot=False) for s in SUBSTRATES}
    d["D3_as_of"] = {}
    for k, (rws, hs) in sorted(extra.get("as_of_rows", {}).items()):
        d["D3_as_of"][k] = {f"{4 * h}w": one(rws, "P_new", f"Y{h}", ["L"], label="one pull") for h in hs}
    if not d["D3_as_of"]:
        d["D3_as_of"] = "NOT COMPUTED: no snapshot supplied"
    d["D4_echo"] = {}
    base_key = "Lv_" + B.isoformat()
    for e in ECHO_E:
        k = "Lv_" + e.isoformat()
        rr = [r for r in rows if r.get("P_new") is not None and r.get(k) is not None and r.get(base_key) is not None]
        strata = [{v: np.array([r[v] for r in rr if r["sub"] == s], float) for v in ("P_new", k, base_key)}
                  for s in SUBSTRATES if sum(1 for r in rr if r["sub"] == s) >= 2]
        o = {"n": len(rr)}
        if strata:
            o["rho"] = s43.rho_pw(strata, ("P_new", k, []))[0]
            o["rho_B"] = s43.rho_pw(strata, ("P_new", base_key, []))[0]
            if B_boot:
                br = s43.boot_rhos(strata, [("P_new", k, []), ("P_new", base_key, [])], B_boot, gen(sd, i))
                diff = br[0] - br[1]
                diff = diff[~np.isnan(diff)]
                o["diff_from_B_ci90"] = [float(np.percentile(diff, 5)), float(np.percentile(diff, 95))] if len(diff) else None
            i += 1
        d["D4_echo"][e.isoformat()] = o
    d["D5_recall_alone"] = one(rows, "pi_t4", "Y3", [z])
    d["D6_P_new_t5"] = (one(rows, "P_new_t5", "Y3", [z], label="predictor measured inside the outcome period")
                        if any(r.get("P_new_t5") is not None for r in rows) else "NOT COMPUTED: v0.45 outputs absent")
    d["D7_sentiment"] = (one(rows, "TONE_t4", "Y3", [z, "P_new"],
                             label="not verdict-bearing: Sentiment's Paper A separability leg failed (v1.20)")
                         if any(r.get("TONE_t4") is not None for r in rows) else "NOT COMPUTED: v1.21 outputs absent")
    d["D8_grounding"] = (one(rows, "G_t4", "Y3", [z, "P_new"], label="GB MARGINAL: H62_Grounding not in force")
                         if any(r.get("G_t4") is not None for r in rows) else
                         "NOT COMPUTED: no G* crosswalk (v1.13 keys v0.20-v0.22 by cell code; dropped in r2)")
    d["D9_legacy_consistency"] = one(rows, "Cs_t3", "Y3", [z, "P_t3"])
    terc = {}
    for s in SUBSTRATES:
        rs = [r for r in rows if r["sub"] == s and r.get("P_new") is not None and r.get("Y3") is not None]
        if not rs:
            continue
        rk = s43.rankdata([r["P_new"] for r in rs])
        for r, q in zip(rs, rk):
            t = min(3, 1 + int(3 * (q - 0.5) / len(rs)))
            terc.setdefault(s, {}).setdefault(t, []).append(r["Y3"])
    d["D10_bands"] = {"per_substrate": {s: {str(t): {"n": len(v), "mean_Y12": float(np.mean(v))} for t, v in sorted(tt.items())}
                                        for s, tt in terc.items()},
                      "pooled": {str(t): {"n": sum(len(terc[s].get(t, [])) for s in terc),
                                          "mean_Y12": float(np.mean([y for s in terc for y in terc[s].get(t, [])]))
                                          if any(terc[s].get(t) for s in terc) else None} for t in (1, 2, 3)}}
    d["D10_reversion_baseline"] = one(rows, "L", "Y3", [])
    return d


def as_of_rows(fw, units, bundles, pred, d, kind):
    """D3: one snapshot alone (min_pulls=1): what a monthly tracker would have shown on its date."""
    sers, _ = load_pull(fw, d, bundles, kind)
    hs = (1,) if kind == "S_Jan" else (1, 2, 3)
    comb = {h: combine([per_pull_stats(bundles, sers, stage(h))], min_pulls=1) for h in hs}
    rows = []
    for u in units:
        s, unit = u["substrate"], u["unit"]
        r = {"sub": s, "unit": unit, "L": comb[hs[0]][s].get(unit, {}).get("L")}
        for h in hs:
            r[f"Y{h}"] = comb[h][s].get(unit, {}).get("Y")
        r.update(pred.get((s, unit), {}))
        rows.append(r)
    return rows, hs


# ------------------------------------------------------------------ scoring
def score(units, bundles, kinds, pred, primary_dirs, fw, B_perm=10000, B_boot=10000, partly_seen=False,
          makeup=None, snaps=None, design="B", mode="dry-run", ps_label="Partly seen (3 of 12 outcome weeks)"):
    void = None
    try:
        rows, info = assemble(fw, units, bundles, kinds, pred, primary_dirs, makeup)
        snap_rows = {k: as_of_rows(fw, units, bundles, pred, d, k) for k, d in (snaps or {}).items()}
    except FirewallError as e:
        return {"study": "v0.50", "mode": mode, "void": f"VOID-b: MC_Firewall failed: {e}"}, []
    kept_weeks = [w for w in fw.last_week.values() if w]
    if any(D.fromisoformat(w) > LAST_WEEK_START for w in kept_weeks):
        void = "VOID-b: MC_Firewall failed (a week after 2027-01-30 survived parsing)"
    mc, flags = manipulation_checks(rows, kinds, info, B_perm)
    tests = main_tests(rows, B_perm, B_boot, partly_seen)
    if len(info["kept"]) < 2:
        for t in tests.values():
            if t.get("verdict") != "NOT IN FORCE":
                t.update(verdict="UNDETERMINED", labels=[], reason="pulls missing")
    for t in tests.values():
        t["flags"] = flags
    sens = sensitivities(rows, B_perm, B_boot, tests)
    if partly_seen:
        for res in sens.values():
            for t in res.values():
                apply_partly_seen(t)
    readings = {}
    other = {"H62_Lead": "H62_Bridge_Lead", "H62_Legacy_Lead": "H62_Legacy_Bridge_Lead",
             "H62_Bridge_Lead": "H62_Lead", "H62_Legacy_Bridge_Lead": "H62_Legacy_Lead"}
    for lead_n, lag_n, x, y, zs, key in pairs():
        kw = dict(partly_seen=partly_seen, void=void, flags=flags, ps_label=ps_label)
        if PRIMARY_LEVEL == "base":  # (ii): r1's design, clause two-sided
            e = sens["S-EarlyLevel"]
            kw.update(clause=True, two_sided=True, other_lag=e[lag_n].get("verdict"),
                      other_label=OTHER_LABEL["L_early"])
            r = reading(tests[lead_n], tests[lag_n], e[lead_n].get("rho"), **kw)
        elif lead_n in other:  # (i): primary and legacy pairs show the bridge rho; bridges carry the clause
            o = tests[other[lead_n]]
            bridge = key in ("bridge", "legacy_bridge")
            kw.update(clause=bridge, other_label=OTHER_LABEL["L_early"] if bridge else OTHER_LABEL["L"])
            r = reading(tests[lead_n], tests[lag_n], o.get("rho"), **kw)
        else:
            r = reading(tests[lead_n], tests[lag_n], None, clause=False, other_label=None, **kw)
        readings[lead_n.replace("_Lead", "") or lead_n] = r
    extra = {"as_of_rows": snap_rows}
    desc = descriptives(rows, B_perm, B_boot, extra)
    d1 = desc["D1_horizon"]["12w"]["level"]
    parity_d1 = d1.get("rho") == tests["H62_Lead"].get("rho") and d1.get("n") == tests["H62_Lead"].get("n")
    out = {"study": "v0.50 (#62)", "prereg": "PRE_REGISTRATION_v0_50 (tag v0.50-prereg-r1 at the lock)",
           "mode": mode, "design": design, "primary_level": PRIMARY_LEVEL, "partly_seen": partly_seen,
           "partly_seen_label": ps_label if partly_seen else None, "void": void,
           "created_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "B_perm": B_perm, "B_boot": B_boot,
           "pulls_loaded": info["loaded"], "pulls_kept": info["kept"],
           "firewall": {"files_opened": len(fw.opened), "last_week_kept": fw.last_week,
                        "weeks_dropped": fw.dropped, "pass_": void is None},
           "manipulation_checks": mc, "flags": flags, "tests": tests, "readings": readings,
           "sensitivities": sens, "descriptives": desc, "parity_D1_equals_primary": parity_d1,
           "outcome_defined_per_substrate": {s: sum(1 for r in rows if r["sub"] == s and r["Y3"] is not None)
                                             for s in SUBSTRATES}}
    if void:
        for t in out["tests"].values():
            t.update(verdict=None, labels=[], void=void)
    return out, rows


UNIT_COLS = ["sub", "unit", "cell", "kind", "Y1", "Y2", "Y3", "Y1_SA", "Y2_SA", "Y3_SA", "Yp3", "L", "L_early", "M",
             "P_new", "P_t3", "Cs_t4", "Cov_t4", "pi_t4", "G_t4", "Cs_t3"]


def write_outputs(out, rows, out_json, out_csv):
    os.makedirs(os.path.dirname(out_json) or ".", exist_ok=True)
    tc.dump_json(out, out_json)
    with open(out_csv, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(UNIT_COLS)
        for r in rows:
            w.writerow(["" if r.get(c) is None else (repr(r[c]) if isinstance(r[c], float) else r[c]) for c in UNIT_COLS])


# ------------------------------------------------------------------ gates and guards
def git(root, *a):
    return subprocess.run(["git", *a], cwd=root, capture_output=True, text=True, timeout=60)


def gates(root, include_vp4=False):
    res = {}
    man = {}
    with open(os.path.join(root, "osf/v43/prereg/LOCK_MANIFEST_v0_43.sha256"), encoding="utf-8") as fh:
        for line in fh:
            if line.strip():
                h, p = line.split(None, 1)
                man[p.strip()] = h
    res["V-P0"] = {p: sha256(os.path.join(root, p)) == man.get(p) for p in
                   ("osf/v43/scripts/trends_common_v0_43.py", "osf/v43/scripts/score_v0_43.py")}
    res["V-P1"] = {k: sha256(os.path.join(root, REG[k][0])) == REG[k][1] for k in ("units", "bundles", "terms")}
    v = {(r["substrate"], r["brand"]): r["P_comparator"] for r in read_csv(os.path.join(root, REG["v112"][0]))}
    pn = read_csv(os.path.join(root, PNEW))
    res["V-P2a_stored_text_identical"] = len(pn) == 112 and all(r["P_new"] == v[(r["substrate"], r["unit"])] for r in pn)
    res["V-P2a_pnew_sha256"] = sha256(os.path.join(root, PNEW))
    res["V-P2b_recomputation"] = (gate_vp2b(root) if os.path.isdir(os.path.join(root, V42_DIR)) else
                                  "PENDING: v0.42's locked outputs not frozen")
    res["V-P3"] = {k: sha256(os.path.join(root, REG[k][0])) == REG[k][1] for k in ("v112", "v112_SQ", "v113")}
    pred = load_predictors_real(root)
    res["V-P3_units_covered"] = len(pred)
    g = read_json(os.path.join(root, REG["v113"][0]))["units"]
    res["D8_v113_keys_matched_directly"] = sum(1 for k in pred if v113_key(*k) in g)
    res["D8_crosswalk"] = ("present" if os.path.exists(os.path.join(root, CROSSWALK)) else
                           "dropped in r2: v1.13 keys v0.20-v0.22 by cell code, so D8 is NOT COMPUTED")
    res["V-P5"] = firewall_self_test()
    if include_vp4:
        res["V-P4"] = gate_vp4(root)
    ok = (all(res["V-P0"].values()) and all(res["V-P1"].values()) and res["V-P2a_stored_text_identical"]
          and isinstance(res["V-P2b_recomputation"], dict) and res["V-P2b_recomputation"]["pass_"]
          and all(res["V-P3"].values()) and res["V-P3_units_covered"] == 112
          and res["V-P5"]["pass_"] and (not include_vp4 or res["V-P4"]["pass_"]))
    return ok, res


V42_DIR = "osf/v50/registries/inputs/v42"  # frozen copies of v0.42's locked outputs at tag v0.42-scoring-locked


def gate_vp2b(root):
    """V-P2(b), a gate only: P_new recomputed by v0.43 s2.1 (100 * (r + 2 * pi_hat) / 3 on N3, S0, r = the share of
    answered N3 model-runs coding the brand as recognised, pi_hat = pi_N3_S0) from v0.42's locked outputs equals the
    stored text within 1e-9 for all 112 units. Prints counts and the largest difference only; X stays the stored text."""
    bt = {(r["substrate"], r["brand"]): r for r in read_csv(os.path.join(root, V42_DIR, "v42_brand_table.csv"))}
    rec = {}
    for s in SUBSTRATES:
        for r in read_csv(os.path.join(root, V42_DIR, f"v{s.split('.')[1]}_phase_a.csv")):
            if r["condition"] == "S0" and r["recognized"] in ("0", "1"):
                rec.setdefault((r["substrate"], r["brand"]), []).append(int(r["recognized"]))
    stored = {(r["substrate"], r["unit"]): float(r["P_new"]) for r in read_csv(os.path.join(root, PNEW))}
    diffs, missing = [], 0
    for k, p in stored.items():
        if k not in bt or not rec.get(k) or bt[k].get("pi_N3_S0") in ("", None):
            missing += 1
            continue
        r_share = sum(rec[k]) / len(rec[k])
        diffs.append(abs(100.0 * (r_share + 2.0 * float(bt[k]["pi_N3_S0"])) / 3.0 - p))
    mx = max(diffs) if diffs else None
    return {"units_compared": len(diffs), "units_missing": missing, "max_abs_diff": mx,
            "pass_": missing == 0 and len(diffs) == 112 and mx is not None and mx < 1e-9}


def firewall_self_test():
    """V-P5 on synthetic objects only: a late week never survives; forbidden folders raise."""
    weeks = [D(2027, 1, 17), D(2027, 1, 24), D(2027, 1, 31), D(2027, 2, 7)]
    ser = tc.Series(weeks, [False] * 4, [{w: 50.0 for w in weeks}], ["x"])
    t, last, dropped = truncate(ser)
    ok_trunc = last == D(2027, 1, 24) and dropped == 2 and max(t.values[0]) == D(2027, 1, 24)
    fw = Firewall(False, OWN_PULLS + [SNAPSHOTS["S_Jan"], SNAPSHOTS["S_Feb"]])
    raised = {}
    for d in ("x/stage2_1", "x/snapshot_2026-12-01", "x/main1", "x/snapshot_2027-03-01", "x/stage2_1_makeup"):
        try:
            fw.check_dir(d)
            raised[d] = False
        except FirewallError:
            raised[d] = True
    allowed_ok = True
    for d in ("x/v50_pull_1", "x/v50_pull_2_makeup", "x/snapshot_2027-01-01"):
        try:
            fw.check_dir(d)
        except FirewallError:
            allowed_ok = False
    return {"truncation": ok_trunc, "forbidden_raise": raised, "allowed_open": allowed_ok,
            "pass_": ok_trunc and all(raised.values()) and allowed_ok}


def gate_vp4(root):
    """V-P4 (lock only): v0.43's functions through v0.50's stage-dictionary path, Stage 1's own windows and
    pulls (range end 2026-11-07), reproduce v43_stage1_verdicts.json's H_Pred_Presence rho and n."""
    units, bundles, kinds = load_registries(*(os.path.join(root, REG[k][0]) for k in ("units", "bundles", "terms")))
    st1 = dict(tc.STAGES[1])
    pulls = []
    for step in ("main1", "main2", "main3"):
        sers = {}
        for s in SUBSTRATES:
            sers[s] = []
            for j in range(len(bundles[s]["main_bundles"])):
                rec = read_json(os.path.join(root, "osf/v43/data/trends_raw", step, f"{s}_b{j}.json"))
                sers[s].append(tc.parse_timeseries(rec["attempts"][-1]["response"]) if rec["status"] == "ok" else None)
        pulls.append(per_pull_stats(bundles, sers, st1))
    comb = combine(pulls)
    rows = [{"sub": u["substrate"], "P": f(u["P_t2"]), "Y": comb[u["substrate"]].get(u["unit"], {}).get("Y"),
             "L": comb[u["substrate"]].get(u["unit"], {}).get("L")} for u in units]
    st = s43.run_stat(rows, ("P", "Y", ["L"]), 430041, 0, 0, boot=False)
    ref = read_json(os.path.join(root, "osf/v43/v43_stage1_verdicts.json"))["tests"]["H_Pred_Presence"]
    return {"rho": st["rho"], "n": st["n"], "ref_rho": ref["rho"], "ref_n": ref["n"],
            "pass_": abs(st["rho"] - ref["rho"]) < 1e-9 and st["n"] == ref["n"]}


def read_grade(path):
    """Entry 0's lines: `PRIOR_LOOK_GRADE: a` or `b` (nothing else on the line; the last such line counts),
    `PARTLY_SEEN_RUN: approved by Pablo`, and optionally `PARTLY_SEEN_LABEL: <text>` (s4.6)."""
    grade, approved, label = None, False, "Partly seen (3 of 12 outcome weeks)"
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                if line.startswith("PRIOR_LOOK_GRADE:"):
                    grade = line.split(":", 1)[1].strip().lower()
                if line.startswith("PARTLY_SEEN_RUN:") and "approved by Pablo" in line:
                    approved = True
                if line.startswith("PARTLY_SEEN_LABEL:") and line.split(":", 1)[1].strip():
                    label = line.split(":", 1)[1].strip()
    return grade, approved, label


CLOSURE = "osf/v50/anchor/stage2_amendments_closed_v0_50.json"
STATUSES = ("deposited", "void", "not made")


def check_closure_record(root):
    """The closure record's content (s3.4, s13): the P_new hash, and every entry's status and deposit fields."""
    p = os.path.join(root, CLOSURE)
    if not os.path.exists(p):
        return False, "closure record absent"
    try:
        rec = read_json(p)
    except Exception as e:  # unreadable is refused
        return False, f"closure record unreadable: {e}"
    if rec.get("pnew_file_sha256") != sha256(os.path.join(root, PNEW)):
        return False, "pnew_file_sha256 differs from registries/pnew_v0_50.csv"
    am = rec.get("amendments")
    if not isinstance(am, list) or not am:
        return False, "no amendments listed"
    for a in am:
        if a.get("status") not in STATUSES:
            return False, f"amendment {a.get('name')!r}: status {a.get('status')!r} is none of {STATUSES}"
        if a.get("status") == "deposited" and not (a.get("osf_path") and a.get("sha256")):
            return False, f"amendment {a.get('name')!r}: deposited without osf_path and sha256"
    return True, "ok"


def run_guards(root):
    anchor = os.path.join(root, "osf/v50/anchor")
    out = git(root, "ls-remote", "--tags", "origin", TAG)
    if out.returncode != 0 or f"refs/tags/{TAG}" not in out.stdout:
        raise Refused(f"tag {TAG} is not on origin")
    if not os.path.exists(os.path.join(anchor, "osf_anchor_v0_50.json")):
        raise Refused("osf/v50/anchor/osf_anchor_v0_50.json does not exist")
    ok, why = check_closure_record(root)
    if not ok and not os.path.exists(os.path.join(anchor, "stage2_first_pull_on_record_v0_50.json")):
        raise Refused(f"closure record not acceptable ({why}) and Stage 2's first pull is not on record")
    for p in ("osf/v50/outputs/SCORED_ONCE_v0_50.json", "osf/v50/v50_verdicts.json"):
        if os.path.exists(os.path.join(root, p)):
            raise Refused(f"{p} exists: v0.50 is scored once")
    grade, approved, label = read_grade(os.path.join(anchor, "DEVIATIONS.md"))
    if grade not in ("a", "b"):
        raise Refused("DEVIATIONS Entry 0 carries no PRIOR_LOOK_GRADE line (a or b)")
    if grade == "b" and not approved:
        raise Refused("grade (b) and no PARTLY_SEEN_RUN approval by Pablo: the study is not run")
    return grade == "b", label


def scored_once(root, path, design, partly_seen, v43_commit, files):
    rec = {"study": "v0.50", "commit": git(root, "rev-parse", "HEAD").stdout.strip(), "v43_commit": v43_commit,
           "started_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "design": design,
           "partly_seen": partly_seen, "inputs": {os.path.relpath(p, root): sha256(p) for p in files}}
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "x", encoding="utf-8") as fh:  # "x": refuses if it already exists
        json.dump(rec, fh, indent=1, sort_keys=True)
        fh.write("\n")


def list_records(dirs):
    out = []
    for d in dirs:
        if d and os.path.isdir(d):
            out += sorted(os.path.join(d, x) for x in os.listdir(d) if x.endswith(".json") and not x.startswith("_"))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("build-pnew")
    p.add_argument("--root", default=ROOT)
    p.add_argument("--out", default=None)
    p = sub.add_parser("gates")
    p.add_argument("--root", default=ROOT)
    p.add_argument("--include-vp4", action="store_true")
    p = sub.add_parser("dry-run")
    p.add_argument("--pulls", nargs="+", required=True)
    p.add_argument("--registries", required=True, help="folder with units.csv, bundles.json, terms.json (synthetic)")
    p.add_argument("--predictors", required=True, help="synthetic predictor CSV")
    p.add_argument("--snap-jan", default=None)
    p.add_argument("--snap-feb", default=None)
    p.add_argument("--partly-seen", action="store_true")
    p.add_argument("--out", required=True)
    p.add_argument("--B-perm", type=int, default=10000)
    p.add_argument("--B-boot", type=int, default=10000)
    p = sub.add_parser("run")
    p.add_argument("--root", default=ROOT)
    p.add_argument("--design", choices=["B", "A"], default="B")
    p.add_argument("--v43-data", default=None, help="v0.43's data/trends_raw folder (branch v0.43)")
    p.add_argument("--v43-commit", default=None, help="the v0.43 commit of --v43-data (recorded in SCORED_ONCE)")
    p.add_argument("--use-apr", action="store_true", help="s6.4 item 5 only")
    a = ap.parse_args(argv)
    try:
        if a.cmd == "build-pnew":
            path, h = build_pnew(a.root, a.out)
            print(f"P_new file {path}: 112 rows, SHA-256 {h}")
            return 0
        if a.cmd == "gates":
            ok, res = gates(a.root, a.include_vp4)
            print(json.dumps(res, indent=1, sort_keys=True))
            print("GATES PASS" if ok else "GATES FAIL")
            return 0 if ok else 1
        if a.cmd == "dry-run":
            reg = a.registries
            units, bundles, kinds = load_registries(os.path.join(reg, "units.csv"), os.path.join(reg, "bundles.json"),
                                                    os.path.join(reg, "terms.json"))
            pred = load_predictors_csv(a.predictors)
            fw = Firewall(True, [])
            snaps = {k: d for k, d in (("S_Jan", a.snap_jan), ("S_Feb", a.snap_feb)) if d}
            out, rows = score(units, bundles, kinds, pred, a.pulls, fw, a.B_perm, a.B_boot, a.partly_seen,
                              snaps=snaps, mode="dry-run (synthetic)")
            write_outputs(out, rows, os.path.join(a.out, "v50_verdicts_DRYRUN.json"),
                          os.path.join(a.out, "v50_unit_table_DRYRUN.csv"))
            for k, r in out.get("readings", {}).items():
                print(k, r["code"], r["sentence"])
            return 0
        # ---- run: the one scoring run
        root = a.root
        partly_seen, ps_label = run_guards(root)
        raw50 = os.path.join(root, "osf/v50/data/trends_raw")
        if a.design == "B":
            primary = [os.path.join(raw50, x) for x in OWN_PULLS]
            allowed = OWN_PULLS + [SNAPSHOTS["S_Jan"], SNAPSHOTS["S_Feb"]]
            snaps = {k: os.path.join(a.v43_data, SNAPSHOTS[k]) for k in ("S_Jan", "S_Feb")} if a.v43_data else {}
        else:
            if not a.v43_data:
                raise Refused("Design A needs --v43-data")
            later = SNAPSHOTS["S_Apr"] if a.use_apr else SNAPSHOTS["S_Mar"]
            primary = [os.path.join(a.v43_data, SNAPSHOTS["S_Feb"]), os.path.join(a.v43_data, later)]
            primary += [os.path.join(raw50, x) for x in OWN_PULLS if os.path.isdir(os.path.join(raw50, x))]
            allowed = OWN_PULLS + [SNAPSHOTS["S_Jan"], SNAPSHOTS["S_Feb"], later]
            snaps = {"S_Jan": os.path.join(a.v43_data, SNAPSHOTS["S_Jan"])}
        for d in primary:
            if not os.path.isdir(d) or len(list_records([d])) < 28:
                grade_ok = "PULLS_RECORDED:" in open(os.path.join(root, "osf/v50/anchor/DEVIATIONS.md"), encoding="utf-8").read()
                if not grade_ok:
                    raise Refused(f"primary pull {d} is incomplete and no PULLS_RECORDED entry exists (s6.4 item 8)")
        makeup = {d: d + "_makeup" for d in primary if os.path.isdir(d + "_makeup")}
        snaps = {k: d for k, d in snaps.items() if os.path.isdir(d)}
        files = [os.path.join(root, REG[k][0]) for k in REG] + [os.path.join(root, PNEW)]
        files += list_records(primary + list(makeup.values()) + list(snaps.values()))
        scored_once(root, os.path.join(root, "osf/v50/outputs/SCORED_ONCE_v0_50.json"), a.design, partly_seen,
                    a.v43_commit, files)
        ok, gres = gates(root)
        if not ok:
            raise Refused(f"parity gates failed (DEVIATIONS entry first): {gres}")
        units, bundles, kinds = load_registries(*(os.path.join(root, REG[k][0]) for k in ("units", "bundles", "terms")))
        pred = load_predictors_real(root)
        fw = Firewall(False, allowed)
        out, rows = score(units, bundles, kinds, pred, primary, fw, 10000, 10000, partly_seen, makeup, snaps,
                          a.design, mode="run", ps_label=ps_label)
        out["gates"] = gres
        write_outputs(out, rows, os.path.join(root, "osf/v50/v50_verdicts.json"),
                      os.path.join(root, "osf/v50/v50_unit_table.csv"))
        for k, r in out.get("readings", {}).items():
            print(k, r["code"], r["sentence"])
        return 0
    except Refused as e:
        print(f"REFUSED: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
