#!/usr/bin/env python3
"""score_v1_34.py -- AIAS(TM) v1.34 Grounding redesign scorer (pre-registration r2 DRAFT, 2026-12-12). No model is called.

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
The P6 contingent arm is NOT coded here (it can only be written once t6 locks): p6_arm_v1_34.py refuses to run.

Usage
  python3 score_v1_34.py --check-pins
  python3 score_v1_34.py --stage 0 --rehearsal --t5-raw F --t5-coded DIR --t5-brand-table F [--t5-coded-sq DIR]
                         [--v42 DIR --v45 DIR --v112 DIR]   (the three folders reproduce the L3 file, gate RP1)
  python3 score_v1_34.py --stage 1 --t6-raw F --t6-coded DIR --t6-brand-table F --stage0 F --stage0-commit SHA --cov F ...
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
    where the URL list is empty, and cited with the S-Q names), MQ2 on sources, MQ-C on citations and the per-model counts."""
    recs_two = A.dedupe_calls(split_providers(records))
    providers = {r["model_requested"]: r["provider"] for r in recs_two}
    panel = tuple(sorted({r["model_requested"] for r in recs_two if r.get("condition") == "S1" and r.get("phase") == "B"
                          and A.is_answered(r)}))
    per_provider = collections.Counter(providers[m] for m in panel)
    if any(n > 1 for n in per_provider.values()):
        raise Refused(f"REFUSED: more than one model for a provider slot among the S1 records: {panel}")
    named = A.named_index(coded_b, units)
    cat = A.select_calls(recs_two, panel, "S1", "B")
    for r in [r for r in recs_two if r.get("condition") == "S1" and A.is_answered(r)]:       # MQ1: every record parses
        A.answer_sources(r, classes, set(), A.PRIMARY_FIELD)
        A.answer_sources(r, classes, set(), A.CITED_FIELD)
    answered = {m: sum(r["model_requested"] == m for r in cat) for m in panel}
    dropped = [m for m in panel if answered[m] < CFG.ANSWERED_MIN * CFG.S1_CALLS_PER_MODEL]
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


def two_model_pc(coded_a, coded_b, units, models, excluded):
    """S-TwoModelPC: P and C* on the same two models as G*_cite. v0.42's own pi_hat and phi_panel on `models` (loaded with
    v0.45, bytes pinned); v1.13's constants rescaled to M = len(models): C_P / M and phi_max = F M / (M - 1) with F = 6."""
    SC = S.load_v045()
    S42 = SC.S
    coded_a = [dict(r, run=int(r["run"])) for r in coded_a]          # v0.42's Data keys runs as integers; the csv rows hold text
    coded_b = [dict(r, run=int(r["run"])) for r in coded_b]
    byc = A._by_coder(units)
    brands = [(A.CODER_SUB[u["substrate"]], u["coder_key"]) for u in units.values()]
    Dd = S42.Data(brands, coded_a, coded_b, excluded=frozenset(excluded))
    Mm = len(models)
    if Mm < 2:
        return None
    phi_max = CFG.TWO_MODEL_FRAMES * Mm / (Mm - 1)
    P, Cm = {}, {}
    for cond in ("S0", "S1"):
        pi = S42.pi_hat(Dd, list(models), cond)
        ph = S42.phi_panel(Dd, list(models), cond)
        rec = {}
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
        ment = {}
        for r in coded_b:
            if r["condition"] != cond or r["model"] not in models or r["call_id"] in excluded:
                continue
            k = byc.get((r["substrate"], r["brand"]))
            if k is not None and int(r["run"]) in A.T4_RUNS:
                ment[k] = ment.get(k, 0) + int(r["mentioned"])
        P[cond], Cm[cond] = {}, {}
        for k, u in units.items():
            ck = (A.CODER_SUB[u["substrate"]], u["coder_key"])
            p = pi.get(ck)
            P[cond][k] = (100.0 * (rec[k][0] / rec[k][1] + 2.0 * p) / 3.0) if (k in rec and rec[k][1] and p is not None
                                                                              and _f(p)) else None
            phi, part, _ = ph[ck]
            phi_v = 0.0 if part == "saturated" else (phi if part == "defined" and phi is not None else None)
            Cm[cond][k] = (100.0 * (1.0 - phi_v / phi_max)
                           if phi_v is not None and ment.get(k, 0) >= A.C_STAR_MIN_MENTIONS else None)
    # C_P / M above uses the recognised share over the coded S0 Phase A rows of `models` (M models), as v1.13's C_P / 3 does
    return {"P": P, "C": Cm, "models": list(models), "phi_max": phi_max, "label": CFG.LABEL_REDUCED_PANEL}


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
    if panel_all6 and len(panel_all6) != 3:
        labels.append(CFG.LABEL_REDUCED_PANEL)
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
    SC = S.load_v045()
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
           cov: {unit: Cov*} or None, arm: [answers] or None}.
    opts: field ('cite' | 'src' | 'text' | 'cite_sq'), floor, denominator, centred, exclude, comp ('two' | 'sq'), arm."""
    o = opts or {}
    units, t6, t5 = inp["units"], inp["t6"], inp["t5"]
    field, floor, den = o.get("field", "cite"), o.get("floor", CFG.FLOOR_C), o.get("denominator", "g")
    centred, ex = o.get("centred", True), tuple(o.get("exclude", ()))
    kept = list(t6["kept"])
    res = {"options": {k: (len(v) if k == "exclude" else v) for k, v in o.items()}}
    pl = panel_logic(t5["models"], t5["providers"], kept, t6["providers"], t6.get("panel_all", ()))
    if o.get("slot_retest") and pl["mode"] == "common panel":      # S-ModelChanged: each wave's whole kept panel, no restriction
        provs6 = {t6["providers"][m] for m in kept}
        pl = dict(pl, mode="provider-slot retest", m5=[m for m in t5["models"] if t5["providers"][m] in provs6], m6=kept)
    res["panel"] = {"t5": t5["models"], "t6": kept, "mode": pl["mode"], "hg3_t5_models": pl["m5"],
                    "hg3_t6_models": pl["m6"]}
    res["labels"] = list(pl["labels"]) + ([CFG.LABEL_P6] if o.get("arm") else [])
    if pl["mode"] == "none":
        res["verdicts"] = {h: U for h in ("HG1", "HG2", "HG3", "HG3b", "HG4")}
        res["GR"] = gate(U, U, U, U, U, no_panel=True)
        res["note"] = "both provider slots empty: every test UNDETERMINED"
        return res
    if "g_map" in t6 and not o.get("arm") and field == "cite":
        g6 = t6["g_map"]
        ans = None
    else:
        ans = list(t6["sets"][field]) + (list(inp.get("arm") or []) if o.get("arm") else [])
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
        runs = A.per_run_maps(ans, units, (1, 2, 3), CFG.FLOOR_RUN)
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
            "S-Text": {"field": "text"},
            "S-ModelChanged": {"slot_retest": True}}
    if t6.get("two"):
        spec["S-TwoModelPC"] = {"comp": "two"}
    if t6["sets"].get("cite_sq") is not None and t6.get("sq") and (t5.get("counts") or {}).get("cite_sq") is not None:
        spec["S-Q"] = {"field": "cite_sq", "comp": "sq"}
    if inp.get("arm"):
        spec["S-P6arm"] = {"arm": True}
    return spec


def run_sensitivities(inp, base, n_perm=CFG.N_PERM):
    """Each sensitivity re-computes the verdict-bearing tests with no bootstrap; S-LOCO leaves each category out for HG1 and
    HG2. A sensitivity whose input is not supplied is listed as not available. No sensitivity changes GR."""
    out = {}
    spec = sensitivity_specs(inp)
    for name, o in spec.items():
        o = dict(o)
        if o.pop("slot_retest", False):
            r = evaluate(inp, n_perm, 0, CFG.N_BOOT_RETEST, {"slot_retest": True}, with_hg3b=False, with_hg4=False, brief=True)
            out[name] = dict(r, note="HG3 as the provider-slot retest (each wave's whole kept panel pooled)")
            continue
        r = evaluate(inp, n_perm, 0, CFG.N_BOOT_RETEST, o, with_hg3b=name in ("S-P6arm", "S-Uncentred"),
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
                 "S-Text", "S-P6arm", "S-ModelChanged", "S-Q")
    out["_not_available"] = [n for n in all_names if n not in out]
    changes = {}
    for name, s in out.items():
        if name.startswith("_"):
            continue
        rows = s.items() if name == "S-LOCO" else [(None, s.get("verdicts"))]
        for sub, vv in rows:
            for h, x in (vv or {}).items():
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


def t6_hits(roots=None, ref_names=None, strict=True):
    """Evidence that a t6 record exists: a raw file under t6's data folders (this tree, or a sibling worktree) or a t6 ref."""
    import fnmatch  # noqa: F401
    roots = [Path(r) for r in (roots if roots is not None else [REPO])]
    hits = []
    for rt in roots:
        for pat in CFG.T6_RAW_GLOBS:
            hits += [str(p) for p in rt.glob(pat)]
    if roots == [REPO]:
        for pat in CFG.T6_RAW_GLOBS:
            hits += [str(p) for p in REPO.parent.glob(f"*/{pat}")]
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


def guard_lock():
    commit = S.tag_commit_on_origin(CFG.PREREG_TAG)
    if not commit:
        raise Refused(f"REFUSED: tag {CFG.PREREG_TAG} is not on origin (not locked); no official stage runs.")
    anchor = REPO / CFG.ANCHOR
    if not anchor.exists() or json.loads(anchor.read_text(encoding="utf-8")).get("commit") != commit:
        raise Refused(f"REFUSED: {CFG.ANCHOR_NAME} missing or not naming the tag's commit {commit}.")
    return commit


def guard_stage1(stage0_file, stage0_commit, t6_tag, out_dir):
    """Stage 1 refuses before the lock, before t6 is acquisition-locked on origin, before Stage 0's output is on origin with its
    SHA-256 and if its output folder is not empty. All checked before any t6 file is opened."""
    commit = guard_lock()
    if not t6_tag or not S.tag_commit_on_origin(t6_tag):
        raise Refused(f"REFUSED: t6's tag {t6_tag!r} is not on origin (t6 not acquisition-locked).")
    rel = Path(stage0_file).resolve().relative_to(REPO).as_posix()
    rec = (REPO / (rel + ".sha256")).read_text(encoding="utf-8").split()[0] if (REPO / (rel + ".sha256")).exists() else None
    blob = git("show", f"{stage0_commit}:{rel}") if stage0_commit else None
    if rec is None or blob is None or sha256_bytes(blob) != rec or sha256_file(stage0_file) != rec:
        raise Refused("REFUSED: Stage 0's output is not committed at the named commit with the recorded SHA-256.")
    head = subprocess.run(["git", "ls-remote", "origin", f"refs/heads/{CFG.BRANCH}"], cwd=str(REPO), capture_output=True)
    h = head.stdout.decode().split("\t")[0].strip() if head.returncode == 0 else ""
    if not h or subprocess.run(["git", "merge-base", "--is-ancestor", stage0_commit, h], cwd=str(REPO)).returncode:
        raise Refused("REFUSED: Stage 0's output is not on origin (its commit is not an ancestor of origin's branch head).")
    out = Path(out_dir)
    if out.exists() and any(out.iterdir()):
        raise Refused(f"REFUSED: {out} is not empty (Stage 1 runs once).")
    return commit


# =========================================================================== Stage 0: t5 values on the archived data (section 10)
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


def t6_bundle(records, coded_b, units, classes, P, Cm, panel_all=None, coded_b_sq=None, extra=None):
    """t6's inputs to evaluate(): the loaded answers (Anthropic and OpenAI only) and the comparators as given."""
    w = load_answers(records, coded_b, units, classes, coded_b_sq)
    t6 = {"kept": w["kept"], "providers": {m: w["providers"][m] for m in w["kept"]}, "sets": w["sets"], "P": P, "C": Cm,
          "panel_all": list(panel_all if panel_all is not None else comparator_panel(records)), "w": w}
    t6.update(extra or {})
    return t6


def build_stage0(raw, coded_dir, brand_table, units, classes, coded_dir_sq=None, label=None):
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
    return {"phase": CFG.PHASE_ID, "stage": 0, "label": label, "rehearsal": label is not None,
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


def check_frozen(raw, coded_dir, coded_dir_sq=None):
    """The archived t5 files equal the git objects at their frozen refs (so a stale or edited copy is refused)."""
    pairs = [(raw, "osf/v45/data/t5_raw.jsonl")]
    pairs += [(Path(coded_dir) / n, f"osf/v45/data/coded/{n}") for n in sorted(os.listdir(coded_dir)) if n.endswith(".csv")]
    if coded_dir_sq:
        pairs += [(Path(coded_dir_sq) / n, f"osf/v45/sensitivity/out/coded_t5/{n}") for n in sorted(os.listdir(coded_dir_sq))
                  if n.endswith(".csv")]
    want = {path: ref for ref, path in CFG.FROZEN_INPUTS}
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
    n_frozen = check_frozen(a.t5_raw, a.t5_coded, a.t5_coded_sq)
    rehearsal = bool(a.rehearsal)
    guard_no_t6(strict=not rehearsal)
    if not rehearsal:
        guard_lock()
    out_dir = Path(a.out or (REPO / (CFG.STAGE0_REHEARSAL_DIR if rehearsal else CFG.STAGE0_DIR)))
    if out_dir.exists() and any(out_dir.iterdir()):
        raise Refused(f"REFUSED: {out_dir} is not empty (Stage 0 runs once; a rehearsal needs a fresh folder).")
    label = ("REHEARSAL on the archived t5 wave, run before the lock; not the official Stage 0 (a lock step); "
             "nothing here is a verdict of the study") if rehearsal else None
    doc = build_stage0(a.t5_raw, a.t5_coded, a.t5_brand_table, units, classes, a.t5_coded_sq, label)
    l3 = json.loads((REPO / CFG.L3_OUT).read_text(encoding="utf-8"))
    doc["frozen_inputs_checked"] = n_frozen
    doc["cross_check_L3"] = crosscheck_l3(doc, units, l3)
    if a.v42 and a.v45 and a.v112:
        doc["RP1_L3_file_reproduced"] = run_l3_reproduction(a.v42, a.v45, a.v112)
    doc["pins"] = {k: {"blob": v["blob"], "sha256": v.get("sha256")} for k, v in PINS.items()}
    out = out_dir / CFG.STAGE0_NAME
    write_json(out, strip_runtime(doc))
    (out_dir / CFG.STAGE0_SHA_NAME).write_text(sha256_file(out) + "  " + CFG.STAGE0_NAME + "\n", encoding="utf-8")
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


def build_t6(raw, coded_dir, brand_table, units, classes, coded_dir_sq=None, brand_table_sq=None, arm_raw=None):
    records = A.read_jsonl(raw)
    coded_a, coded_b = S.read_coded(coded_dir)
    coded_b_sq = S.read_coded(coded_dir_sq)[1] if coded_dir_sq else None
    w = load_answers(records, coded_b, units, classes, coded_b_sq)
    panel_all = comparator_panel(records)
    btab = A.read_csv(brand_table)
    P, Cm, excluded = comparators(records, coded_a, coded_b, btab, units, panel_all)
    t6 = {"kept": w["kept"], "providers": {m: w["providers"][m] for m in w["kept"]}, "sets": w["sets"], "P": P, "C": Cm,
          "panel_all": list(panel_all), "w": w}
    if len(w["kept"]) >= 2:
        t6["two"] = two_model_pc(coded_a, coded_b, units, w["kept"], excluded)
    if coded_dir_sq and brand_table_sq:
        a_sq, b_sq = S.read_coded(coded_dir_sq)
        Psq, Csq, _ = comparators(records, a_sq, b_sq, A.read_csv(brand_table_sq), units, panel_all)
        t6["sq"] = {"P": Psq, "C": Csq}
    arm = None
    if arm_raw:
        arm = load_arm_answers(A.read_jsonl(arm_raw), coded_b, units, classes, w["kept"])
    return t6, arm


def load_arm_answers(records, coded_b, units, classes, kept):
    """The P6 arm's search-on answers (Anthropic and OpenAI only), scored as t6's own: cited field, same naming, same panel."""
    recs = A.dedupe_calls(split_providers(records))
    cat = A.select_calls(recs, tuple(kept), "S1", "B")
    named = A.named_index(coded_b, units)
    out = A.build_answers(cat, named, units, classes, A.CITED_FIELD)
    for a in out:
        a["source"] = "P6"
    return out


def not_run_doc(date):
    return {"phase": CFG.PHASE_ID, "stage": 1, "status": CFG.NOT_RUN, "date": date, "GR": CFG.NOT_RUN,
            "consequence": consequence(CFG.NOT_RUN), "note": "t6 was never collected: nothing closes (section 6)"}


def run_stage1(a):
    units, classes = A.load_brand_domains(), A.load_classes()
    out_dir = Path(a.out or (REPO / CFG.STAGE1_DIR))
    guard_stage1(a.stage0, a.stage0_commit, a.t6_tag, out_dir)
    st0 = json.loads(Path(a.stage0).read_text(encoding="utf-8"))
    t6, arm = build_t6(a.t6_raw, a.t6_coded, a.t6_brand_table, units, classes, a.t6_coded_sq, a.t6_brand_table_sq, a.p6_arm_raw)
    cov, cov_src = read_cov(a.cov, units)
    t5 = {"models": st0["models"], "providers": st0["providers"], "counts": st0["counts"]}
    inp = {"units": units, "t6": t6, "t5": t5, "cov": cov, "arm": arm}
    base = evaluate(inp)
    sens = run_sensitivities(inp, base)
    doc = {"phase": CFG.PHASE_ID, "stage": 1, "status": "RUN", "prereg_tag": CFG.PREREG_TAG, "GR": base["GR"],
           "labels": base["labels"], "consequence": consequence(base["GR"]), "results": base, "sensitivities": sens,
           "MQ": mq_block(t6["w"], units, classes, t6["sets"]["cite"]),
           "seeds": CFG.SEEDS, "draws": {"permutation": CFG.N_PERM, "bootstrap_sep": CFG.N_BOOT_SEP,
                                         "bootstrap_retest": CFG.N_BOOT_RETEST},
           "coverage_input": {k: cov_src[k] for k in ("sha256", "verdicts_sha256", "rated_units", "column")},
           "stage0_sha256": sha256_file(a.stage0), "scorer_sha256": sha256_file(S.__file__),
           "score_v1_34_sha256": sha256_file(__file__),
           "t6_inputs_sha256": {"raw": sha256_file(a.t6_raw), "brand_table": sha256_file(a.t6_brand_table)}}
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
    ap.add_argument("--t6-brand-table")
    ap.add_argument("--t6-brand-table-sq")
    ap.add_argument("--t6-tag")
    ap.add_argument("--p6-arm-raw")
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
    if a.stage == 1:
        doc = run_stage1(a)
        print(f"GR = {doc['GR']}")
        return 0
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
