#!/usr/bin/env python3
"""correction_entry3_v1_28.py -- v1.28 DEVIATIONS Entry 3 (post-scoring, labelled correction, approved by Pablo on
Sun 2026-12-13 at 2:59 pm CT): the cue-type rows of five sensitivities, re-run once on each variant's own units.

The defect. In the locked scorer (scripts/score_v1_28.py: score_new's `sens` loop and pooled_block's `_pv` calls) the
sensitivities S-COI, S-Floor6, S-Cov-ties, S-LOCO and S-Alias hand v1.19's h35() a changed Cov* map and nothing else.
Identity load, P and the excess share se go in whole. h35's cue-type test pairs eligible identity load with se, so
under those variants it re-ran on the registered units and repeated the registered word. The pre-registration runs
each test without the variant's units (section 6.2; S-Floor6 rates Cov* at floor 6) and the cue-type test on the
primary's units (section 5), and v1.19's score_b builds every input of h35 from the variant: drop_keys on identity
load, P and the excess profiles, then se from the profiles of the units that the variant's Cov* map rates.

What changes here. Only the inputs of h35 under those five variants, built as v1.19's score_b builds them
(cue_inputs). Of the three tests only the cue-type test reads se, so only its rows can move. Everything else is the
locked scorer's, imported unchanged with its SHA-256 asserted: the loader, identity load, P, Cov*, the excess
profiles, the trio inputs, each variant's Cov* map (same expressions as the locked scorer), verdicts() and, through
it, v1.19's h35 with its seeds (119351, 119352, 119353) and its 10,000 draws. No new seed, no model call, no network.

--run (once). Refuses if the run-once marker or the output exists, if Entry 3 is already in the DEVIATIONS file, if a
locked input is not its locked bytes or if the staged folder does not match prereg/b1_stage_v1_28.sh. Writes the
marker before any statistic, rebuilds the locked run's inputs, then checks parity in mode "locked" (identity load, P
and se whole, exactly as the locked scorer passed them): (a) every row's cue-type word, and its n (the primary's, as
the verdict file stores it), equal the verdict file's, and its cue-type statistic, p and n equal the registered
cue-type test's; (b) the primary word, the robust cell and n of every row equal the verdict file's, the run's
recorded inputs (panel, MC exclusions, rated units, Cov* ties, identity-load reliability, v1.26 label, S-Alias units)
are rebuilt, and the registered test is reproduced bit for bit. Only if (a) and (b) pass: mode "corrected", whose
primary and partial results must equal mode "locked". Writes postlock/correction_entry3_v1_28.json and closes the
marker.
--parity-only runs the parity part alone, computes no corrected value and writes only the file named by --out, which
must be outside the repository.

Use: python3 postlock/correction_entry3_v1_28.py --run --stage <folder staged by prereg/b1_stage_v1_28.sh>
Tests: cd osf/methodology/v1_28 && python3 -B -m unittest discover -s postlock/tests -v
"""
import argparse
import csv
import hashlib
import io
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent               # osf/methodology/v1_28/postlock
STUDY = HERE.parent                                   # osf/methodology/v1_28
sys.dont_write_bytecode = True
sys.path.insert(0, str(STUDY / "scripts"))


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


LOCKED = {   # under osf/methodology/v1_28/: SHA-256 from the lock manifest, Entry 2 and the OSF anchor of the outputs
    "scripts/score_v1_28.py": "582e8f5e594ea367939736518ad66a6fa5a74d45317b53d8bec0fd4b04885a41",
    "scripts/score_v1_28_entry2.py": "3b46f07e380c4b22b651565034fca6b28ae9634381918447116c0b5032b73d21",
    "prereg/PRE_REGISTRATION_v1_28.md": "4811bfa1acce638cd61f5aa92e2efe72dee71a7b806e95ba0106a60386cf7b69",
    "prereg/probes_v1_28.jsonl": "0e282fd588003bccd9d64d1422c8a39c1ffcf3e62db7e89c334d697e2700ec37",
    "prereg/b1_stage_v1_28.sh": "8fbf7fb3738e394f077fac09d1d93f9adf3151cb875e78e414d63845cb216efe",
    "data/v128_raw.jsonl": "b1b0496b8f9d62a5b1e30c6c1be9b84d94c2a34c2142b2c430c71669ab8692c5",
    "outputs/SCORED_ONCE_v1_28.json": "ca5946f633233078c3d3d0dcc34722ecb0080fd77982a861997ef645a9cc71d9",
    "outputs/v128_verdicts.json": "893536bd1437858dfc6c98b49cae1eaad8d2107021cd9f0298c08f9d35b5a864",
    "outputs/v128_unit_table.csv": "3e7bfb4b9b1935f3b5888d4b010cbd49479014106eb0e4da6732c7c494baa0c8",
}

if sha256(STUDY / "scripts/score_v1_28.py") != LOCKED["scripts/score_v1_28.py"]:
    raise SystemExit("REFUSED: scripts/score_v1_28.py is not the locked file (SHA-256 mismatch)")
import score_v1_28 as S   # noqa: E402  the locked scorer, imported unchanged
A, B = S.A, S.B           # Paper A's and v1.19's locked scorers, as the locked scorer imports them

ENTRY = "postlock/DEVIATIONS_continued_v1_28.md Entry 3"
APPROVAL = "Pablo, Sun 2026-12-13, 2:59 pm CT (20:59 UTC)"
DEVIATIONS = HERE / "DEVIATIONS_continued_v1_28.md"
OUT = HERE / "correction_entry3_v1_28.json"
MARKER = HERE / "CORRECTED_ONCE_entry3_v1_28.json"
FIVE = ("S-COI", "S-Floor6", "S-Cov-ties", "S-LOCO", "S-Alias")
SE_IDX = [B.W.index(w) for w in B.SE_CUES]            # with whom + how feeling, as score_new and v1.19's score_b
H35_SEEDS = {k: B.SEEDS[k] for k in ("H35_IL_Coverage", "H35_IL_Robust", "H35_IL_CueType")}
POOLED_KEYS = ("cov", "il", "P", "se")
KIND = ("post-scoring, labelled correction of the cue-type rows of five sensitivities; the published verdict file "
        "stays the record (pre-registration section 8)")
RULE = ("Mode corrected, for S-COI, S-Floor6, S-Cov-ties, S-LOCO and S-Alias only: the variant's units are applied to "
        "every input of h35, as v1.19's score_b does. The units the variant removes leave identity load, P and the "
        "excess profiles (drop_keys), and se is taken from the profiles of the units that the variant's Cov* map rates "
        "(for S-Floor6, rated at floor 6). Each variant's Cov* map is the locked scorer's. Mode locked passes identity "
        "load, P and se whole, as the locked scorer did.")
NOT_PART = {
    "S-IL-float": "replaces identity load for every test, so its cue-type row already ran on its own units",
    "S-IL-noq5": "replaces identity load (eligibility recomputed on five questions) for every test; same",
    "S-Q": "replaces the pooled test's trio part as a whole (Cov*, identity load, P and se); same",
    "registered tests": "the primary, partial and cue-type tests on the registered units are unchanged"}


def now():
    return datetime.now(timezone.utc).isoformat()


def git(*args):
    return subprocess.run(["git", "-C", str(STUDY), *args], capture_output=True, text=True, timeout=60).stdout.strip()


def write_json(path, obj):
    Path(path).write_text(json.dumps(obj, indent=1, default=str) + "\n", encoding="utf-8")


def canon(x):
    """Canonical JSON text (floats by repr, so exact; keys sorted). Two values are the same iff their texts are."""
    return json.dumps(x, sort_keys=True, default=str)


def same(a, b):
    return canon(a) == canon(b)


def key(k):
    return f"{k[0]}|{k[1]}"


def env():
    rec = S.env_record()
    return {k: rec.get(k) for k in ("python", "numpy", "scipy", "blas", "lapack")}


# ------------------------------------------------------------------ guards
def check_locked():
    bad = sorted(k for k, v in LOCKED.items() if not (STUDY / k).is_file() or sha256(STUDY / k) != v)
    if bad:
        raise SystemExit(f"REFUSED: not the locked bytes: {bad}")
    if sha256(A.__file__) != S.A_SHA256 or sha256(B.__file__) != S.B_SHA256:
        raise SystemExit("REFUSED: the imported Paper A or v1.19 scorer is not the locked file (G-P0, G-P1)")
    return {**LOCKED, "../v1_12/scripts/score_v1_12.py": S.A_SHA256, "../v1_19/scripts/score_v1_19.py": S.B_SHA256}


def check_stage(stage):
    """The 18 inputs listed in prereg/b1_stage_v1_28.sh (each with its SHA-256), re-hashed in the staged folder."""
    text = (STUDY / "prereg/b1_stage_v1_28.sh").read_text(encoding="utf-8")
    body = text.split("<<'EOF'\n", 1)[1].split("\nEOF", 1)[0]
    rows = [ln.split() for ln in body.splitlines() if ln.strip()]
    bad = [p for _c, _b, want, p in rows if not (Path(stage) / p).is_file() or sha256(Path(stage) / p) != want]
    return {"files": len(rows), "mismatches": bad, "passed": len(rows) == 18 and not bad}


def guard():
    if MARKER.exists():
        raise SystemExit(f"REFUSED: {MARKER.name} exists (this correction runs once)")
    if OUT.exists():
        raise SystemExit(f"REFUSED: {OUT.name} exists (this correction runs once)")
    if DEVIATIONS.exists() and "## Entry 3" in DEVIATIONS.read_text(encoding="utf-8"):
        raise SystemExit("REFUSED: Entry 3 is already in the DEVIATIONS file")


# ------------------------------------------------------------------ the locked run's inputs (the locked scorer's calls)
def keep_ok(d, failed):
    """score_new's keep(): industries that failed MC_Situation leave (D8)."""
    return {k: v for k, v in d.items() if k[0] not in failed}


def se_from(prof, cov):
    """The excess share of the two cue types, from the profiles of the units that `cov` rates (score_new's line,
    trio_maps' line and v1.19's score_b line are this expression)."""
    return {k: float(v[0][SE_IDX].sum()) for k, v in prof.items() if v[1] > 0 and B._f(cov.get(k))}


def build_new(inp, il, P, panel_rec, alias_units):
    """score_new's lines up to its sensitivities (MC_Situation's exclusion, Cov* at floors 14 and 6, the excess
    profiles and se), by the same calls; prof is kept for mode corrected."""
    panel = panel_rec["panel"]
    mcs = {ind: A.mc_situation({k: set(v) for k, v in inp["ans"].items() if k[0] == ind},
                               {k: v for k, v in inp["control"].items() if k[0] == ind}, panel)
           for ind in inp["design"]["ceps"]}
    failed = sorted(i for i, r in mcs.items() if not r["passed"])
    _tab, cov = B.cov_map_for(inp["ans"], inp["brands"], inp["design"]["ceps"], panel, A.FLOOR_FULL)
    prof = B.excess_profiles(inp["ans"], inp["brands"], inp["design"]["ceps"], inp["design"], panel)
    cov6 = B.cov_map_for(inp["ans"], inp["brands"], inp["design"]["ceps"], panel, 6)[1]
    return {"failed": failed, "cov": cov, "cov6": cov6, "prof": prof, "se": se_from(prof, cov),
            "rated": {k: v for k, v in keep_ok(cov, failed).items() if B._f(v)}, "il": il, "P": P,
            "alias_units": list(alias_units)}


def pooled_new_part(N):
    """run()'s `new` dict for pooled_block (Cov*, Cov* at floor 6 and se without failed industries), with prof."""
    f = N["failed"]
    return {"cov": keep_ok(N["cov"], f), "cov6": keep_ok(N["cov6"], f), "il": N["il"], "P": N["P"],
            "se": keep_ok(N["se"], f), "prof": keep_ok(N["prof"], f)}


def build_trio(stage, pm):
    """run()'s trio_maps (the pooled test's trio part), by the same calls, with its excess profiles kept."""
    tinp, _ur, cb, tchan, excl, tunits = S.trio_inputs(stage)
    _t, tcov = B.cov_map_for(tinp["ans"], tinp["brands"], tinp["design"]["ceps"], pm, A.FLOOR_FULL)
    prof = B.excess_profiles(tinp["ans"], tinp["brands"], tinp["design"]["ceps"], tinp["design"], pm)
    return {"cov": tcov, "cov6": B.cov_map_for(tinp["ans"], tinp["brands"], tinp["design"]["ceps"], pm, 6)[1],
            "il": S.il_exact(cb, tchan, tunits, pm, B.TRIO, excluded=excl), "P": tinp["P"],
            "se": se_from(prof, tcov), "prof": prof}


def build_inputs(stage):
    """run()'s input lines (scripts/score_v1_28.py), in its order and by its calls, without its writes and gates."""
    v126 = S.v126_study_verdict()
    coder, reg = S.load_pinned_coder()
    probes = [json.loads(x) for x in (STUDY / "prereg/probes_v1_28.jsonl").read_text(encoding="utf-8").splitlines()
              if x.strip()]
    raw = [json.loads(x) for x in (STUDY / "data/v128_raw.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
    if (STUDY / "anchor/replacement_v1_28.json").exists():
        raise SystemExit("REFUSED: a replacement record exists; the locked run had none")
    inp_all = S.load_new(raw, probes, coder, reg, models=S.N3)
    panel_rec = S.drop_decision(inp_all, ())
    pm = panel_rec["panel"]
    v44p = [json.loads(x) for x in S.blob_pinned("osf/v44/prereg/probes_v0_44.jsonl").splitlines() if x.strip()]
    rows_b = list(csv.DictReader(io.StringIO(S.blob_pinned("osf/v44/data/coded/v44_phase_b.csv"))))
    rows_a = list(csv.DictReader(io.StringIO(S.blob_pinned("osf/v44/data/coded/v44_phase_a.csv"))))
    units = [(ind, u["unit_id"]) for ind in reg for u in reg[ind]]
    chan = S.v44_channels(v44p)
    il = S.il_exact(rows_b, chan, units, pm, S.INDUSTRIES)
    P = S.p_new(rows_a, rows_b, chan, units, pm)
    rel = S.il_reliability(rows_b, chan, units, pm, S.INDUSTRIES)
    inp = S.load_new(raw, probes, coder, reg, models=pm)
    alias_units = S.s_alias_units(S.alias_audit_summary(inp["texts"], reg, coder))
    N = build_new(inp, il, P, panel_rec, alias_units)
    return {"v126": v126, "panel_rec": panel_rec, "rel": rel, "N": N, "new": pooled_new_part(N),
            "trio": build_trio(stage, pm)}


# ------------------------------------------------------------------ the five variants (the locked scorer's Cov* maps)
def pick(d, over=None):
    """pooled_block's pick()."""
    return {k: d[k] for k in POOLED_KEYS if k in d} | (over or {})


def new_variants(N):
    """score_new's variants among the five, in its order: (name, Cov* map as score_new builds it, units the variant
    removes). S-Alias is listed even when no unit meets its rule (the locked scorer then writes no new-unit row)."""
    cov, alias = N["cov"], set(N["alias_units"])
    univ = set(cov) | set(N["il"]) | set(N["P"]) | set(N["prof"])
    out = [("S-COI", {k: v for k, v in cov.items() if k[1] not in S.S_COI_UNITS},
            {k for k in univ if k[1] in S.S_COI_UNITS}),
           ("S-Floor6", N["cov6"], set()),
           ("S-Cov-ties", S.cov_tied(N["rated"]), set())]
    for ind in S.INDUSTRIES:
        out.append((f"S-LOCO-{ind}", {k: v for k, v in cov.items() if k[0] != ind}, {k for k in univ if k[0] == ind}))
    out.append(("S-Alias", {k: v for k, v in cov.items() if k[1] not in alias}, {k for k in univ if k[1] in alias}))
    return out


def pooled_variants(new, trio, alias_units):
    """pooled_block's variants among the five, in its order: (name, (new-unit Cov*, new units removed), (trio Cov*,
    trio units removed))."""
    alias = set(alias_units)
    trio_coi = {u for u in B.COI_UNITS if u[0] in B.TRIO}
    un = set(new["cov"]) | set(new["il"]) | set(new["P"]) | set(new["prof"])
    ut = set(trio["cov"]) | set(trio["il"]) | set(trio["P"]) | set(trio["prof"])
    out = [("S-COI", ({k: v for k, v in new["cov"].items() if k[1] not in S.S_COI_UNITS},
                      {k for k in un if k[1] in S.S_COI_UNITS}),
            ({k: v for k, v in trio["cov"].items() if k not in trio_coi}, {k for k in ut if k in trio_coi})),
           ("S-Floor6", (new["cov6"], set()), (trio["cov6"], set()))]
    for c in list(S.INDUSTRIES) + list(B.TRIO):
        out.append((f"S-LOCO-{c}", ({k: v for k, v in new["cov"].items() if k[0] != c}, {k for k in un if k[0] == c}),
                    ({k: v for k, v in trio["cov"].items() if k[0] != c}, {k for k in ut if k[0] == c})))
    both = S.merge_pooled(pick(new), pick(trio))
    tied = S.cov_tied({k: v for k, v in both["cov"].items() if B._f(v)})
    out.append(("S-Cov-ties", ({k: v for k, v in tied.items() if k[0] in S.INDUSTRIES}, set()),
                ({k: v for k, v in tied.items() if k[0] in B.TRIO}, set())))
    out.append(("S-Alias", ({k: v for k, v in new["cov"].items() if k[1] not in alias},
                            {k for k in un if k[1] in alias}), (trio["cov"], set())))
    return out


# ------------------------------------------------------------------ the one change: the inputs of h35 under a variant
def cue_inputs(cov_v, removed, il, P, prof):
    """Mode corrected: identity load, P and se for one variant, as v1.19's score_b builds them (its "exclude" option
    and its H35 lines): drop_keys on identity load, P and the excess profiles, then se from the profiles of the units
    that the variant's Cov* map rates. The Cov* map itself is the locked scorer's."""
    ex = set(removed)
    return B.drop_keys(il, ex), B.drop_keys(P, ex), se_from(B.drop_keys(prof, ex), cov_v)


def new_inputs(N, mode, cov_v, removed):
    """(cov, il, P, se) for verdicts() on the new units. Mode locked: identity load, P and se whole, as score_new's
    sensitivity loop passes them."""
    if mode == "locked":
        return cov_v, N["il"], N["P"], N["se"]
    if mode != "corrected":
        raise ValueError(mode)
    return (cov_v, *cue_inputs(cov_v, removed, N["il"], N["P"], N["prof"]))


def pooled_inputs(new, trio, mode, nv, tv):
    """(cov, il, P, se) for verdicts() on the pooled units. Mode locked: pooled_block's _pv (merge_pooled of the two
    parts with only Cov* replaced)."""
    (cn, rn), (ct, rt) = nv, tv
    if mode == "locked":
        p = S.merge_pooled(pick(new, {"cov": cn}), pick(trio, {"cov": ct}))
    elif mode == "corrected":
        iln, pn, sen = cue_inputs(cn, rn, new["il"], new["P"], new["prof"])
        ilt, pt, set_ = cue_inputs(ct, rt, trio["il"], trio["P"], trio["prof"])
        p = S.merge_pooled({"cov": cn, "il": iln, "P": pn, "se": sen}, {"cov": ct, "il": ilt, "P": pt, "se": set_})
    else:
        raise ValueError(mode)
    return p["cov"], p["il"], p["P"], p["se"]


# ------------------------------------------------------------------ rows, parity, invariance, table
def row_of(set_name, name, removed, o, args, failed):
    """One row: the words after the cap, the labels, h35's three tests and the units of its cue-type test."""
    _cov, il, _P, se = args
    h = o["h35"]
    elig = {k: v["il"] for k, v in keep_ok(il, failed).items() if 0 < v["pi_hat"] < 1}
    cue_units = sorted(key(k) for k in A.paired(elig, keep_ok(se, failed))[0])     # the keys h35's rho_pair uses
    note = ("S-COI not computable below the floor" if name == "S-COI" and o["verdicts"]["primary"] == "UNDETERMINED"
            else None)                                                              # score_new's note
    return {"set": set_name, "variant": name, "family": "S-LOCO" if name.startswith("S-LOCO-") else name,
            "removed": sorted(key(k) for k in removed), "verdicts": o["verdicts"],
            "verdicts_before_cap": o["verdicts_before_cap"], "labels": o["labels"], "notes": o["notes"], "note": note,
            "n_primary": h["n"], "per_category": h.get("per_category"), "primary": h["primary"], "robust": h["robust"],
            "cue_type": h["cue_type"], "cue_units": cue_units}


def rows_for(I, mode, n_perm=B.N_PERM, log=print):
    """Every row of the five variants, new units then pooled, through the locked verdicts() (v1.19's h35)."""
    N, new, trio = I["N"], I["new"], I["trio"]
    ctx = (I["panel_rec"], I["rel"], I["v126"])
    out = []
    for name, cov_v, removed in new_variants(N):
        args = new_inputs(N, mode, cov_v, removed)
        out.append(row_of("new", name, removed, S.verdicts(*args, *ctx, n_perm, exclude_industries=N["failed"]), args,
                          N["failed"]))
        log(f"{now()} {mode:9s} new    {name:14s} n={out[-1]['n_primary']} cue n={out[-1]['cue_type'].get('n')}")
    for name, nv, tv in pooled_variants(new, trio, N["alias_units"]):
        args = pooled_inputs(new, trio, mode, nv, tv)
        out.append(row_of("pooled", name, nv[1] | tv[1], S.verdicts(*args, *ctx, n_perm), args, ()))
        log(f"{now()} {mode:9s} pooled {name:14s} n={out[-1]['n_primary']} cue n={out[-1]['cue_type'].get('n')}")
    return out


def registered(I, n_perm=B.N_PERM):
    """The registered tests on the registered inputs: score_new's main call and pooled_block's primary."""
    N, ctx = I["N"], (I["panel_rec"], I["rel"], I["v126"])
    o_new = S.verdicts(N["cov"], N["il"], N["P"], N["se"], *ctx, n_perm, exclude_industries=N["failed"])
    p = S.merge_pooled(pick(I["new"]), pick(I["trio"]))
    return o_new, S.verdicts(p["cov"], p["il"], p["P"], p["se"], *ctx, n_perm)


def in_five(name):
    return name in ("S-COI", "S-Floor6", "S-Cov-ties", "S-Alias") or name.startswith("S-LOCO-")


def file_row(doc, set_name, name):
    return (doc["sensitivities"] if set_name == "new" else doc["pooled"]).get(name)


def parity(doc, I, reg_new, reg_pool, locked):
    """(a) and (b) on mode locked against the verdict file (exact: every word, count and number identical)."""
    N, pf = I["N"], doc["pooled"]["primary"]
    inputs = {
        "panel": same(I["panel_rec"], doc["panel"]),
        "industries_failing_mc_situation": same(N["failed"], doc["industries_failing_mc_situation"]),
        "rated_units": len(N["rated"]) == doc["rated_units"],
        "mc_cov_ties": same(S.cov_near_pairs(N["rated"]), doc["mc_cov_ties"]),
        "il_reliability": same(I["rel"], doc["il_reliability"]),
        "v126_study_verdict": I["v126"] == doc["v126_study_verdict"],
        "s_alias_units": same(N["alias_units"], S.s_alias_units(doc["mc_alias"])),
        "registered_test_new_bit_for_bit": same(reg_new, doc["primary"]),
        "registered_test_pooled_words_n_labels": same([reg_pool["verdicts"], reg_pool["h35"]["n"], reg_pool["labels"]],
                                                      [pf["verdicts"], pf["n"], pf["labels"]])}
    a_rows, b_rows, compact = {}, {}, []
    for r in locked:
        f, tag = file_row(doc, r["set"], r["variant"]), f'{r["set"]} {r["variant"]}'
        ref = (reg_new if r["set"] == "new" else reg_pool)["h35"]["cue_type"]
        a = {"cue_values_equal_registered": same(r["cue_type"], ref)}
        if f is not None:
            a.update(cue_word=r["verdicts"]["cue_type"] == f["verdicts"]["cue_type"], n=r["n_primary"] == f["n"])
            b = {"primary_word": r["verdicts"]["primary"] == f["verdicts"]["primary"],
                 "robust_cell": r["verdicts"]["robust_cell"] == f["verdicts"]["robust_cell"],
                 "n": r["n_primary"] == f["n"]}
            if "labels" in f:
                b["labels"] = same(r["labels"], f["labels"])
            if "note" in f:
                b["note"] = r["note"] == f["note"]
            b_rows[tag] = b
        a_rows[tag] = a
        compact.append({"row": tag, "in_verdict_file": f is not None, "n": r["n_primary"], "verdicts": r["verdicts"],
                        "cue_type": r["cue_type"]})
    wanted = {f"{s} {n}" for s, blk in (("new", doc["sensitivities"]), ("pooled", doc["pooled"])) for n in blk
              if in_five(n)}
    missing = sorted(wanted - {f'{r["set"]} {r["variant"]}' for r in locked})
    fail_a = sorted(t for t, v in a_rows.items() if not all(v.values()))
    fail_b = sorted(t for t, v in b_rows.items() if not all(v.values()))
    fail_in = sorted(k for k, v in inputs.items() if not v)
    a_ok, b_ok = not fail_a, not fail_b and not fail_in and not missing
    return {"passed": a_ok and b_ok, "rule": "exact: every word, count and number identical (stricter than the "
                                              "registered reproduction tolerance of 0.01, section 8)",
            "a": {"passed": a_ok, "rows_checked": len(a_rows), "rows_in_verdict_file": len(b_rows), "failed": fail_a,
                  "checks": "cue-type word and n as in the verdict file; cue-type statistic, p and n equal to the "
                            "registered cue-type test (new: verdict file primary.h35.cue_type; pooled: the pooled "
                            "primary rebuilt here, whose words, n and labels match the verdict file)"},
            "b": {"passed": b_ok, "rows_checked": len(b_rows), "failed": fail_b, "inputs_failed": fail_in,
                  "verdict_file_rows_not_rebuilt": missing, "inputs": inputs,
                  "checks": "primary word, robust cell and n (labels and note where the file has them) as in the "
                            "verdict file; recorded inputs rebuilt; registered test reproduced bit for bit"},
            "locked_mode_rows": compact}


def invariance(locked, corr):
    """Mode corrected must leave the primary and partial tests as mode locked has them (only se changes their
    neighbour, the cue-type test)."""
    bad = []
    for L, C in zip(locked, corr):
        if (L["set"], L["variant"]) != (C["set"], C["variant"]):
            raise RuntimeError("row order differs between modes")
        if not (same(L["primary"], C["primary"]) and same(L["robust"], C["robust"]) and L["n_primary"] == C["n_primary"]
                and same(L["per_category"], C["per_category"]) and same(
                    [L["verdicts"]["primary"], L["verdicts"]["robust_cell"]],
                    [C["verdicts"]["primary"], C["verdicts"]["robust_cell"]])):
            bad.append(f'{L["set"]} {L["variant"]}')
    return {"passed": not bad and len(locked) == len(corr), "rows": len(corr), "differing": bad}


def table(doc, locked, corr):
    """The result table: for each variant and set, n, the statistic, p and the word under the locked decision rules
    (mode corrected), beside the locked scorer's word and the mode-locked values."""
    out = []
    for L, C in zip(locked, corr):
        f = file_row(doc, L["set"], L["variant"])
        lu, cu, removed = set(L["cue_units"]), set(C["cue_units"]), set(C["removed"])
        dropped = sorted(lu - cu)
        cl, cc = L["cue_type"], C["cue_type"]
        locked_word = f["verdicts"]["cue_type"] if f is not None else None
        out.append({
            "set": L["set"], "variant": L["variant"], "family": L["family"], "in_verdict_file": f is not None,
            "primary_n": C["n_primary"], "locked_word": locked_word,
            "locked_run": {"n": cl.get("n"), "statistic_rho_w": cl.get("rho_w"), "p": cl.get("p_perm_two_sided"),
                           "word": L["verdicts"]["cue_type"]},
            "corrected": {"n": cc.get("n"), "statistic_rho_w": cc.get("rho_w"), "p": cc.get("p_perm_two_sided"),
                          "word": C["verdicts"]["cue_type"], "word_before_cap": C["verdicts_before_cap"]["cue_type"],
                          "labels": C["labels"],
                          "note": ("S-COI not computable below the floor" if L["variant"] == "S-COI"
                                   and C["verdicts"]["cue_type"] == "UNDETERMINED" else None)},
            "units_removed_by_variant": len(removed),
            "cue_units_dropped": [u for u in dropped if u in removed],
            "cue_units_dropped_by_category_floor": [u for u in dropped if u not in removed],
            "cue_units_added": sorted(cu - lu),
            "word_changed": C["verdicts"]["cue_type"] != (locked_word or L["verdicts"]["cue_type"])})
    return out


def cue_of(o):
    c = o["h35"]["cue_type"]
    return {"n": c.get("n"), "statistic_rho_w": c.get("rho_w"), "p": c.get("p_perm_two_sided"),
            "word": o["verdicts"]["cue_type"], "primary_n": o["h35"]["n"]}


def compute(stage, n_perm=B.N_PERM, corrected=True, log=print):
    """Parity first (mode locked); mode corrected only if parity passes and `corrected` is set."""
    doc = json.loads((STUDY / "outputs/v128_verdicts.json").read_text(encoding="utf-8"))
    log(f"{now()} rebuilding the locked run's inputs")
    I = build_inputs(stage)
    log(f"{now()} registered tests (mode locked)")
    reg_new, reg_pool = registered(I, n_perm)
    locked = rows_for(I, "locked", n_perm, log)
    par = parity(doc, I, reg_new, reg_pool, locked)
    log(f"{now()} parity (a) {par['a']['passed']}, (b) {par['b']['passed']}")
    rec = {"parity": par, "registered": {"new": cue_of(reg_new), "pooled": cue_of(reg_pool)}, "invariance": None,
           "rows": None, "alias_units": I["N"]["alias_units"]}
    if not par["passed"] or not corrected:
        return rec
    corr = rows_for(I, "corrected", n_perm, log)
    rec["invariance"] = invariance(locked, corr)
    rec["rows"] = table(doc, locked, corr)
    log(f"{now()} invariance {rec['invariance']['passed']}")
    return rec


# ------------------------------------------------------------------ entry points
def checked_stage(stage):
    if not stage or not Path(stage).is_dir():
        raise SystemExit("REFUSED: --stage <folder staged by prereg/b1_stage_v1_28.sh> is needed")
    st = check_stage(stage)
    if not st["passed"]:
        raise SystemExit(f"REFUSED: the staged folder does not match prereg/b1_stage_v1_28.sh: {st['mismatches'][:5]}")
    return st


def run_once(stage, log=print):
    """--run: the single run. The marker is written before any statistic; a crash after it is a DEVIATIONS matter,
    never a silent re-run."""
    guard()
    pins = check_locked()
    st = checked_stage(stage)
    me = {"path": "postlock/correction_entry3_v1_28.py", "sha256": sha256(__file__)}
    marker = {"study": S.PHASE_ID, "entry": ENTRY, "approval": APPROVAL, "status": "started; no statistic computed yet",
              "started_utc": now(), "commit": git("rev-parse", "HEAD"),
              "changes_under_v1_28_at_start": git("status", "--porcelain", "--", ".").splitlines(),
              "script": me, "locked_inputs_sha256": pins, "stage_check": st}
    write_json(MARKER, marker)
    rec = compute(stage, B.N_PERM, corrected=True, log=log)
    done = bool(rec["parity"]["passed"] and rec["invariance"] and rec["invariance"]["passed"])
    out = {"study": S.PHASE_ID, "prereg_tag": S.PREREG_TAG, "entry": ENTRY, "approval": APPROVAL, "kind": KIND,
           "rule": RULE, "script": me,
           "run": {"started_utc": marker["started_utc"], "finished_utc": now(), "commit": marker["commit"],
                   "env": env()},
           "locked_inputs_sha256": pins, "stage_check": st, "seeds": H35_SEEDS, "n_perm": B.N_PERM,
           "bands": {"conf": B.IL_CONF, "fals": B.IL_FALS, "alpha": B.ALPHA, "n_floor": B.IL_NFLOOR,
                     "min_categories": 3, "min_units_per_category": A.MIN_UNITS_PER_CAT,
                     "cue_type_sign": "CONFIRMED if rho_w > 0 (the prediction), CONFIRMED_REVERSED if rho_w < 0"},
           **rec, "not_part_of_this_correction": NOT_PART}
    write_json(OUT, out)
    status = "completed" if done else ("stopped at parity" if not rec["parity"]["passed"] else "invariance failed")
    marker.update(status=status, finished_utc=out["run"]["finished_utc"],
                  output="postlock/correction_entry3_v1_28.json", output_sha256=sha256(OUT))
    write_json(MARKER, marker)
    log(f"{now()} {status}")
    return 0 if done else 2


def parity_only(stage, out=None, log=print):
    """--parity-only: mode locked and the parity checks; no corrected value is computed; nothing written in the
    repository."""
    if out is not None and Path(out).resolve().is_relative_to(Path(S.ROOT).resolve()):
        raise SystemExit("REFUSED: --out must be outside the repository")
    pins = check_locked()
    st = checked_stage(stage)
    rec = compute(stage, B.N_PERM, corrected=False, log=log)
    rec.update(mode="parity only: no corrected value computed", finished_utc=now(), stage_check=st,
               locked_inputs_sha256=pins, script={"sha256": sha256(__file__)}, env=env())
    if out is not None:
        write_json(out, rec)
    log(f"{now()} parity {'PASSED' if rec['parity']['passed'] else 'FAILED'}")
    return 0 if rec["parity"]["passed"] else 2


def main(argv=None):
    ap = argparse.ArgumentParser(description="v1.28 DEVIATIONS Entry 3: the cue-type rows of five sensitivities")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--run", action="store_true", help="the single run: parity, then the corrected rows")
    g.add_argument("--parity-only", action="store_true", help="parity alone; no corrected value is computed")
    ap.add_argument("--stage", required=True, help="folder staged by prereg/b1_stage_v1_28.sh")
    ap.add_argument("--out", default=None, help="--parity-only: a file outside the repository for its record")
    a = ap.parse_args(argv)
    if a.run:
        return run_once(a.stage)
    return parity_only(a.stage, a.out)


if __name__ == "__main__":
    sys.exit(main())
