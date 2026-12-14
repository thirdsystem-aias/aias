#!/usr/bin/env python3
"""score_v1_34.py -- AIAS(TM) v1.34 Grounding redesign scorer (pre-registration r5 DRAFT, 2026-12-13). No model is called.

G*_cite is v1.13's own-site share G* computed on the sources an answer CITES (search.citations) in place of the sources the
search tool retrieved, on the Anthropic and OpenAI models' search-on answers only. Everything shared with earlier studies is
IMPORTED, not re-written: v1.22's scorer (SHA-256 and git blob pinned in config_v1_34.PINNED_FILES; it imports v1.13's locked
scorer, also pinned) supplies answers, sources, D_b, G*, floors, rho_w, the permutation and bootstrap drivers, separability and
reliability verdicts, MQ checks, `retest_leg` and `retest_verdict`; v0.45's `rho_pw`, `perm_p_within` and `bootstrap` come
through `retest_leg` from the tag v0.45-prereg-r1 (bytes checked against the tag's blob, v1.22's `load_v045`). This file adds only:
  * a record loader that selects the Anthropic and OpenAI records BEFORE any source field is read (Google is never parsed);
  * per-unit, per-model counts (o, c, m) so that the t5 values can be frozen at Stage 0 and re-cut by panel at Stage 1;
  * the panel logic (common panel, provider-slot retest, one provider), HG1 to HG4 and downgrade-only HG3b, the gate GR;
  * the consequence row (read from the decision record), the sensitivities of section 7 and the quality checks;
  * Stage 0 (t5 values on the archived data, refused once any t6 record exists) and Stage 1 (refused before the lock and
    before Stage 0's output is on origin).
P and C* at t6 are computed here from t6's coded tables with v0.42's pi_hat and phi_panel (pc_from_coded). The P6 contingent arm's
collection script is NOT coded (it can only be written once t6 locks: p6_arm_v1_34.py refuses to run); Stage 1 reads its raw file and
coded tables when they are given, checks them against the arm's own tag, and pools them into the primary.

Usage
  python3 score_v1_34.py --check-pins
  python3 score_v1_34.py --stage 0 [--rehearsal | --late] --t5-raw F --t5-coded DIR --t5-brand-table F [--t5-coded-sq DIR]
                         --t4-raw F --t4-coded DIR [--v42 DIR --v45 DIR --v112 DIR]   (the three folders reproduce the L3 file, RP1)
  python3 score_v1_34.py --stage 1 --t6-raw F --t6-coded DIR --t6-tag TAG --stage0 F --stage0-commit SHA --cov F
                         [--p6-arm-raw F --p6-arm-coded DIR] [--t6-coded-sq DIR]
  python3 score_v1_34.py --stage 1 --not-run       (writes the NOT RUN record, on or after 2027-03-31 with no t6 tag)
  python3 score_v1_34.py --stage 1 --undetermined refused|lock-slip   (writes the UNDETERMINED record of section 10, once)
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import importlib.util
import json
import math
import os
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import config_v1_34 as CFG  # noqa: E402

REPO = Path(os.environ.get("AIAS_ROOT", str(HERE.parents[3])))
PHASE = REPO / CFG.PHASE_DIR


class Refused(SystemExit):
    pass


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha256_file(p):
    return sha256_bytes(Path(p).read_bytes())


def blob_id(data: bytes) -> str:
    """The git blob id of `data` (what `git hash-object` prints)."""
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def git(*args, check=False):
    r = subprocess.run(["git", *args], cwd=str(REPO), capture_output=True)
    if check and r.returncode:
        raise Refused(f"git {' '.join(args)} failed: {r.stderr.decode(errors='replace').strip()}")
    return r.stdout if r.returncode == 0 else None


# =========================================================================== pins (section 2.2, 9.1): refuse on any other bytes
def verify_pins(repo=None):
    """Every imported locked file equals its pinned git blob AND SHA-256; every tag blob equals its pin. Raises Refused."""
    repo = Path(repo or REPO)
    rows = {}
    for rel, (blob, sha) in CFG.PINNED_FILES.items():
        data = (repo / rel).read_bytes()
        have = (blob_id(data), sha256_bytes(data))
        rows[rel] = {"blob": have[0], "sha256": have[1], "pinned_blob": blob, "pinned_sha256": sha,
                     "match": have == (blob, sha)}
    for (tag, path), blob in CFG.PINNED_TAG_BLOBS.items():
        r = subprocess.run(["git", "rev-parse", f"{tag}:{path}"], cwd=str(repo), capture_output=True, text=True)
        rows[f"{tag}:{path}"] = {"blob": r.stdout.strip() or None, "pinned_blob": blob, "match": r.stdout.strip() == blob}
    bad = [k for k, v in rows.items() if not v["match"]]
    if bad:
        raise Refused("REFUSED: pinned dependency differs from its pin: " + "; ".join(bad))
    return rows


PINS = verify_pins()                       # before the locked modules are imported
sys.path.insert(0, str(REPO / "osf/methodology/v1_22/scripts"))
import score_v1_22 as S  # noqa: E402  (v1.22's locked scorer; imports v1.13's locked scorer as S.A)

A = S.A
C, M, F, U = CFG.C, CFG.M, CFG.F, CFG.U


# =========================================================================== small helpers
def _f(v):
    return A._finite(v)


def key_str(k):
    return f"{k[0]}|{k[1]}"


def key_tuple(s):
    a, b = s.split("|", 1)
    return (a, b)


def r4(v):
    return round(v, 4) if isinstance(v, float) else v


def now_utc():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# =========================================================================== loader (section 2.3, 3.2, 3.3, 9.1)
def split_providers(records):
    """The Anthropic and OpenAI records, chosen by `provider` ALONE, before any other field is read or parsed. A record of
    any other provider is never selected, its `search` field never touched (section 3.3)."""
    return [r for r in records if r.get("provider") in CFG.PROVIDERS]


def comparator_panel(records):
    """Models with answered S1 Phase B records, any provider (their IDs only; no source field is read). t6's comparators
    P and C* follow t6's own panel (section 2.3 choice 4); the extra search-off arms have no S1 records."""
    recs = A.dedupe_calls(records)
    return tuple(sorted({r["model_requested"] for r in recs if r.get("condition") == "S1" and r.get("phase") == "B"
                         and A.is_answered(r)}))


def load_answers(records, coded_b, units, classes, coded_b_sq=None):
    """One wave's G*_cite inputs from its raw records. Returns the kept panel, the four answer sets (cited, sources, cited text
    where the URL list is empty, and cited with the S-Q names), MQ2 on sources, MQ-C on citations and the per-model counts.
    Two models in one provider slot (a replacement during the window; section 3.2): the one that answered at least 81 of the
    slot's 90 calls is used; if both or neither did, their answers are pooled under one slot name ("<provider>-slot"), which
    differs from t5's model ID and so carries the label "model changed" (section 3.5)."""
    recs_two = A.dedupe_calls(split_providers(records))
    providers = {r["model_requested"]: r["provider"] for r in recs_two}
    panel_raw = tuple(sorted({r["model_requested"] for r in recs_two if r.get("condition") == "S1" and r.get("phase") == "B"
                              and A.is_answered(r)}))
    cat_all = A.select_calls(recs_two, panel_raw, "S1", "B")
    n_ans = {m: sum(r["model_requested"] == m for r in cat_all) for m in panel_raw}
    by_prov = collections.defaultdict(list)
    for m in panel_raw:
        by_prov[providers[m]].append(m)
    slot_of, panel, slot_note = {}, [], {}
    floor_n = CFG.ANSWERED_MIN * CFG.S1_CALLS_PER_MODEL
    for prov in sorted(by_prov):
        ms = by_prov[prov]
        good = [m for m in ms if n_ans[m] >= floor_n]
        if len(ms) == 1:
            panel.append(ms[0])
        elif len(good) == 1:
            panel.append(good[0])
            slot_note[prov] = {"rule": "the one model with at least 81 of 90 answered calls", "used": good[0], "models": ms}
        else:
            slot = f"{prov}-slot"
            for m in ms:
                slot_of[m] = slot
            panel.append(slot)
            providers[slot] = prov
            slot_note[prov] = {"rule": "pooled under the slot (both or neither model reached 81 of 90)", "used": slot, "models": ms}
    panel = tuple(sorted(panel))
    cat = [dict(r, model_requested=slot_of.get(r["model_requested"], r["model_requested"])) for r in cat_all
           if slot_of.get(r["model_requested"], r["model_requested"]) in panel]
    for r in [r for r in recs_two if r.get("condition") == "S1" and A.is_answered(r)]:       # MQ1: every record parses
        A.answer_sources(r, classes, set(), A.PRIMARY_FIELD)
        A.answer_sources(r, classes, set(), A.CITED_FIELD)
    named = A.named_index(coded_b, units)
    answered = {m: sum(r["model_requested"] == m for r in cat) for m in panel}
    dropped = [m for m in panel if answered[m] < floor_n]
    src = A.build_answers(cat, named, units, classes)
    cit = A.build_answers(cat, named, units, classes, A.CITED_FIELD)
    txt = A.build_answers(cat, named, units, classes, A.CITED_FIELD, with_text_urls=True)
    for a, t in zip(cit, txt):                       # S-Text: the answer's text URLs only where its URL list is empty
        if a["sources"]:
            t["sources"] = a["sources"]
    mq2, mqc = A.mq2_search_use(src, panel), A.mq2_search_use(cit, panel)
    dropped += [m for m in panel if mq2[m]["dropped_from_g_star"] and m not in dropped]
    kept = [m for m in panel if m not in dropped]
    sets = {"cite": cit, "src": src, "text": txt}
    if coded_b_sq is not None:
        sets["cite_sq"] = A.build_answers(cat, A.named_index(coded_b_sq, units), units, classes, A.CITED_FIELD)
    sets = {k: [a for a in v if a["model"] in kept] for k, v in sets.items()}
    return {"panel": list(panel), "kept": kept, "dropped": dropped, "answered": answered, "providers": providers,
            "mq2": mq2, "mqc": mqc, "sets": sets, "cat": [r for r in cat if r["model_requested"] in kept],
            "slot_rule": slot_note,
            "served": {m: sorted({str(r.get("served_model")) for r in cat if r["model_requested"] == m}) for m in panel}}


def unit_counts(answers, units):
    """{model: {unit key: [o, c, m]}} (o None for a unit without D_b). c = answers with a resolved source naming the unit."""
    out = {}
    for model in sorted({a["model"] for a in answers}):
        st = A.brand_stats([a for a in answers if a["model"] == model], units, floor=0)
        out[model] = {k: [v["o"], v["g"], v["m"]] for k, v in st.items()}
    return out


def g_from_counts(counts, models, units, floor=CFG.FLOOR_C, denominator="g"):
    """G* per unit from per-model counts, as A.brand_stats + A.gstar_map compute it on the pooled answers of `models`."""
    out = {}
    for k, u in units.items():
        has_db = u["status"] == "RESOLVED"
        o = sum((counts[m][k][0] or 0) for m in models if m in counts)
        c = sum(counts[m][k][1] for m in models if m in counts)
        m_ = sum(counts[m][k][2] for m in models if m in counts)
        den = c if denominator == "g" else m_
        out[k] = (100.0 * (o / den)) if (has_db and c >= floor and den) else None
    return out


def counts_to_json(counts):
    return {m: {key_str(k): v for k, v in d.items()} for m, d in counts.items()}


def counts_from_json(doc):
    return {m: {key_tuple(k): v for k, v in d.items()} for m, d in doc.items()}


# =========================================================================== comparators P and C* (section 2.3 choice 4)
def excluded_calls(records, panel):
    """= v1.13 t4_excluded with the panel as a parameter (v1.13's hard-codes the series panel and its Gemini 4 Argon ID, which
    t6 will not serve; section 3.4). One record per call (last answered attempt, else last attempt); excluded = outside the
    design (model not in the panel, condition not S0 / S1, Phase B run outside 1-3, Phase A other than S0 run 1) and answered
    calls served by another model ID. Reads no source field."""
    best = {}
    for r in records:
        cid = r["call_id"]
        if cid not in best or A.v042_answered(r) or not A.v042_answered(best[cid]):
            best[cid] = r
    excl = set()
    for cid, r in best.items():
        ok = r.get("model_requested") in panel and r.get("condition") in ("S0", "S1")
        if ok and r.get("phase") == "B":
            ok = r.get("run") in A.T4_RUNS
        elif ok and r.get("phase") == "A":
            ok = (r.get("condition"), r.get("run")) == ("S0", 1)
        else:
            ok = False
        if not ok:
            excl.add(cid)
        elif A.v042_answered(r) and r.get("served_model") and not A.served_ok(r.get("model_requested"), r["served_model"]):
            excl.add(cid)
    return excl


def comparators(records, coded_a, coded_b, brand_table_rows, units, panel):
    """P and C* in S0 and S1 on `panel` (all providers' search-off and search-on coded rows), v1.13's p_t4 and c_star_t4."""
    excluded = excluded_calls(records, panel)
    P = {c: A.p_t4(brand_table_rows, coded_a, units, c, tuple(panel), excluded) for c in ("S0", "S1")}
    Cm = {c: A.c_star_t4(brand_table_rows, coded_b, units, c, tuple(panel), excluded) for c in ("S0", "S1")}
    return P, Cm, excluded


class SchemaFailure(Refused):
    """A missing input or a table the comparators cannot be built from: a schema failure, never a result (section 5)."""


def load_v045_checked():
    """v1.22's load_v045 (v0.45's scorer by tag blob), and v0.42's scorer as cached beside it checked against its pin."""
    SC = S.load_v045()
    want = CFG.PINNED_TAG_BLOBS[("v0.42-prereg-r1", "osf/v42/scripts/score_v0_42.py")]
    got = blob_id(Path(SC.S.__file__).read_bytes())
    if got != want:
        raise Refused(f"REFUSED: v0.42's scorer as loaded is blob {got}, not the pinned {want}")
    return SC


def check_columns(rows, required, name):
    if not rows:
        raise SchemaFailure(f"SCHEMA FAILURE: {name} has no rows")
    miss = [c for c in required if c not in rows[0]]
    if miss:
        raise SchemaFailure(f"SCHEMA FAILURE: {name} lacks the column(s) {', '.join(miss)}: not a result, the input is wrong")


def _typed(rows):
    return [dict(r, run=int(r["run"])) for r in rows]


def t6_comparator_models(records):
    """The models behind P and C* (section 2.3 choice 4, R2-D). S0: the models with an answered search-off PHASE A record, Google's
    included (a search-off answer is not a grounded result). t6's block 4x arms are asked search-off on the category questions
    only (Phase B), have no Phase A record and so never enter P or C*. S1: the Anthropic and OpenAI models with answered S1
    Phase B records ("reduced panel"); t6 collects no Google search-on call and none is analysed. Reads call metadata only."""
    recs = A.dedupe_calls(records)
    s0 = sorted({r["model_requested"] for r in recs if r.get("condition") == "S0" and r.get("phase") == "A" and A.is_answered(r)})
    s1 = sorted({r["model_requested"] for r in recs if r.get("condition") == "S1" and r.get("phase") == "B" and A.is_answered(r)
                 and r.get("provider") in CFG.PROVIDERS})
    return {"S0": s0, "S1": s1}


def pi_phi_columns(coded_a, coded_b, units, models_by_cond, excluded):
    """pi_hat, phi and the phi partition per unit and condition: v0.42's own pi_hat and phi_panel (loaded through v0.45, bytes
    pinned) on the models of each condition, on v0.42's Data over the coded Phase B rows with the excluded calls dropped. These are
    the columns pi_N3_<c>, phi_N3_<c> and phi_partition_N3_<c> of v0.42's brand table when the models are N3."""
    S42 = load_v045_checked().S
    brands = [(A.CODER_SUB[u["substrate"]], u["coder_key"]) for u in units.values()]
    Dd = S42.Data(brands, _typed(coded_a), _typed(coded_b), excluded=frozenset(excluded))
    out = {}
    for cond, models in models_by_cond.items():
        pi, ph = S42.pi_hat(Dd, list(models), cond), S42.phi_panel(Dd, list(models), cond)
        out[cond] = {k: (pi[(A.CODER_SUB[u["substrate"]], u["coder_key"])],) + tuple(ph[(A.CODER_SUB[u["substrate"]], u["coder_key"])][:2])
                     for k, u in units.items()}
    return out


def pc_from_coded(coded_a, coded_b, units, models_by_cond, excluded):
    """P and C* in S0 and S1 from the coded tables, each condition on its own models: P = 100 (C_P / M + 2 pi_hat) / 3 with C_P / M
    the recognised share over the coded S0 Phase A rows of the condition's M models, and C* = 100 (1 - phi / phi_max) with
    phi_max = F M / (M - 1), F = 6 (9 for M = 3, 12 for M = 2), 100 where v0.42's partition is saturated, only with at least 6
    mentions (v1.13's rules, rescaled to M)."""
    for cond, ms in models_by_cond.items():
        if len(ms) < 2:
            raise SchemaFailure(f"SCHEMA FAILURE: fewer than two models for the {cond} comparators: {list(ms)}")
    cols = pi_phi_columns(coded_a, coded_b, units, models_by_cond, excluded)
    byc = A._by_coder(units)
    P, Cm, phi_max = {}, {}, {}
    for cond, models in models_by_cond.items():
        Mm = len(models)
        phi_max[cond] = CFG.TWO_MODEL_FRAMES * Mm / (Mm - 1)
        rec, ment = {}, {}
        for r in coded_a:
            if r["condition"] != A.RECOGNITION_CONDITION or r["model"] not in models or r["call_id"] in excluded:
                continue
            if r.get("recognized") in ("", None):
                continue
            k = byc.get((r["substrate"], r["brand"]))
            if k is not None:
                t = rec.setdefault(k, [0, 0])
                t[0] += int(r["recognized"])
                t[1] += 1
        for r in coded_b:
            if r["condition"] != cond or r["model"] not in models or r["call_id"] in excluded:
                continue
            k = byc.get((r["substrate"], r["brand"]))
            if k is not None and int(r["run"]) in A.T4_RUNS:
                ment[k] = ment.get(k, 0) + int(r["mentioned"])
        P[cond], Cm[cond] = {}, {}
        for k in units:
            p, phi, part = cols[cond][k]
            P[cond][k] = (100.0 * (rec[k][0] / rec[k][1] + 2.0 * p) / 3.0) if (k in rec and rec[k][1] and p is not None
                                                                              and _f(p)) else None
            phi_v = 0.0 if part == "saturated" else (phi if part == "defined" and phi is not None else None)
            Cm[cond][k] = (100.0 * (1.0 - phi_v / phi_max[cond])
                           if phi_v is not None and ment.get(k, 0) >= A.C_STAR_MIN_MENTIONS else None)
    return {"P": P, "C": Cm, "models": {c: list(m) for c, m in models_by_cond.items()}, "phi_max": phi_max, "columns": cols}


def two_model_pc(coded_a, coded_b, units, models, excluded):
    """S-TwoModelPC: P and C* on the same models as G*_cite for both conditions (labelled "reduced panel")."""
    if len(models) < 2:
        return None
    r = pc_from_coded(coded_a, coded_b, units, {"S0": list(models), "S1": list(models)}, excluded)
    return {"P": r["P"], "C": r["C"], "models": list(models), "phi_max": r["phi_max"]["S0"], "label": CFG.LABEL_REDUCED_PANEL}


def schema_guard(units, g_cite, P, Cm):
    """Stage 1's guard (B1): fewer than 30 G*_cite-rated units with a finite comparator in any of the four comparator maps is a
    schema failure, not a result."""
    need = CFG.SCHEMA_MIN_RATED_WITH_COMPARATOR
    got = {}
    for nm, comp in (("P", P), ("C*", Cm)):
        for cond in ("S0", "S1"):
            got[f"{nm}_{cond}"] = sum(1 for k in units if _f(g_cite.get(k)) and _f((comp.get(cond) or {}).get(k)))
    bad = {k: v for k, v in got.items() if v < need}
    if bad:
        raise SchemaFailure("SCHEMA FAILURE: fewer than 30 G*_cite-rated units carry a finite comparator (" +
                            ", ".join(f"{k}: {v}" for k, v in sorted(bad.items())) + "): not a result, the input is wrong")
    return got


# =========================================================================== panel logic (section 3.5, 3.6)
def panel_logic(models5, providers5, models6, providers6, panel_all6=()):
    """HG3's panel and the labels. Two common models: common panel, no label. Fewer than two: the provider-slot retest, each
    slot filled by whichever model that wave served, labelled "model changed" when the IDs differ. One kept t6 model: "one
    provider" (the t5 model of the same provider is read). Both slots empty: no panel (every test UNDETERMINED)."""
    labels = []
    if not models6:
        return {"mode": "none", "m5": [], "m6": [], "labels": [], "reason": "both provider slots empty"}
    provs6 = {providers6[m] for m in models6}
    m5 = [m for m in models5 if providers5[m] in provs6]
    m6 = list(models6)
    common = [m for m in m6 if m in m5]
    if len(common) >= 2:
        m5 = m6 = common
        mode = "common panel"
    else:
        mode = "provider-slot retest"
    if set(m5) != set(m6):
        labels.append(CFG.LABEL_MODEL_CHANGED)
    if len(models6) == 1:
        labels.append(CFG.LABEL_ONE_PROVIDER)
    return {"mode": mode, "m5": m5, "m6": m6, "labels": labels, "reason": None}


# =========================================================================== gate (section 5)
def gate(hg1, hg2, hg3, hg3b, hg4, one_provider=False, no_panel=False):
    """FAIL: any of HG1-HG3 FALSIFIED. UNDETERMINED: otherwise any of HG1-HG3 UNDETERMINED. PASS: otherwise HG1-HG3 all
    CONFIRMED and neither HG3b nor HG4 FALSIFIED. MARGINAL: otherwise. A PASS with one provider reads MARGINAL (section 3.6)."""
    if no_panel:
        return U
    p = (hg1, hg2, hg3)
    if F in p:
        out = CFG.FAIL
    elif U in p:
        out = U
    elif all(v == C for v in p) and hg3b != F and hg4 != F:
        out = CFG.PASS
    else:
        out = M
    if out == CFG.PASS and one_provider:
        out = M
    return out


def consequence(gr, path=None):
    """The consequence row of section 6 for a GR value, read from the decision record (anchor file)."""
    p = Path(path) if path else REPO / CFG.DECISION_FILE
    doc = json.loads(p.read_text(encoding="utf-8"))
    rows = doc.get("consequence")
    if not isinstance(rows, dict):
        raise Refused(f"REFUSED: {p.name} holds no consequence rows")
    key = CFG.CONSEQUENCE_KEYS.get(gr)
    if key is None or key not in rows:
        raise Refused(f"REFUSED: no consequence row for GR value {gr!r}")
    return {"gr": gr, "row": key, "text": rows[key], "source": f"{CFG.DECISION_FILE} (decision record)"}


# =========================================================================== one evaluation (HG1 to HG4, HG3b, GR)
def _leg_brief(x):
    return {"condition": x.get("condition"), "n": x["n"], "rho_w": r4(x["rho_w"]), "p": r4(x["p"]),
            "ci90": None if not x.get("ci90") else [r4(x["ci90"]["lo"]), r4(x["ci90"]["hi"])],
            "below_n_floor": x["below_n_floor"], "per_substrate": x.get("per_substrate"),
            "dropped_substrates": x.get("dropped_substrates")}


def retest_uncentred(gA, gB, units, exclude=()):
    """S-Uncentred for HG3: v0.42's uncentred pooled rho on the units rated at both waves (a value and a band read only)."""
    SC = load_v045_checked()
    bk = S.v045_brand_key(units)
    inv = {v: k for k, v in bk.items()}
    keys = [inv[b] for b in SC.brands_list() if b in inv and inv[b] not in exclude and _f(gA.get(inv[b]))
            and _f(gB.get(inv[b]))]
    import numpy as np
    x = np.array([float(gA[k]) for k in keys])
    y = np.array([float(gB[k]) for k in keys])
    g = np.array([bk[k][0] for k in keys])
    rho = SC.S.rho_unc(x, y, g) if len(keys) >= 3 else None
    rho = float(rho) if rho is not None and _f(rho) else None
    n = len(keys)
    if rho is None or n < CFG.UNIT_FLOOR:
        v = U
    elif rho >= CFG.RETEST_CONFIRM:
        v = "CONFIRMED (band only, p not computed)"
    elif rho < CFG.RETEST_FALSIFY:
        v = F
    else:
        v = M
    return {"n": n, "rho_unc": r4(rho), "verdict": v, "note": "band read of the uncentred rho; no permutation p"}


def evaluate(inp, n_perm=CFG.N_PERM, n_boot=CFG.N_BOOT_SEP, n_boot_retest=CFG.N_BOOT_RETEST, opts=None, with_hg3b=True,
             with_hg3=True, with_hg4=True, brief=False):
    """HG1-HG4, HG3b and GR for one choice of options.
    inp = {units, t6: {kept, providers, sets, P, C, [two, sq], panel_all, g_map?}, t5: {models, providers, counts, ...},
           cov: {unit: Cov*} or None, t6_noarm: the t6 bundle without the P6 arm's answers, or None}.
    opts: field ('cite' | 'src' | 'text' | 'cite_sq'), floor, denominator, centred, exclude, comp ('two' | 'sq')."""
    o = opts or {}
    units, t6, t5 = inp["units"], inp["t6"], inp["t5"]
    field, floor, den = o.get("field", "cite"), o.get("floor", CFG.FLOOR_C), o.get("denominator", "g")
    centred, ex = o.get("centred", True), tuple(o.get("exclude", ()))
    kept = list(t6["kept"])
    res = {"options": {k: (len(v) if k == "exclude" else v) for k, v in o.items()}}
    pl = panel_logic(t5["models"], t5["providers"], kept, t6["providers"], t6.get("panel_all", ()))
    res["panel"] = {"t5": t5["models"], "t6": kept, "mode": pl["mode"], "hg3_t5_models": pl["m5"],
                    "hg3_t6_models": pl["m6"]}
    res["labels"] = (list(pl["labels"]) + ([CFG.LABEL_P6] if inp.get("t6_noarm") is not None else [])
                     + ([CFG.LABEL_REDUCED_PANEL] if o.get("comp") != "two" else []))
    if pl["mode"] == "none":
        res["verdicts"] = {h: U for h in ("HG1", "HG2", "HG3", "HG3b", "HG4")}
        res["GR"] = gate(U, U, U, U, U, no_panel=True)
        res["note"] = "both provider slots empty: every test UNDETERMINED"
        return res
    if "g_map" in t6 and field == "cite":
        g6 = t6["g_map"]
        ans = None
    else:
        ans = list(t6["sets"][field])
        g6, _ = S.gstar(ans, units, floor, den)
    res["rated_t6"] = sum(_f(v) for k, v in g6.items() if k not in ex)
    mq5 = A.mq5_degenerate({k: v for k, v in g6.items() if k not in ex})
    res["MQ5"] = mq5
    comp = t6[o["comp"]] if o.get("comp") else t6
    seeds = CFG.SEEDS
    h1 = S.sep_test(g6, comp["P"], seeds["HG1"], n_perm, n_boot, centred, ex, mq5["failed"])
    h2 = S.sep_test(g6, comp["C"], seeds["HG2"], n_perm, n_boot, centred, ex, mq5["failed"])
    res["HG1"], res["HG2"] = ({"verdict": h["verdict"], "legs": [_leg_brief(x) for x in h["legs"]]} for h in (h1, h2))
    v = {"HG1": h1["verdict"], "HG2": h2["verdict"]}
    # HG3: the retest t5 -> t6 on the panel of panel_logic
    if with_hg3:
        cts5 = (t5["counts"].get(field) if t5.get("counts") else None)
        if t5.get("g_map") is not None and field == "cite":          # map-level worlds (calibration batch only)
            cts5 = {"_map": {}}
        if cts5 is None or not pl["m5"] or not pl["m6"]:
            v["HG3"] = U
            res["HG3"] = {"verdict": U, "reason": "no t5 values for this field or no common provider slot"}
        else:
            if t5.get("g_map") is not None and field == "cite":
                g5 = t5["g_map"]
            else:
                g5 = g_from_counts(counts_from_json_if_needed(cts5), pl["m5"], units, floor, den)
            if ans is None:
                g6h = g6
            else:
                g6h = g_from_counts(unit_counts(ans, units), pl["m6"], units, floor, den)
            if centred:
                rt = S.retest_leg(g5, g6h, units, seeds["HG3"], n_perm, n_boot_retest, ex)
            else:
                rt = dict(retest_uncentred(g5, g6h, units, ex), seed=None)
            res["HG3"] = rt
            v["HG3"] = rt["verdict"]
    else:
        v["HG3"] = U
    # HG3b: downgrade-only per-run reliability on t6's cited answers (needs the answers)
    if with_hg3b and ans is not None:
        runs_use = tuple(t6.get("whole_runs") or ()) if t6.get("arm_used") else (1, 2, 3)      # S6: the arm's partial runs are not read
        runs = A.per_run_maps(ans, units, runs_use, CFG.FLOOR_RUN)
        t = A.reliability_test(runs, seeds["HG3b"], n_perm, centred, ex)
        res["HG3b"] = {"verdict": A.reliability_verdict(t), "rel1": r4(t["rel1"]), "rel3": r4(t["rel3"]), "p": r4(t["p"]),
                       "n_qualifying_pairs": t["n_qualifying_pairs"],
                       "pairs": [{"pair": list(p["pair"]), "n": p["n"], "rho_w": r4(p["rho_w"]),
                                  "qualifies": p["qualifies"]} for p in t["pairs"]]}
        v["HG3b"] = res["HG3b"]["verdict"]
    else:
        v["HG3b"] = U
        res["HG3b"] = {"verdict": U, "reason": "not computed in this evaluation"}
    # HG4: Coverage, cross-time, downgrade-only
    cov = inp.get("cov")
    if with_hg4 and cov is not None:
        leg = A.sep_leg(g6, cov, seeds["HG4"], n_perm, n_boot, centred, exclude=ex)
        v["HG4"] = A.sep_verdict([dict(leg, condition="Cov*")], mq5["failed"])
        res["HG4"] = {"verdict": v["HG4"], "legs": [_leg_brief(dict(leg, condition="Cov*"))],
                      "label": "cross-time: Coverage comes from its own collection"}
    else:
        v["HG4"] = U
        res["HG4"] = {"verdict": U, "reason": "no Coverage input" if cov is None else "not computed"}
    res["verdicts"] = v
    one = CFG.LABEL_ONE_PROVIDER in res["labels"]
    res["GR_before_labels"] = gate(v["HG1"], v["HG2"], v["HG3"], v["HG3b"], v["HG4"])
    res["GR"] = gate(v["HG1"], v["HG2"], v["HG3"], v["HG3b"], v["HG4"], one_provider=one)
    if brief:
        return {"verdicts": v, "GR": res["GR"], "labels": res["labels"],
                "rho": {h: [x["rho_w"] for x in res[h]["legs"]] for h in ("HG1", "HG2")},
                "rho_hg3": (res.get("HG3") or {}).get("rho_pw") if centred else (res.get("HG3") or {}).get("rho_unc"),
                "n_rated": res["rated_t6"]}
    return res


def counts_from_json_if_needed(c):
    """Per-model counts as stored in a Stage 0 file (unit keys as 'sub|id') or already as tuples."""
    first = next(iter(c.values()), {})
    k0 = next(iter(first), None)
    return counts_from_json(c) if isinstance(k0, str) else c


# =========================================================================== sensitivities (section 7; none changes GR)
def sensitivity_specs(inp):
    units, t6, t5 = inp["units"], inp["t6"], inp["t5"]
    coi = tuple(S.coi_keys(units))
    spec = {"S-Sources": {"field": "src"},
            "S-COI": {"exclude": coi},
            "S-House": {"exclude": tuple(sorted(A.HOUSE_PORTAL_UNITS))},
            "S-Floor3": {"floor": CFG.FLOOR_SENS[0]}, "S-Floor10": {"floor": CFG.FLOOR_SENS[1]},
            "S-m": {"denominator": "m"},
            "S-Uncentred": {"centred": False},
            "S-Text": {"field": "text"}}
    if t6.get("two"):
        spec["S-TwoModelPC"] = {"comp": "two"}
    if t6["sets"].get("cite_sq") is not None and t6.get("sq") and (t5.get("counts") or {}).get("cite_sq") is not None:
        spec["S-Q"] = {"field": "cite_sq", "comp": "sq"}
    if inp.get("t6_noarm") is not None:
        spec["S-P6arm"] = {"noarm": True}                  # "without the arm": t6's own answers only (section 11)
    return spec


def run_sensitivities(inp, base, n_perm=CFG.N_PERM):
    """Each sensitivity re-computes the verdict-bearing tests with no bootstrap; S-LOCO leaves each category out for HG1 and
    HG2. A sensitivity whose input is not supplied is listed as not available. No sensitivity changes GR."""
    out = {}
    spec = sensitivity_specs(inp)
    for name, o in spec.items():
        o = dict(o)
        use = inp
        if o.pop("noarm", False):
            use = dict(inp, t6=inp["t6_noarm"], t6_noarm=None)
        r = evaluate(use, n_perm, 0, CFG.N_BOOT_RETEST, o, with_hg3b=name in ("S-P6arm", "S-Uncentred"),
                     with_hg4=name not in ("S-Text", "S-Q"), brief=True)
        out[name] = r
    loco = {}
    for cat in A.SUBSTRATES:
        ex = tuple(k for k in inp["units"] if k[0] == cat)
        loco[cat] = evaluate(inp, n_perm, 0, CFG.N_BOOT_RETEST, {"exclude": ex}, with_hg3=False, with_hg3b=False,
                             with_hg4=False, brief=True)["verdicts"]
        loco[cat] = {h: loco[cat][h] for h in ("HG1", "HG2")}
    out["S-LOCO"] = loco
    all_names = ("S-Sources", "S-COI", "S-House", "S-Floor3", "S-Floor10", "S-m", "S-TwoModelPC", "S-Uncentred", "S-LOCO",
                 "S-Text", "S-P6arm", "S-Q")
    out["_not_available"] = [n for n in all_names if n not in out]
    changes = {}
    for name, s in out.items():
        if name.startswith("_"):
            continue
        rows = s.items() if name == "S-LOCO" else [(None, s.get("verdicts"))]
        for sub, vv in rows:
            for h, x in (vv or {}).items():
                if "band only" in str(x):                    # S-Uncentred's HG3 is a band read with no p-value (not a verdict)
                    continue
                if base["verdicts"].get(h) is not None and x != base["verdicts"][h]:
                    changes.setdefault(name if sub is None else f"{name}:{sub}", {})[h] = [x, base["verdicts"][h]]
    out["_verdict_changes"] = changes
    return out


# =========================================================================== quality checks (section 4.6)
def mq_block(w, units, classes, answers_cited):
    """MQ1 (parsed records), MQ2 on sources and MQ-C on citations per model, MQ3 (label), MQ8, MQ-R. MQ4 has no input (no Google
    source field is read); MQ5 is part of every evaluation."""
    cites_flag = {m: bool(v["share"] is not None and v["share"] < CFG.MQC_FLAG) for m, v in w["mqc"].items()}
    g_c, _ = S.gstar(w["sets"]["cite"], units)
    g_s, _ = S.gstar(w["sets"]["src"], units)
    return {"MQ2_on_sources": {m: {k: v[k] for k in ("answers", "with_source", "share", "dropped_from_g_star")}
                               for m, v in w["mq2"].items()},
            "MQ_C_on_citations": {m: {k: v[k] for k in ("answers", "with_source", "share")} for m, v in w["mqc"].items()},
            "MQ_C_flag_citations_rarely_used": cites_flag,
            "MQ3": A.mq3_class_coverage(answers_cited),
            "MQ4": "no input: no Google source field is read (section 3.4)",
            "MQ8": A.mq8_citations_vs_sources(w["cat"], classes),
            "MQ_R_units_rated": {"G_star_cite": sum(_f(v) for v in g_c.values()),
                                 "G_star_sources_same_models": sum(_f(v) for v in g_s.values())},
            "served_ids": w["served"], "answered": w["answered"], "dropped": w["dropped"]}


# =========================================================================== guards (section 9.2, 10)
def list_refs(strict=True):
    """Tag and branch names, local and on origin (a read of git refs). strict: an unreachable origin refuses."""
    names = set()
    out = git("for-each-ref", "--format=%(refname)")
    for ln in (out or b"").decode().splitlines():
        names.add(re.sub(r"^refs/(tags|heads|remotes/origin)/", "", ln.strip()))
    r = subprocess.run(["git", "ls-remote", "--heads", "--tags", "origin"], cwd=str(REPO), capture_output=True, timeout=60)
    if r.returncode:
        if strict:
            raise Refused("REFUSED: origin's refs could not be read, so the absence of a t6 record there is not shown")
    else:
        for ln in r.stdout.decode().splitlines():
            if "\t" in ln:
                names.add(re.sub(r"^refs/(tags|heads)/", "", ln.split("\t", 1)[1]).removesuffix("^{}"))
    return sorted(names)


def worktree_roots():
    """Every checkout of this repository, the main one and each linked worktree (git worktree list)."""
    out = git("worktree", "list", "--porcelain") or b""
    roots = [Path(ln.split(" ", 1)[1]) for ln in out.decode().splitlines() if ln.startswith("worktree ")]
    return roots or [REPO]


def t6_hits(roots=None, ref_names=None, strict=True):
    """Evidence that a t6 record exists: a raw file under t6's data folders in any checkout of this repository, or a t6 ref."""
    roots = [Path(r) for r in (roots if roots is not None else worktree_roots())]
    hits = []
    for rt in roots:
        for pat in CFG.T6_RAW_GLOBS:
            hits += [str(p) for p in rt.glob(pat)]
    names = ref_names if ref_names is not None else list_refs(strict)
    hits += [f"ref:{n}" for n in names if re.match(CFG.T6_REF_REGEX, n)]
    return sorted(set(hits))


def guard_no_t6(roots=None, ref_names=None, strict=True):
    """Stage 0 refuses once any t6 record exists, so that Stage 0's output cannot see t6's data."""
    hits = t6_hits(roots, ref_names, strict)
    if hits:
        raise Refused("REFUSED: a t6 record exists (" + "; ".join(h.split("/")[-1] if not h.startswith("ref:") else h
                                                               for h in hits[:6]) + "): Stage 0 runs before t6, never after")
    return True


def utc_now():
    return datetime.now(timezone.utc)


def parse_utc(v):
    t = datetime.fromisoformat(str(v).replace("Z", "+00:00"))
    return t if t.tzinfo else t.replace(tzinfo=timezone.utc)


def guard_stage0_clock(now=None, late=False):
    """Stage 0 is due before t6's first call. At or after the opening of t6's window it refuses unless it runs as the labelled
    late Stage 0 (section 10)."""
    now = now or utc_now()
    if now >= parse_utc(CFG.T6_FIRST_CALL_UTC) and not late:
        raise Refused(f"REFUSED: it is {now:%Y-%m-%dT%H:%M:%SZ}, at or after {CFG.T6_FIRST_CALL_UTC}; "
                      "Stage 0 now runs only as the labelled late Stage 0 (--late)")
    return True


def guard_lock():
    commit = S.tag_commit_on_origin(CFG.PREREG_TAG)
    if not commit:
        raise Refused(f"REFUSED: tag {CFG.PREREG_TAG} is not on origin (not locked); no official stage runs.")
    anchor = REPO / CFG.ANCHOR
    if not anchor.exists() or json.loads(anchor.read_text(encoding="utf-8")).get("commit") != commit:
        raise Refused(f"REFUSED: {CFG.ANCHOR_NAME} missing or not naming the tag's commit {commit}.")
    return commit


def check_stage0_doc(st0, rel, locked_scorer_sha):
    """What Stage 1 accepts as Stage 0: an official file (not a rehearsal) at the official path, written by the locked scorer."""
    if st0.get("rehearsal") is not False:
        raise Refused("REFUSED: the Stage 0 file is a rehearsal or carries no rehearsal flag; Stage 1 reads the official Stage 0 only.")
    if rel != f"{CFG.STAGE0_DIR}/{CFG.STAGE0_NAME}":
        raise Refused(f"REFUSED: the Stage 0 file is at {rel}, not at {CFG.STAGE0_DIR}/{CFG.STAGE0_NAME}.")
    if st0.get("score_v1_34_sha256") != locked_scorer_sha:
        raise Refused("REFUSED: the Stage 0 file was not written by the locked scorer (its recorded SHA-256 differs).")
    return True


def check_stage0_time(st0, stage0_commit_time, first_call):
    """Stage 0's commit precedes t6's first call. The exception is a Stage 0 labelled late whose run reproduced the L3 file bit
    for bit (section 10)."""
    t0, t1 = parse_utc(stage0_commit_time), parse_utc(first_call)
    if t0 < t1:
        return {"on_time": True, "stage0_commit_time": stage0_commit_time, "t6_first_call": first_call}
    if st0.get("late") is True and (st0.get("RP1_L3_file_reproduced") or {}).get("identical") is True:
        return {"on_time": False, "label": CFG.LABEL_STAGE0_LATE, "stage0_commit_time": stage0_commit_time,
                "t6_first_call": first_call}
    raise Refused(f"REFUSED: Stage 0 was committed at {stage0_commit_time}, not before t6's first call at {first_call}, "
                  "and it is not a labelled late Stage 0 that reproduced the L3 file.")


def check_files_at_ref(files, ref, repo=None):
    """Each file equals the git object at `ref` (t6's raw record at its acquisition-locked tag, its coded tables at its scored
    commit), so that a stale or edited copy is refused."""
    repo = Path(repo or REPO).resolve()
    n = 0
    for f in files:
        try:
            rel = Path(f).resolve().relative_to(repo).as_posix()
        except ValueError:
            raise Refused(f"REFUSED: {Path(f).name} is not inside the repository, so it cannot be an object at {ref}.")
        r = subprocess.run(["git", "-C", str(repo), "show", f"{ref}:{rel}"], capture_output=True)
        if r.returncode or sha256_bytes(r.stdout) != sha256_file(f):
            raise Refused(f"REFUSED: {rel} is not the object at {ref}.")
        n += 1
    return n


def check_named_files_at_ref(pairs, ref, repo=None):
    """Each (file, repository path) pair: the file's bytes equal `git show <ref>:<repository path>`. The path is named in the
    config (T6_RAW_PATH, T6_CODED_DIR, the arm's paths), not read off where the file happens to sit, so t6's files need not be
    copied into this study's checkout (S11)."""
    repo = Path(repo or REPO).resolve()
    n = 0
    for f, rel in pairs:
        r = subprocess.run(["git", "-C", str(repo), "show", f"{ref}:{rel}"], capture_output=True)
        if r.returncode or not Path(f).is_file() or sha256_bytes(r.stdout) != sha256_file(f):
            raise Refused(f"REFUSED: {Path(f).name} is not the object {rel} at {ref}.")
        n += 1
    return n


def check_p6_arm(arm_raw, arm_coded, repo=None):
    """S7 / R1: the arm's raw file is the object at its acquisition tag and its coded tables are the objects at its coding tag
    (two tags, as t6's files are read at t6's two tags). Both arguments are needed, or neither is given."""
    if not (arm_raw and arm_coded):
        raise SchemaFailure("SCHEMA FAILURE: the P6 arm needs both its raw records and its coded tables, or neither")
    for tag in (CFG.P6_ARM_TAG, CFG.P6_ARM_CODED_TAG):
        if not S.tag_commit_on_origin(tag):
            raise Refused(f"REFUSED: the P6 arm's tag {tag!r} is not on origin, so its records are not checked.")
    check_named_files_at_ref([(arm_raw, CFG.P6_ARM_RAW_PATH)], CFG.P6_ARM_TAG, repo)
    check_named_files_at_ref([(f, f"{CFG.P6_ARM_CODED_DIR}/{f.name}") for f in sorted(Path(arm_coded).glob("*.csv"))],
                             CFG.P6_ARM_CODED_TAG, repo)


def read_start_check(ref=None, repo=None):
    """t6's start-of-collection check (t6 r5 section 1.2 item 6) as the git object at `ref` (its acquisition-locked tag; which t6 ref
    holds it is a lock-day confirmation). Returns the parsed JSON or None when absent."""
    ref = ref or CFG.T6_ACQ_TAG
    repo = Path(repo or REPO)
    r = subprocess.run(["git", "-C", str(repo), "show", f"{ref}:{CFG.T6_START_CHECK_PATH}"], capture_output=True)
    if r.returncode:
        return None
    try:
        return json.loads(r.stdout.decode("utf-8"))
    except ValueError:
        return None


def read_start_check_at_tags(repo=None):
    """R2: t6's start-of-collection check, read at t6's acquisition-locked tag or, if it is not there, at t6's scored tag. Returns
    (document, the tag it was read at). A check missing at both tags is an input to correct and refuses, naming the file."""
    for ref in (CFG.T6_ACQ_TAG, CFG.T6_SCORED_TAG):
        if ref:
            doc = read_start_check(ref, repo)
            if doc is not None:
                return doc, ref
    raise Refused(f"REFUSED: t6's start-of-collection check ({CFG.T6_START_CHECK_PATH}) is missing at t6's acquisition-locked tag "
                  f"({CFG.T6_ACQ_TAG}) and at its scored tag ({CFG.T6_SCORED_TAG}): an input to correct.")


def lock_reading(check_doc, first_call, anchor_utc, tag=None):
    """Section 10. The anchor must precede t6's first call. The start-of-collection check decides on the tag: the last entry
    written before the first call whose origin check succeeded lists the tag, or the lock slipped. A failed origin check
    counts for neither; with no entry that counts, the anchor's own check of the tag on origin stands.
    Returns "in time" or "slip"."""
    tag = tag or CFG.PREREG_TAG
    t1 = parse_utc(first_call)
    if not anchor_utc or parse_utc(anchor_utc) >= t1:
        return "slip"
    ok = [c for c in ((check_doc or {}).get("checks") or [])
          if c.get("origin_check_ok") is True and c.get("utc") and parse_utc(c["utc"]) < t1]
    return "slip" if ok and tag not in (ok[-1].get("tags_found") or []) else "in time"


def anchor_recorded_utc():
    """The anchor file's recorded_utc (None when the anchor is missing or carries none)."""
    p = REPO / CFG.ANCHOR
    if not p.exists():
        return None
    return json.loads(p.read_text(encoding="utf-8")).get("recorded_utc")


def first_call_of(raw_path):
    """t6's first call: the earliest started_utc in t6's raw file."""
    recs = A.read_jsonl(raw_path)
    return min(r["started_utc"] for r in recs if r.get("started_utc"))


def guard_t6_pins(t6_tag):
    """t6's two tag names are pinned in the config, the named acquisition tag is the pinned one, and both tags are on origin
    (B3, section 10). The lock reading (R2) follows in Stage 1, once t6's first call is known."""
    if not CFG.T6_ACQ_TAG or not CFG.T6_SCORED_TAG:
        raise Refused("REFUSED: t6's acquisition-locked tag and scored tag are not pinned in the config (a lock-day item).")
    if t6_tag != CFG.T6_ACQ_TAG or not S.tag_commit_on_origin(t6_tag):
        raise Refused(f"REFUSED: t6's tag {t6_tag!r} is not the pinned {CFG.T6_ACQ_TAG!r} on origin (t6 not acquisition-locked).")
    if not S.tag_commit_on_origin(CFG.T6_SCORED_TAG):
        raise Refused(f"REFUSED: t6's scored tag {CFG.T6_SCORED_TAG!r} is not on origin (t6 not scored), so its coded tables cannot be read.")
    return True


def guard_stage1(stage0_file, stage0_commit, t6_tag, out_dir):
    """Stage 1 refuses before the lock; unless t6's pinned acquisition-locked tag is the one named and is on origin, and t6's pinned
    scored tag is on origin; unless Stage 0
    is the official file at the official path, written by the locked scorer, committed after the lock commit at a commit that is
    on origin with its recorded SHA-256; and if its output folder is not empty. Returns the lock commit and Stage 0's commit time."""
    commit = guard_lock()
    guard_t6_pins(t6_tag)
    rel = Path(stage0_file).resolve().relative_to(REPO).as_posix()
    st0 = json.loads(Path(stage0_file).read_text(encoding="utf-8"))
    locked = git("show", f"{commit}:{CFG.SCRIPTS_DIR}/score_v1_34.py")
    check_stage0_doc(st0, rel, sha256_bytes(locked) if locked else None)
    rec = (REPO / (rel + ".sha256")).read_text(encoding="utf-8").split()[0] if (REPO / (rel + ".sha256")).exists() else None
    blob = git("show", f"{stage0_commit}:{rel}") if stage0_commit else None
    if rec is None or blob is None or sha256_bytes(blob) != rec or sha256_file(stage0_file) != rec:
        raise Refused("REFUSED: Stage 0's output is not committed at the named commit with the recorded SHA-256.")
    if subprocess.run(["git", "merge-base", "--is-ancestor", commit, stage0_commit], cwd=str(REPO)).returncode:
        raise Refused("REFUSED: Stage 0's commit does not come after the lock commit.")
    head = subprocess.run(["git", "ls-remote", "origin", f"refs/heads/{CFG.BRANCH}"], cwd=str(REPO), capture_output=True)
    h = head.stdout.decode().split("\t")[0].strip() if head.returncode == 0 else ""
    if not h or subprocess.run(["git", "merge-base", "--is-ancestor", stage0_commit, h], cwd=str(REPO)).returncode:
        raise Refused("REFUSED: Stage 0's output is not on origin (its commit is not an ancestor of origin's branch head).")
    out = Path(out_dir)
    if out.exists() and any(out.iterdir()):
        raise Refused(f"REFUSED: {out} is not empty (Stage 1 runs once).")
    tm = (git("show", "-s", "--format=%cI", stage0_commit) or b"").decode().strip()
    return commit, tm


# =========================================================================== Stage 0: t5 values on the archived data (section 10)
def median_started(recs):
    """The median started_utc of the answered S1 category calls (section 4.3: the t5 to t6 interval), as an ISO time."""
    ts = sorted(parse_utc(r["started_utc"]) for r in recs if r.get("started_utc"))
    if not ts:
        return None
    n = len(ts)
    mid = ts[n // 2] if n % 2 else ts[n // 2 - 1] + (ts[n // 2] - ts[n // 2 - 1]) / 2
    return mid.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def wave_bundle(w, counts):
    """A frozen earlier wave as Stage 1 reads it: models, providers, per-model counts of the cited field, served IDs and the
    median call time."""
    return {"models": w["kept"], "providers": {m: w["providers"][m] for m in w["kept"]},
            "counts": dict({"cite": counts_to_json(counts["cite"])},
                           **({"src": counts_to_json(counts["src"])} if "src" in counts else {})),
            "served_ids": w["served"], "answered": w["answered"],
            "dropped": w["dropped"], "median_s1_call_utc": median_started(w["cat"])}


def t5_values(records, coded_b, units, classes, coded_b_sq=None):
    """The frozen t5 quantities: per-model counts for each evidence field and the pooled G* maps on the kept panel."""
    w = load_answers(records, coded_b, units, classes, coded_b_sq)
    counts = {fld: unit_counts(ans, units) for fld, ans in w["sets"].items()}
    g = {fld: g_from_counts(c, w["kept"], units) for fld, c in counts.items()}
    return w, counts, g


def t5_bundle(w, counts):
    """What Stage 1 reads of Stage 0 (the same shape as a Stage 0 file, counts with unit keys as 'sub|id')."""
    return {"models": w["kept"], "providers": {m: w["providers"][m] for m in w["kept"]},
            "counts": {fld: counts_to_json(c) for fld, c in counts.items()}}


def unit_rows(units, answers, models, P, Cm):
    """The per-unit table (section 9.1): for each of the 112 units G*_cite, c_b (answers with a resolved source naming the unit),
    o_b (those on the unit's own site, empty without a D_b), the rated flag and the comparators P and C* in S0 and S1, as the
    scorer computed them. Reads the maps already computed; no statistic is added."""
    counts = unit_counts(answers, units)
    g = g_from_counts(counts, models, units)
    rows = []
    for k, u in units.items():
        c = sum(counts[m][k][1] for m in models if m in counts and k in counts[m])
        o = [counts[m][k][0] for m in models if m in counts and k in counts[m]]
        o_b = None if u["status"] != "RESOLVED" else sum((x or 0) for x in o)
        rows.append({"substrate": k[0], "unit": key_str(k), "G_star_cite": g[k], "c_b": c, "o_b": o_b, "rated": int(_f(g[k])),
                     "P_S0": (P.get("S0") or {}).get(k), "P_S1": (P.get("S1") or {}).get(k),
                     "Cstar_S0": (Cm.get("S0") or {}).get(k), "Cstar_S1": (Cm.get("S1") or {}).get(k)})
    return rows


def write_unit_rows(path, rows):
    import csv
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh, lineterminator="\n")
        wr.writerow(CFG.UNIT_TABLE_COLUMNS)
        for r in rows:
            wr.writerow(["" if r[c] is None else (repr(float(r[c])) if isinstance(r[c], float) else r[c])
                         for c in CFG.UNIT_TABLE_COLUMNS])
    return Path(path)


def build_stage0(raw, coded_dir, brand_table, units, classes, coded_dir_sq=None, label=None, t4_raw=None, t4_coded=None):
    """G*_cite at t5 on the Anthropic and OpenAI answers: per-unit, per-model counts for the four evidence fields, the two-provider
    panel, MQ records and the comparators P and C* (as t5's archive gives them, for the cross-check against L3)."""
    records = A.read_jsonl(raw)
    coded_a, coded_b = S.read_coded(coded_dir)
    coded_b_sq = S.read_coded(coded_dir_sq)[1] if coded_dir_sq else None
    w, counts, g = t5_values(records, coded_b, units, classes, coded_b_sq)
    kept = w["kept"]
    btab = A.read_csv(brand_table)
    panel_all = comparator_panel(records)
    P, Cm, excluded = comparators(records, coded_a, coded_b, btab, units, panel_all)
    gc = g["cite"]
    mq5 = A.mq5_degenerate(gc)
    t4 = None
    if t4_raw:
        w4, counts4, _ = t5_values(A.read_jsonl(t4_raw), S.read_coded(t4_coded)[1], units, classes, None)
        t4 = wave_bundle(w4, counts4)
    return {"phase": CFG.PHASE_ID, "stage": 0, "label": label, "rehearsal": label is not None,
            "late": False, "t4": t4, "median_s1_call_utc": median_started(w["cat"]),
            "scorer_sha256": sha256_file(S.__file__), "v113_scorer_sha256": sha256_file(A.__file__),
            "score_v1_34_sha256": sha256_file(__file__),
            "inputs_sha256": {"raw": sha256_file(raw), "brand_table": sha256_file(brand_table),
                              "coded": {p.name: sha256_file(p) for p in sorted(Path(coded_dir).glob("*.csv"))},
                              "coded_sq": ({p.name: sha256_file(p) for p in sorted(Path(coded_dir_sq).glob("*.csv"))}
                                           if coded_dir_sq else None)},
            "models": kept, "providers": {m: w["providers"][m] for m in kept}, "dropped": w["dropped"],
            "answered": w["answered"], "comparator_panel": list(panel_all),
            "MQ2_on_sources": {m: {k: v[k] for k in ("answers", "with_source", "share")} for m, v in w["mq2"].items()},
            "MQ_C_on_citations": {m: {k: v[k] for k in ("answers", "with_source", "share")} for m, v in w["mqc"].items()},
            "served_ids": w["served"],
            "rated": {fld: sum(_f(v) for v in gm.values()) for fld, gm in g.items()},
            "MQ5_cite": mq5,
            "g_star_cite": {key_str(k): r4(v) if v is not None else None for k, v in gc.items()},
            "counts": {fld: counts_to_json(c) for fld, c in counts.items()},
            "_runtime": {"w": w, "P": P, "C": Cm, "g": g}}


def crosscheck_l3(doc, units, l3):
    """Stage 0's frozen values against the L3 file's aggregates and HG1/HG2-type legs (same seeds, same functions)."""
    rt = doc["_runtime"]
    gc, P, Cm = rt["g"]["cite"], rt["P"], rt["C"]
    mq5 = A.mq5_degenerate(gc)
    t5 = l3["t5"]
    out = {"rated_equal": doc["rated"]["cite"] == t5["rated_G_star_cite"],
           "MQ2_equal": all(doc["MQ2_on_sources"][m]["with_source"] == t5["MQ2_on_sources"][m]["with_source"]
                            for m in doc["models"]),
           "MQ_C_equal": all(doc["MQ_C_on_citations"][m]["with_source"] == t5["MQ_C_on_citations"][m]["with_source"]
                             for m in doc["models"]),
           "MQ5_equal": mq5["zero_share"] == t5["MQ5_cite"]["zero_share"]}
    for name, comp in (("HG1_like", P), ("HG2_like", Cm)):
        seed = CFG.SEEDS["HG1" if name == "HG1_like" else "HG2"]
        t = S.sep_test(gc, comp, seed, CFG.N_PERM, A.N_BOOT, True, (), mq5["failed"])
        mine = [(x["n"], r4(x["rho_w"]), r4(x["p"])) for x in t["legs"]]
        ref = [(x["n"], x["rho_w"], x["p"]) for x in t5[name]["legs"]]
        out[name] = {"verdict_equal": t["verdict"] == t5[name]["verdict"], "legs_equal": mine == ref}
    out["all_equal"] = all(v is True or (isinstance(v, dict) and all(v.values())) for v in out.values())
    return out


def run_l3_reproduction(v42, v45, v112):
    """RP1: re-run the L3 script on the archived waves and compare its output with the committed L3 file byte for byte."""
    spec = importlib.util.spec_from_file_location("l3_v1_34", REPO / CFG.L3_SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    with tempfile.TemporaryDirectory(prefix="v134_l3_") as d:
        outp = Path(d) / "l3.json"
        import contextlib
        import io
        with contextlib.redirect_stdout(io.StringIO()):
            mod.main(["--v42", str(v42), "--v45", str(v45), "--v112", str(v112), "--out", str(outp)])
        mine, committed = outp.read_bytes(), (REPO / CFG.L3_OUT).read_bytes()
    return {"identical": mine == committed, "sha256_rerun": sha256_bytes(mine), "sha256_committed": sha256_bytes(committed)}


def strip_runtime(doc):
    return {k: v for k, v in doc.items() if k != "_runtime"}


def write_json(path, doc):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(S._jsonable(doc), indent=1, sort_keys=True) + "\n", encoding="utf-8")


def check_frozen(raw, coded_dir, coded_dir_sq=None, t4_raw=None, t4_coded=None):
    """The archived t5 (and t4) files equal the git objects at their frozen refs (so a stale or edited copy is refused)."""
    pairs = [(raw, "osf/v45/data/t5_raw.jsonl")]
    pairs += [(Path(coded_dir) / n, f"osf/v45/data/coded/{n}") for n in sorted(os.listdir(coded_dir)) if n.endswith(".csv")]
    if coded_dir_sq:
        pairs += [(Path(coded_dir_sq) / n, f"osf/v45/sensitivity/out/coded_t5/{n}") for n in sorted(os.listdir(coded_dir_sq))
                  if n.endswith(".csv")]
    if t4_raw:
        pairs += [(t4_raw, "osf/v42/data/t4_raw.jsonl")]
    if t4_coded:
        pairs += [(Path(t4_coded) / n, f"osf/v42/data/coded/{n}") for n in sorted(os.listdir(t4_coded)) if n.endswith(".csv")]
    want = {path: ref for ref, path in CFG.FROZEN_INPUTS + CFG.FROZEN_INPUTS_T4}
    checked = 0
    for f, path in pairs:
        ref = want.get(path)
        blob = git("show", f"{ref}:{path}") if ref else None
        if blob is None or sha256_bytes(blob) != sha256_file(f):
            raise Refused(f"REFUSED: {Path(f).name} is not the frozen archive object ({ref}:{path})")
        checked += 1
    return checked


def run_stage0(a):
    units, classes = A.load_brand_domains(), A.load_classes()
    n_frozen = check_frozen(a.t5_raw, a.t5_coded, a.t5_coded_sq, a.t4_raw, a.t4_coded)
    rehearsal, late = bool(a.rehearsal), bool(a.late)
    if rehearsal and late:
        raise Refused("REFUSED: a rehearsal is never late.")
    if not (a.t4_raw and a.t4_coded):
        raise Refused("REFUSED: Stage 0 freezes the t4 values too (--t4-raw and --t4-coded).")
    if late:
        if not (a.v42 and a.v45 and a.v112):
            raise Refused("REFUSED: a late Stage 0 must reproduce the L3 file, so --v42, --v45 and --v112 are required.")
    else:
        guard_stage0_clock(late=False) if not rehearsal else None
        guard_no_t6(strict=not rehearsal)
    if not rehearsal:
        guard_lock()
    out_dir = Path(a.out or (REPO / (CFG.STAGE0_REHEARSAL_DIR if rehearsal else CFG.STAGE0_DIR)))
    if out_dir.exists() and any(out_dir.iterdir()):
        raise Refused(f"REFUSED: {out_dir} is not empty (Stage 0 runs once; a rehearsal needs a fresh folder).")
    label = ("REHEARSAL on the archived t5 wave, run before the lock; not the official Stage 0 (a lock step); "
             "nothing here is a verdict of the study") if rehearsal else (CFG.LABEL_STAGE0_LATE if late else None)
    doc = build_stage0(a.t5_raw, a.t5_coded, a.t5_brand_table, units, classes, a.t5_coded_sq, label, a.t4_raw, a.t4_coded)
    doc["late"] = late
    l3 = json.loads((REPO / CFG.L3_OUT).read_text(encoding="utf-8"))
    doc["frozen_inputs_checked"] = n_frozen
    doc["cross_check_L3"] = crosscheck_l3(doc, units, l3)
    if a.v42 and a.v45 and a.v112:
        doc["RP1_L3_file_reproduced"] = run_l3_reproduction(a.v42, a.v45, a.v112)
    if late and not (doc.get("RP1_L3_file_reproduced") or {}).get("identical"):
        raise Refused("REFUSED: the late Stage 0 did not reproduce the L3 file bit for bit.")
    doc["pins"] = {k: {"blob": v["blob"], "sha256": v.get("sha256")} for k, v in PINS.items()}
    out = out_dir / CFG.STAGE0_NAME
    rt = doc["_runtime"]
    # r3 amendment: the per-unit table is written first, and the JSON records its SHA-256 as units_sha256
    ut = write_unit_rows(out_dir / CFG.STAGE0_UNITS_NAME, unit_rows(units, rt["w"]["sets"]["cite"], rt["w"]["kept"], rt["P"], rt["C"]))
    doc["units_sha256"] = sha256_file(ut)
    write_json(out, strip_runtime(doc))
    (out_dir / CFG.STAGE0_SHA_NAME).write_text(sha256_file(out) + "  " + CFG.STAGE0_NAME + "\n"
                                               + sha256_file(ut) + "  " + CFG.STAGE0_UNITS_NAME + "\n", encoding="utf-8")
    return doc, out


# =========================================================================== Stage 1: t6 (refused until t6 exists and locks)
def read_cov(path, units):
    for p, want in ((path, CFG.V112_TABLE_SHA256), (Path(path).parent / "v112_verdicts.json", CFG.V112_VERDICTS_SHA256)):
        if sha256_file(p) != want:
            raise Refused(f"REFUSED: {Path(p).name} is not the pinned Coverage input (SHA-256 differs)")
    src = A.read_v112_cov(str(path), A.v112_scorer_sha256(CFG.V112_SCORER_COMMIT), CFG.V112_SCORER_COMMIT)
    if sha256_bytes(git("show", f"{CFG.V112_SCORER_COMMIT}:{A.V112_SCORER_REL}") or b"") != CFG.V112_SCORER_SHA256:
        raise Refused("REFUSED: v1.12's scorer at its tag commit differs from the pinned SHA-256")
    return A.ranking_map(src, units), src


def whole_runs(records, models, per_run=CFG.CATEGORY_CALLS_PER_RUN):
    """The S1 category runs that are whole for every kept model: all 30 category calls of the run were sent (a record exists for
    each, answered or not). A run that the P6 arm began and did not finish is not whole (section 11)."""
    recs = [r for r in A.dedupe_calls(split_providers(records)) if r.get("condition") == "S1" and r.get("phase") == "B"]
    return tuple(run for run in A.T4_RUNS
                 if all(sum(1 for r in recs if r["model_requested"] == m and r.get("run") == run) >= per_run for m in models))


def _t6_from(records, coded_a, coded_b, units, classes, sq=None, arm_used=False):
    """t6's bundle: the answers (Anthropic and OpenAI only), and P and C* computed from the coded tables with v0.42's pi_hat and
    phi_panel (S0 on the models with an answered search-off Phase A record, S1 on the Anthropic and OpenAI models)."""
    w = load_answers(records, coded_b, units, classes, sq[1] if sq else None)
    cm = t6_comparator_models(records)
    excluded = excluded_calls(records, set(cm["S0"]) | set(cm["S1"]))
    pc = pc_from_coded(coded_a, coded_b, units, cm, excluded)
    t6 = {"kept": w["kept"], "providers": {m: w["providers"][m] for m in w["kept"]}, "sets": w["sets"], "P": pc["P"], "C": pc["C"],
          "panel_all": sorted(set(cm["S0"]) | set(cm["S1"])), "comparator_models": cm, "w": w, "arm_used": bool(arm_used),
          "whole_runs": whole_runs(records, w["kept"])}
    if len(w["kept"]) >= 2:
        t6["two"] = two_model_pc(coded_a, coded_b, units, w["kept"], excluded)
    if sq:
        cm_sq = t6_comparator_models(records)
        pc_sq = pc_from_coded(sq[0], sq[1], units, cm_sq, excluded)
        t6["sq"] = {"P": pc_sq["P"], "C": pc_sq["C"]}
    return t6


def build_t6(raw, coded_dir, units, classes, coded_dir_sq=None, arm_raw=None, arm_coded=None):
    """t6's inputs, with the P6 arm pooled into the primary when it ran (section 11). Returns (primary, without_the_arm or None).
    The S-Q tables carry no arm rows, so S-Q is not computed when the arm ran."""
    records = A.read_jsonl(raw)
    coded_a, coded_b = S.read_coded(coded_dir)
    check_columns(coded_a, CFG.CODED_A_COLUMNS, "the t6 Phase A coded table")
    check_columns(coded_b, CFG.CODED_B_COLUMNS, "the t6 Phase B coded table")
    check_columns(records, CFG.RAW_COLUMNS, "the t6 raw record")
    sq = S.read_coded(coded_dir_sq) if coded_dir_sq else None
    if bool(arm_raw) != bool(arm_coded):
        raise SchemaFailure("SCHEMA FAILURE: the P6 arm needs both its raw records and its coded tables, or neither")
    if not arm_raw:
        return _t6_from(records, coded_a, coded_b, units, classes, sq), None
    arm_records = [dict(r, _source="P6") for r in A.read_jsonl(arm_raw)]
    _, arm_b = S.read_coded(arm_coded)
    check_columns(arm_b, CFG.CODED_B_COLUMNS, "the P6 arm's coded table")
    primary = _t6_from(records + arm_records, coded_a, coded_b + arm_b, units, classes, None, arm_used=True)
    return primary, _t6_from(records, coded_a, coded_b, units, classes, sq)


def descriptive_retest(wave, t6, units, seed, n_perm, n_boot, field="cite"):
    """The retest of G*_cite (field "cite") or of G* on the retrieved sources (field "src", seed 134007, decision 3) between a frozen
    earlier wave and t6 on the panel of section 3.5: reported, never part of GR."""
    if field not in (wave.get("counts") or {}):
        return {"verdict": U, "reason": "the frozen wave holds no counts for " + ("the retrieved sources" if field == "src" else "the cited set")}
    pl = panel_logic(wave["models"], wave["providers"], t6["kept"], t6["providers"])
    if pl["mode"] == "none" or not pl["m5"] or not pl["m6"]:
        return {"verdict": U, "reason": "no common provider slot"}
    ga = g_from_counts(counts_from_json_if_needed(wave["counts"][field]), pl["m5"], units)
    gb = g_from_counts(unit_counts(t6["sets"][field], units), pl["m6"], units)
    out = dict(S.retest_leg(ga, gb, units, seed, n_perm, n_boot, ()), labels=pl["labels"], panel={"t_early": pl["m5"], "t6": pl["m6"]})
    # r3 amendment: t4's frozen values are already on the two kept models, so with the same two at t6 the retest is like for like
    out["field"] = "G*_cite (citations)" if field == "cite" else "G* (retrieved sources)"
    out["like_for_like_two_model"] = bool(pl["mode"] == "common panel" and not pl["labels"] and len(pl["m6"]) == 2)
    out["description"] = ("like-for-like two-model retest (same two models at t4 and t6); descriptive, no verdict"
                          if out["like_for_like_two_model"] else
                          "descriptive retest on the panel of section 3.5 (not like for like); no verdict")
    return out


def served_check(early_served, t6_served):
    """MQ-S: served model IDs at t6 against the earlier wave's, per model."""
    return {m: {"early": early_served.get(m), "t6": t6_served.get(m), "same": early_served.get(m) == t6_served.get(m)}
            for m in sorted(set(early_served) | set(t6_served))}


def not_run_doc(date):
    return {"phase": CFG.PHASE_ID, "stage": 1, "status": CFG.NOT_RUN, "date": date, "GR": CFG.NOT_RUN,
            "consequence": consequence(CFG.NOT_RUN),
            "note": f"no t6 acquisition-locked tag on origin by {CFG.NEVER_COLLECTED_DATE}: nothing closes (section 6)"}


def run_not_run(a, today=None):
    """Writes the NOT RUN record: only on or after the never-collected date, and only if no t6 acquisition-locked tag exists."""
    today = today or utc_now().strftime("%Y-%m-%d")
    if today < CFG.NEVER_COLLECTED_DATE:
        raise Refused(f"REFUSED: {today} is before {CFG.NEVER_COLLECTED_DATE}; t6 is not yet 'never collected'.")
    tags = [n for n in list_refs() if re.match(CFG.T6_REF_REGEX, n) and CFG.T6_STAGE1_TAG_HINT in n]
    if tags:
        raise Refused(f"REFUSED: a t6 acquisition-locked tag exists on origin ({tags[0]}); this is not NOT RUN.")
    out = Path(a.out or (REPO / CFG.STAGE1_DIR)) / CFG.STAGE1_NAME
    if out.exists():
        raise Refused(f"REFUSED: {out} exists.")
    write_json(out, not_run_doc(today))
    return out


UNDETERMINED_REASONS = {"refused": "REFUSED", "lock-slip": "LOCK SLIP"}


def log_refusal(message, path=None):
    """One line per refused Stage 1, kept outside the stage1 folder (which must stay empty for the run). The UNDETERMINED record
    of section 10 for a refusal is written only when such a line exists."""
    p = Path(path) if path else REPO / CFG.REFUSAL_LOG
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "a", encoding="utf-8") as fh:
        fh.write(f"{now_utc()}\t{str(message).strip()}\n")
    return p


def undetermined_doc(reason, text):
    return {"phase": CFG.PHASE_ID, "stage": 1, "status": UNDETERMINED_REASONS[reason], "GR": U,
            "prereg_tag": CFG.PREREG_TAG, "score_v1_34_sha256": sha256_file(__file__), "reason_text": text,
            "consequence": consequence(U), "date": now_utc(),
            "note": "no per-unit table and no units_sha256: no test was scored (section 10)"}


def run_undetermined(a, start_check=None, log_path=None, first_call=None, anchor_utc=None):
    """`--stage 1 --undetermined refused|lock-slip` (S4): writes stage1/stage1_v1_34.json once, GR UNDETERMINED, status REFUSED or
    LOCK SLIP, the refusal text, prereg_tag and the scorer's SHA-256, no table. 'refused' needs a logged Stage 1 refusal;
    'lock-slip' needs the lock reading of section 10 to be a slip (t6's raw file via --t6-raw, t6's start-of-collection check and the
    anchor's time)."""
    reason = a.undetermined
    if reason not in UNDETERMINED_REASONS:
        raise Refused("REFUSED: --undetermined takes refused or lock-slip.")
    out = Path(a.out or (REPO / CFG.STAGE1_DIR)) / CFG.STAGE1_NAME
    if out.exists():
        raise Refused(f"REFUSED: {out} exists.")
    lp = Path(log_path) if log_path else REPO / CFG.REFUSAL_LOG
    lines = [ln for ln in (lp.read_text(encoding="utf-8").splitlines() if lp.exists() else []) if ln.strip()]
    if reason == "refused":
        if not lines:
            raise Refused("REFUSED: no logged Stage 1 refusal supports an UNDETERMINED record.")
        text = lines[-1].split("\t", 1)[-1]
    else:
        if first_call is None:
            raw = getattr(a, "t6_raw", None)
            if not raw or not Path(raw).is_file():
                raise Refused("REFUSED: --undetermined lock-slip needs --t6-raw, t6's raw file.")
            check_named_files_at_ref([(raw, CFG.T6_RAW_PATH)], CFG.T6_ACQ_TAG)
            first_call = first_call_of(raw)
        sc = start_check if start_check is not None else read_start_check_at_tags()[0]
        anchor_utc = anchor_utc if anchor_utc is not None else anchor_recorded_utc()
        if lock_reading(sc, first_call, anchor_utc) != "slip":
            raise Refused("REFUSED: the lock reading of section 10 is in time, so the lock did not slip.")
        text = (f"the lock was not in time: t6's start-of-collection check or the anchor's time shows {CFG.PREREG_TAG} "
                f"was not on origin before t6's first call at {first_call}")
    write_json(out, undetermined_doc(reason, text))
    return out


def run_stage1(a):
    units, classes = A.load_brand_domains(), A.load_classes()
    out_dir = Path(a.out or (REPO / CFG.STAGE1_DIR))
    commit, st0_time = guard_stage1(a.stage0, a.stage0_commit, a.t6_tag, out_dir)
    need = {"--t6-raw": a.t6_raw, "--t6-coded": a.t6_coded, "--cov": a.cov, "--stage0": a.stage0}
    miss = [k for k, v in need.items() if not v or not Path(v).exists()]
    if miss:
        raise SchemaFailure(f"SCHEMA FAILURE: missing input(s) {', '.join(miss)}: not a result")
    coded_files = sorted(Path(a.t6_coded).glob("*.csv"))
    check_named_files_at_ref([(a.t6_raw, CFG.T6_RAW_PATH)], CFG.T6_ACQ_TAG)
    check_named_files_at_ref([(f, f"{CFG.T6_CODED_DIR}/{f.name}") for f in coded_files], CFG.T6_SCORED_TAG)
    if a.p6_arm_raw or a.p6_arm_coded:                    # S7, R1: the arm's raw file at its acquisition tag, its coded tables at its coding tag
        check_p6_arm(a.p6_arm_raw, a.p6_arm_coded)
    st0 = json.loads(Path(a.stage0).read_text(encoding="utf-8"))
    first_call = first_call_of(a.t6_raw)
    check_doc, check_ref = read_start_check_at_tags()     # R2: t6's raw file is verified at its acquisition tag above
    if lock_reading(check_doc, first_call, anchor_recorded_utc()) == "slip":
        raise Refused(f"REFUSED: the lock was not in time (section 10, lock slip): t6's start-of-collection check, read at {check_ref}, "
                      f"or the anchor's time, shows {CFG.PREREG_TAG} was not on origin before t6's first call at {first_call}.")
    timing = check_stage0_time(st0, st0_time, first_call)
    t6, noarm = build_t6(a.t6_raw, a.t6_coded, units, classes, a.t6_coded_sq, a.p6_arm_raw, a.p6_arm_coded)
    g_cite, _ = S.gstar(t6["sets"]["cite"], units, CFG.FLOOR_C, "g")
    guard_counts = schema_guard(units, g_cite, t6["P"], t6["C"])
    cov, cov_src = read_cov(a.cov, units)
    t5 = {"models": st0["models"], "providers": st0["providers"], "counts": st0["counts"]}
    inp = {"units": units, "t6": t6, "t5": t5, "cov": cov, "t6_noarm": noarm}
    base = evaluate(inp)
    sens = run_sensitivities(inp, base)
    t6_median = median_started(t6["w"]["cat"])
    days = lambda a_, b_: round((parse_utc(b_) - parse_utc(a_)).total_seconds() / 86400.0, 2) if a_ and b_ else None
    doc = {"phase": CFG.PHASE_ID, "stage": 1, "status": "RUN", "prereg_tag": CFG.PREREG_TAG, "GR": base["GR"],
           "labels": base["labels"] + ([CFG.LABEL_STAGE0_LATE] if not timing["on_time"] else []),
           "consequence": consequence(base["GR"]), "results": base, "sensitivities": sens,
           "MQ": mq_block(t6["w"], units, classes, t6["sets"]["cite"]),
           "schema_guard_rated_with_comparator": guard_counts, "stage0_timing": timing,
           "intervals_days": {"t5_to_t6": days(st0.get("median_s1_call_utc"), t6_median),
                              "t4_to_t6": days((st0.get("t4") or {}).get("median_s1_call_utc"), t6_median),
                              "median_t6_s1_call_utc": t6_median},
           "retest_t4_t6_descriptive": (descriptive_retest(st0["t4"], t6, units, CFG.SEED_RETEST_T4T6, CFG.N_PERM,
                                                           CFG.N_BOOT_RETEST) if st0.get("t4") else None),
           "retest_t4_t6_gstar_descriptive": (descriptive_retest(st0["t4"], t6, units, CFG.SEED_RETEST_GSTAR_T4T6, CFG.N_PERM,
                                                                 CFG.N_BOOT_RETEST, field="src") if st0.get("t4") else None),
           "served_ids_t6_against_t5": served_check(st0.get("served_ids") or {}, t6["w"]["served"]),
           "seeds": CFG.SEEDS, "draws": {"permutation": CFG.N_PERM, "bootstrap_sep": CFG.N_BOOT_SEP,
                                         "bootstrap_retest": CFG.N_BOOT_RETEST},
           "coverage_input": {k: cov_src[k] for k in ("sha256", "verdicts_sha256", "rated_units", "column")},
           "lock_reading": {"result": "in time", "start_check_read_at": check_ref},
           "stage0_sha256": sha256_file(a.stage0), "scorer_sha256": sha256_file(S.__file__),
           "score_v1_34_sha256": sha256_file(__file__), "t6_inputs_sha256": {"raw": sha256_file(a.t6_raw)}}
    ut = write_unit_rows(out_dir / CFG.STAGE1_UNITS_NAME, unit_rows(units, t6["sets"]["cite"], t6["kept"], t6["P"], t6["C"]))
    doc["units_sha256"] = sha256_file(ut)
    write_json(out_dir / CFG.STAGE1_NAME, doc)
    return doc


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--check-pins", action="store_true")
    ap.add_argument("--stage", type=int, choices=(0, 1))
    ap.add_argument("--rehearsal", action="store_true")
    ap.add_argument("--out")
    ap.add_argument("--t5-raw")
    ap.add_argument("--t5-coded")
    ap.add_argument("--t5-coded-sq")
    ap.add_argument("--t5-brand-table")
    ap.add_argument("--v42", default=os.environ.get(CFG.ENV_V42))
    ap.add_argument("--v45", default=os.environ.get(CFG.ENV_V45))
    ap.add_argument("--v112", default=os.environ.get(CFG.ENV_V112))
    ap.add_argument("--t6-raw")
    ap.add_argument("--t6-coded")
    ap.add_argument("--t6-coded-sq")
    ap.add_argument("--t6-tag")
    ap.add_argument("--p6-arm-raw")
    ap.add_argument("--p6-arm-coded")
    ap.add_argument("--late", action="store_true", help="Stage 0 run after t6's window opened: labelled, must reproduce the L3 file")
    ap.add_argument("--not-run", action="store_true", help="Stage 1: write the NOT RUN record (no t6 tag by the never-collected date)")
    ap.add_argument("--undetermined", choices=sorted(UNDETERMINED_REASONS), help="Stage 1: write the UNDETERMINED record for a refusal or a lock slip (section 10)")
    ap.add_argument("--t4-raw")
    ap.add_argument("--t4-coded")
    ap.add_argument("--stage0")
    ap.add_argument("--stage0-commit")
    ap.add_argument("--cov")
    a = ap.parse_args(argv)
    if a.check_pins:
        print(json.dumps({k: v["match"] for k, v in PINS.items()}, indent=1))
        return 0
    if a.stage == 0:
        doc, out = run_stage0(a)
        print(f"wrote {out} (rated {doc['rated']['cite']}; L3 cross-check all_equal={doc['cross_check_L3']['all_equal']})")
        return 0
    if a.stage == 1 and a.not_run:
        print(f"wrote {run_not_run(a)}")
        return 0
    if a.stage == 1 and a.undetermined:
        print(f"wrote {run_undetermined(a)}")
        return 0
    if a.stage == 1:
        try:
            doc = run_stage1(a)
        except Refused as e:
            log_refusal(e.code if isinstance(e.code, str) else str(e))
            raise
        print(f"GR = {doc['GR']}")
        return 0
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
