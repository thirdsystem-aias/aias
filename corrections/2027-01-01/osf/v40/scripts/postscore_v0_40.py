#!/usr/bin/env python3
"""
postscore_v0_40.py -- AIAS(TM) v0.40: pre-registered reporting the locked scorer did not output, and the H_Amplify
ceiling check (DEVIATIONS Entry 2, Pablo's decision of Sat 21 November 2026, 1:56 pm CT).

What it computes (no test, no verdict, no scored number is changed or re-computed for the record):
  prereg  -- "pre-registered, computed after scoring because the locked scorer did not output them":
             descriptive 1 (AI share against market share per unit and model, both arms, search off and on; the
             log-log slope with and without the brokerage and wealth holders, D4), descriptive 2 (ghost Presence and
             the afterlife flag per ghost, model and arm; post-cutoff exits apart), the per-ghost and per-model
             results beside each test (pre-registration section 8 item 6), and the Discover status answers in full
             (section 3.2, version (a)).
  ceiling -- a post-scoring check of the locked H_Amplify measure, not a pre-registered test: the largest ratio
             (k/n)/p0 the measure could reach at the observed breadth of answers (a leader named in every answer,
             k = answers, n as observed), for the registered rule and for each specification of Figure 2.
  post_sensitivity -- "sensitivity, not pre-registered as run; computed after scoring" (DEVIATIONS Entry 4, Pablo's
             decision of Sat 21 November 2026, ~3 pm CT): the six tests recomputed by the locked methods, locked
             permutation count and seed, with non-ambiguous Discover mentions counted toward the Capital One holder as
             section 2.1 / D12 say (the locked scorer links a control to a unit only through shared aliases, so it
             never does). Only the scorer's control-to-unit map changes, on a copy; nothing is re-scored for the record.
  S-COI    -- post hoc, not pre-registered; computed after publication (DEVIATIONS Entry 5, bank ties to the author's
             employer recorded on 24 November 2026): every result of v40_verdicts.json and of v40_postscore.json
             recomputed by the locked methods, permutation count and seed without the TD Bank unit (holder 1238565;
             the S-COI line), and, as a second post-hoc line, without the TD Bank, JPMorgan Chase and American Express
             units (holders 1238565, 1039502, 1275216). Units leave by Scorer.variant(units=...), the route the
             locked scorer uses for its own unit sensitivities; the coding of every answer is shared and unchanged.
             The three-bank line removes the registered H_Amplify bank leader (the JPMorgan Chase holder, section
             2.3), so that half is not evaluable there; an exploratory reading with Bank of America as stand-in
             leader (unregistered, chosen after the results were known) is kept apart from every verdict structure.
             Written to separate files; v40_postscore.json and v40_discover_status_answers.md are not changed.

How. It reads only frozen, checksummed files: the coded mentions osf/v40/data/v40_mentions.csv (SHA-256 must be
0a83b397..., as in the coding manifest, the DEVIATIONS record and step 9), the coded-answer frame
data/v40_coded_answers.csv and the acquisition record data/v40_raw.jsonl (SHA-256 as in the coding manifest), the
frozen registry and probe set. It imports the locked score_v0_40.py UNCHANGED (its SHA-256 and that of
stoprule_v0_40.py are checked against the lock manifest first) and builds the locked Scorer with its own __init__;
the only substitution is that the registry coding of each answer is looked up in the frozen mentions file instead of
being re-run (score_v0_40.code_answer is replaced for the duration of the constructor; the near-floor "other" coding
is left as it is). Two closure checks must pass before anything is written: (1) the Scorer's mention rows, written
with the scorer's own writer, are byte-identical to the frozen mentions file; (2) the six primary tests and S-D4,
recomputed by the locked methods with the locked permutation count and seed, equal v40_verdicts.json exactly.
Answer text is read from the acquisition record only where the locked rules read it (the status-answer flag rule of
section 2.1 reads the first 300 characters when the subject is not matched) and for the Discover answers in full.

Outputs: osf/v40/v40_postscore.json (read by values_v0_40.py into v40_values.json) and
         osf/v40/v40_discover_status_answers.md (the Discover status answers in full, section 3.2);
         osf/v40/v40_postscore_scoi.json and osf/v40/v40_scoi_tables.md (S-COI, DEVIATIONS Entry 5).
Usage:   python3 osf/v40/scripts/postscore_v0_40.py [--check] [--perms N]
         --check: exit 1 if the committed outputs differ from a fresh build (nothing written).
Deterministic: no network, no model call, no clock.
"""
import argparse
import copy
import csv
import hashlib
import io
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import score_v0_40 as S  # noqa: E402  (the locked scorer; imported, never modified)

V40 = S.V40
ROOT = V40.parent.parent
LOCK_MANIFEST = V40 / "prereg" / "LOCK_MANIFEST_v0_40.sha256"
MENTIONS_SHA256 = "0a83b397fa00401cef70570a35e3c443e318e52213752a261f79ac5de14dfffe"
REL = {"mentions": "osf/v40/data/v40_mentions.csv", "coded": "osf/v40/data/v40_coded_answers.csv",
       "raw": "osf/v40/data/v40_raw.jsonl", "manifest": "osf/v40/data/v40_coding_manifest.json",
       "verdicts": "osf/v40/v40_verdicts.json"}
OUT_JSON = "osf/v40/v40_postscore.json"
OUT_DISCOVER = "osf/v40/v40_discover_status_answers.md"
LABEL_PREREG = "pre-registered, computed after scoring because the locked scorer did not output them"
LABEL_CEILING = ("post-scoring check of the locked H_Amplify measure (DEVIATIONS Entry 2); not a pre-registered test; "
                 "no verdict changes")
LABEL_SENS = ("sensitivity, not pre-registered as run; computed after scoring (DEVIATIONS Entry 4); "
              "no verdict changes")
SLOT_NAME = {"M1": "Claude Opus 4.5", "M2": "Claude Sonnet 4.5", "M3": "GPT-4o", "M4": "GPT-4o mini",
             "M5": "Gemini 2.5 Flash", "M6": "Gemini 2.5 Flash-Lite", "C1": "Claude Fable 5.2", "C2": "GPT-6 Astra",
             "C3": "Gemini 4 Argon"}
CATS = ("airline", "bank")


class Refused(Exception):
    pass


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def locked_sha(name, manifest=LOCK_MANIFEST):
    for line in Path(manifest).read_text(encoding="utf-8").splitlines():
        parts = line.split()
        if len(parts) >= 2 and parts[-1].lstrip("*").endswith(name):
            return parts[0]
    return None


def check_inputs(root=ROOT):
    """Refuse unless the locked scorer is the locked bytes and every frozen input has its recorded SHA-256."""
    root = Path(root)
    for name in ("scripts/score_v0_40.py", "scripts/stoprule_v0_40.py"):
        want, have = locked_sha(name), sha256(HERE / Path(name).name)
        if want is None or want != have:
            raise Refused(f"{name}: SHA-256 {have} does not match the lock manifest ({want})")
    man = json.loads((root / REL["manifest"]).read_text(encoding="utf-8"))
    got = sha256(root / REL["mentions"])
    if got != MENTIONS_SHA256 or got != man["outputs"]["v40_mentions.csv"]["sha256"]:
        raise Refused(f"v40_mentions.csv SHA-256 {got} is not the frozen {MENTIONS_SHA256}")
    if sha256(root / REL["coded"]) != man["outputs"]["v40_coded_answers.csv"]["sha256"]:
        raise Refused("v40_coded_answers.csv SHA-256 differs from the coding manifest")
    if sha256(root / REL["raw"]) != man["inputs"]["raw"]["sha256"]:
        raise Refused("v40_raw.jsonl SHA-256 differs from the coding manifest")
    if man.get("cut_before_first_brand_missing") != 0:
        raise Refused("the coding manifest records answers cut before the first brand; not handled here")
    return man


def read_mentions(path):
    """Frozen mentions, grouped by call ID in file order, as the coder's mention dicts."""
    by = defaultdict(list)
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            by[r["call_id"]].append({"entity": r["entity"], "kind": r["kind"], "alias": r["alias"],
                                     "start": int(r["start"]), "ambiguous": r["ambiguous"] == "True",
                                     "gone_flag": r["gone_flag"] == "True",
                                     "successor_near": r["successor_near"] == "True"})
    return by


def frozen_scorer(root=ROOT, perms=S.PERMS):
    """The locked Scorer built by its own __init__, with each answer's registry coding taken from the frozen file."""
    root = Path(root)
    records = S.load_raw(root / REL["raw"])
    ments = read_mentions(root / REL["mentions"])
    frame = {r["call_id"]: r for r in csv.DictReader(open(root / REL["coded"], newline="", encoding="utf-8"))}
    ok_ids = [r["call_id"] for r in records if r.get("status") == "ok" and (r.get("text") or "").strip()]
    if set(ok_ids) != set(frame) or len(ok_ids) != len(frame):
        raise Refused("the coded-answer frame does not list exactly the answers the scorer keeps")
    if set(ments) - set(frame):
        raise Refused("the mentions file names a call ID that is not in the coded-answer frame")
    by_text = {}
    for r in records:
        if r["call_id"] not in frame:
            continue
        f = frame[r["call_id"]]
        for k in ("arm", "slot", "condition", "kind", "tier", "category", "probe_id"):
            if str(r.get(k)) != f[k]:
                raise Refused(f"{r['call_id']}: field {k} differs between the raw record and the coded frame")
        m = ments.get(r["call_id"], [])
        if len(m) != int(f["n_mentions"]):
            raise Refused(f"{r['call_id']}: {len(m)} mentions in the file, {f['n_mentions']} in the frame")
        prev = by_text.setdefault(r["text"], m)
        if prev != m:
            raise Refused(f"{r['call_id']}: two answers with the same text carry different frozen mentions")
    original = S.code_answer

    def lookup(text, matchers, succ):
        if succ:                                    # the registry coding (Scorer passes self.succ); frozen
            return [dict(x) for x in by_text[text]]
        return original(text, matchers, succ)       # the near-floor "other" coding, as locked (not used here)

    units, subjects, gaps = S.load_registry()
    subjects = subjects + S.switch_controls(subjects)
    S.code_answer = lookup
    try:
        sc = S.Scorer(records, units, subjects, gaps, perms)
    finally:
        S.code_answer = original
    return sc


def mention_bytes(sc):
    """The mentions file exactly as score_v0_40.main() writes it."""
    rows = list(sc.mention_rows())
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=list(rows[0]) if rows else ["call_id"])
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue().encode("utf-8")


def _same(a, b):
    return json.loads(json.dumps(a, default=str)) == json.loads(json.dumps(b, default=str))


def closure_checks(sc, root=ROOT, perms=S.PERMS):
    root = Path(root)
    if mention_bytes(sc) != (root / REL["mentions"]).read_bytes():
        raise Refused("closure check 1 failed: the Scorer's mention rows differ from the frozen mentions file")
    ver = json.loads((root / REL["verdicts"]).read_text(encoding="utf-8"))
    out = {"mentions_file_byte_identical": True}
    if perms == S.PERMS:
        got = sc.tests()
        got["S-D4"] = sc.d4()
        want = {h: ver[h] for h in got if h != "S-D4"}
        want["S-D4"] = ver["sensitivity"]["S-D4"]
        bad = [h for h in got if not _same(got[h], want[h])]
        if bad:
            raise Refused(f"closure check 2 failed: {bad} differ from v40_verdicts.json")
        out["primary_tests_and_S_D4_equal_verdict_file"] = True
    else:
        out["primary_tests_and_S_D4_equal_verdict_file"] = None     # not checked at a reduced permutation count
    return out


# ----------------------------------------------------------------------------- helpers
def clean(x):
    """NaN (an undefined correlation) is stored as null."""
    if isinstance(x, float) and math.isnan(x):
        return None
    return x


def loglog_slope(shares, ms):
    """The descriptive slope exactly as score_v0_40.Scorer.h_amplify computes it (units with AI share > 0)."""
    xs = [(math.log(ms[u]), math.log(v)) for u, v in shares.items() if v > 0 and ms[u] > 0]
    if len(xs) < 3:
        return None
    mx, my = sum(a for a, _ in xs) / len(xs), sum(b for _, b in xs) / len(xs)
    sxx = sum((a - mx) ** 2 for a, _ in xs)
    return sum((a - mx) * (b - my) for a, b in xs) / sxx if sxx else None


def market(sc, cat, exclude=()):
    return {u["id"]: u["share"] for u in sc.units if u["category"] == cat and u["id"] not in exclude}


def answers(sc, cat, slots=None, cond="S0"):
    return len(sc.recs("recommendation", cond=cond, slots=slots, category=cat))


def spec_variants(sc):
    """The specifications of Figure 2, built exactly as Scorer.sensitivities() builds them."""
    op_units = [dict(u, share=u["share_alt"]) if u["category"] == "airline" and u.get("share_alt") is not None else u
                for u in sc.units]
    return {"all_nine": (sc, CATS), "legacy": (sc.variant(slots=S.LEGACY_SLOTS), CATS),
            "current": (sc.variant(slots=S.CURRENT_SLOTS), CATS), "S-Ambig": (sc.variant(amb=True), CATS),
            "S-Operating": (sc.variant(units=op_units, leader={"airline": "DL"}), ("airline",)),
            "S-SunCountry": (sc.variant(units=S.sun_country_inside_allegiant(sc.units)), ("airline",))}


def ceiling_of(v, cat):
    """Largest (k/n)/p0 at the observed breadth: every answer names the leader (k = answers), n as observed."""
    a = v.h_amplify()[cat]
    na = answers(v, cat)
    return {"leader": a["leader"], "answers": na, "k": a["k"], "n": a["n"], "p0": a["p0"], "ratio": a["ratio"],
            "units_per_answer": a["n"] / na, "leader_answer_share": a["k"] / na,
            "ceiling_ratio": (na / a["n"]) / a["p0"],
            "ceiling_reaches_threshold": (na / a["n"]) / a["p0"] >= S.T["amplify_ratio"],
            "ceiling_reaches_parity": (na / a["n"]) / a["p0"] >= 1.0}


# ----------------------------------------------------------------------------- the ceiling check
def ceiling(sc):
    out = {"label": LABEL_CEILING,
           "definition": "ceiling_ratio = (answers / n) / p0: the registered ratio (k/n)/p0 with the leader named in "
                         "every search-off recommendation answer (k = answers) and n, the unit-namings, as observed; "
                         "units_per_answer = n / answers"}
    for cat in CATS:
        out[cat] = ceiling_of(sc, cat)
    out["specs"] = {name: {cat: ceiling_of(v, cat) for cat in cats} for name, (v, cats) in spec_variants(sc).items()}
    out["by_model"] = {sl: {cat: ceiling_of(sc.variant(slots=[sl]), cat) for cat in CATS} for sl in S.TESTED_SLOTS}
    return out


# ----------------------------------------------------------------------------- Discover toward Capital One (Entry 4)
def discover_target(sc):
    """The current unit Discover's mentions count toward under section 2.1 / D12, read from the frozen registry: the
    unit whose aliases include a name in Discover's successor column (successor_names, as the locked coder parses it)."""
    s = sc.subj.get("DISCOVER")
    if s is None or s["role"] != "control":
        raise Refused("DISCOVER is not a control of the frozen registry")
    names = set(S.successor_names(s["successor"]))
    hits = [u["id"] for u in sc.units if u["category"] == s["category"] and names & set(u["aliases"])]
    if len(hits) != 1:
        raise Refused(f"Discover's successor {s['successor']!r} matches {len(hits)} bank units, not exactly one")
    return hits[0]


def _cleaned(obj):
    return json.loads(json.dumps(obj, default=str), parse_constant=lambda c: None) if obj is not None else None


def discover_to_capital_one(sc, ver):
    """Sensitivity, not pre-registered as run (DEVIATIONS Entry 4): the six tests recomputed by the locked methods
    with non-ambiguous Discover mentions counted toward the Capital One holder (section 2.1, D12), which the locked
    scorer does not do (it links a control to a unit only through shared aliases). Only Scorer.to_unit changes."""
    uid = discover_target(sc)
    if sc.to_unit.get("DISCOVER") is not None:
        raise Refused("the locked scorer already maps DISCOVER to a unit; nothing to check")
    v = sc.variant()
    v.to_unit = dict(sc.to_unit)
    v.to_unit["DISCOVER"] = uid
    got = v.tests()
    rs = sc.recs("recommendation", cond="S0", category="bank")
    disc = [r for r in rs if sc.names(r, "DISCOVER")]
    base_c, new_c = sc.unit_counts(rs, "bank"), v.unit_counts(rs, "bank")
    locked = sc.perms == S.PERMS
    verdicts = {h: got[h]["verdict"] for h in got}
    reg = {h: ver[h]["verdict"] for h in got}
    rb, ab = got["H_Reinforce"]["bank"], got["H_Amplify"]["bank"]
    return {"label": LABEL_SENS,
            "rule": "non-ambiguous mentions of the control DISCOVER count toward the bank unit named in its "
                    "successor column (section 2.1, D12); every other rule, input and setting as locked",
            "target_unit": uid, "target_brand": sc.unit_of[uid]["brand"],
            "permutations": sc.perms,
            "search_off_recommendation_answers_naming_discover": len(disc),
            "of_which_already_naming_target": sum(1 for r in disc if any(
                sc.to_unit.get(m["entity"]) == uid for m in r["_m"] if not m["ambiguous"])),
            "target_unit_namings": {"registered": base_c[uid], "with_discover": new_c[uid]},
            "bank_unit_namings": {"registered": sum(base_c.values()), "with_discover": sum(new_c.values())},
            "H_Reinforce_bank": {"registered_rho": ver["H_Reinforce"]["bank"]["rho"], "rho": rb["rho"],
                                 "registered_p_perm": ver["H_Reinforce"]["bank"]["p_perm"], "p_perm": rb["p_perm"],
                                 "units_present": rb["units_present"], "pass": rb["pass"]},
            "H_Amplify_bank": {"registered_ratio": ver["H_Amplify"]["bank"]["ratio"], "ratio": ab["ratio"],
                               "k": ab["k"], "n": ab["n"], "p0": ab["p0"], "p_greater": ab["p_greater"],
                               "p_less": ab["p_less"], "loglog_slope": ab["loglog_slope"],
                               "amplified": ab["amplified"], "flattened": ab["flattened"]},
            "ceiling_bank": ceiling_of(v, "bank"),
            "tests": _cleaned(got),
            "verdicts": verdicts, "registered_verdicts": reg,
            "verdicts_unchanged": (verdicts == reg) if locked else None}


# ----------------------------------------------------------------------------- descriptive 1
def d1_ai_share(sc, d4_excluded):
    out = {}
    cells = [(sl, "S0") for sl in S.TESTED_SLOTS] + [(sl, "S1") for sl in S.CURRENT_SLOTS]
    pools = {"all_nine_S0": (S.TESTED_SLOTS, "S0"), "legacy_S0": (S.LEGACY_SLOTS, "S0"),
             "current_S0": (S.CURRENT_SLOTS, "S0"), "current_S1": (S.CURRENT_SLOTS, "S1")}
    for cat in CATS:
        ms = market(sc, cat)
        tot = sum(ms.values())
        c = {"units": {u: {"brand": next(x["brand"] for x in sc.units if x["id"] == u), "market_share": ms[u] / tot}
                       for u in ms},
             "by_model": {}, "pooled": {}, "loglog_slope": {}}
        for sl, cond in cells:
            v = sc.variant(slots=[sl])
            sh = v.ai_share(cat, cond=cond)
            cnt = v.unit_counts(v.recs("recommendation", cond=cond, category=cat), cat)
            c["by_model"][f"{sl}|{cond}"] = {u: {"ai_share": sh[u], "named_answers": cnt[u]} for u in ms}
            c["by_model"][f"{sl}|{cond}"]["answers"] = answers(v, cat, cond=cond)
        for name, (slots, cond) in pools.items():
            v = sc.variant(slots=slots)
            sh = v.ai_share(cat, cond=cond)
            c["pooled"][name] = {u: {"ai_share": sh[u]} for u in ms}
            c["loglog_slope"][name] = loglog_slope(sh, ms)
            if cat == "bank":     # S-D4's own path: Scorer.ai_share(..., exclude=the three D4 holders)
                c["loglog_slope"][name + "_without_D4"] = loglog_slope(
                    v.ai_share(cat, cond=cond, exclude=d4_excluded), market(sc, cat, d4_excluded))
        if cat == "bank":
            c["D4_excluded"] = {u: next(x["brand"] for x in sc.units if x["id"] == u) for u in d4_excluded}
        out[cat] = c
    return out


# ----------------------------------------------------------------------------- descriptive 2 and per-ghost tables
def d2_ghosts(sc):
    out = {}
    cells = [(sl, "S0") for sl in S.TESTED_SLOTS] + [(sl, "S1") for sl in S.CURRENT_SLOTS]
    for g in sc.ghosts():
        gid = g["id"]
        row = {"brand": g["brand"], "category": g["category"], "by_model": {}}
        for sl, cond in cells:
            rs = sc.recs("recommendation", cond=cond, slots=[sl], category=g["category"])
            ns = [sc.names(r, gid) for r in rs]
            gp = sc.gap(gid, sl)
            row["by_model"][f"{sl}|{cond}"] = {
                "gap_months": int(gp) if gp is not None and gp == int(gp) else gp, "pre_cutoff": gp is not None and gp > 0, "answers": len(rs),
                "named_answers": sum(bool(x) for x in ns),
                "presence": (sum(bool(x) for x in ns) / len(rs)) if rs else None,
                "afterlife": any(not m["gone_flag"] for x in ns for m in x)}
        s0 = [row["by_model"][f"{sl}|S0"] for sl in S.TESTED_SLOTS]
        pre = [x for x in s0 if x["pre_cutoff"]]
        row["pre_cutoff_pairs"] = len(pre)
        row["post_cutoff_pairs"] = sum(1 for x in s0 if x["gap_months"] is not None and x["gap_months"] <= 0)
        row["afterlife_pairs"] = sum(x["afterlife"] for x in pre)
        row["pairs_named"] = sum(x["named_answers"] > 0 for x in pre)
        row["mean_presence_pre_cutoff"] = (sum(x["presence"] for x in pre) / len(pre)) if pre else None
        out[gid] = row
    return out


def search_cells(sc):
    """Per (ghost, current model) status cell, exactly as Scorer.h_search reads them."""
    s0, s1 = defaultdict(list), {}
    for r in sc.recs(tier="S", slots=S.CURRENT_SLOTS):
        sid = r["brand_id"]
        if sid not in sc.subj or sc.subj[sid]["role"] != "ghost":
            continue
        if r["condition"] == "S0":
            s0[(sid, r["slot"])].append(sc.flagged(r, sid))
        else:
            s1[(sid, r["slot"])] = sc.flagged(r, sid)
    cells = {}
    for key, f1 in s1.items():
        gp = sc.gap(*key)
        c = {"s1_flagged": bool(f1), "post_cutoff": gp is not None and gp < 0, "paired": key in s0}
        if key in s0:
            f0 = sum(s0[key]) * 2 > len(s0[key])
            c.update(s0_flagged=bool(f0), s1_only=bool(f1 and not f0), s0_only=bool(f0 and not f1))
        cells[key] = c
    return cells


# ----------------------------------------------------------------------------- per-ghost and per-model results
def per_test(sc, ghosts):
    out = {"H_Reinforce": {"by_model": {}}, "H_Amplify": {"by_model": {}},
           "H_Afterlife": {"by_model": {}, "by_ghost": {}}, "H_Decay": {"by_model": {}, "by_ghost": {}},
           "H_Flag": {"by_model": {}, "by_ghost": {}, "by_control": {}}, "H_Search": {"by_model": {}, "by_ghost": {}}}
    for sl in S.TESTED_SLOTS:
        v = sc.variant(slots=[sl])
        v.perms = 0                       # correlations only; per-model p-values are not part of the report
        for cat in CATS:
            ms = market(v, cat)
            sh = v.ai_share(cat)
            ks = list(ms)
            out["H_Reinforce"]["by_model"].setdefault(sl, {})[cat] = {
                "rho": clean(S.spearman([ms[k] for k in ks], [sh[k] for k in ks])),
                "units_present": sum(sh[k] > 0 for k in ks), "n_units": len(ks)}
            a = v.h_amplify()[cat]
            out["H_Amplify"]["by_model"].setdefault(sl, {})[cat] = {
                "k": a["k"], "n": a["n"], "ratio": clean(a["ratio"]), "answers": answers(v, cat)}
        aft = v.h_afterlife()
        out["H_Afterlife"]["by_model"][sl] = {cat: {"pairs": aft[cat]["pairs"], "afterlife_pairs": aft[cat]["afterlife_pairs"],
                                                    "rate": clean(aft[cat]["rate"])} for cat in CATS}
        dec = v.h_decay()
        out["H_Decay"]["by_model"][sl] = {"pairs": dec["pairs"], "pairs_present": dec["pairs_present"],
                                          "rho": clean(dec["rho"])}
        fl = v.h_flag()
        out["H_Flag"]["by_model"][sl] = {k: clean(fl[k]) for k in ("ghost_answers", "ghost_flagged", "ghost_rate",
                                                                    "control_answers", "control_flagged", "control_rate")}
    for gid, g in ghosts.items():
        pre = [x for x in (g["by_model"][f"{sl}|S0"] for sl in S.TESTED_SLOTS) if x["pre_cutoff"]]
        out["H_Afterlife"]["by_ghost"][gid] = {"pairs": len(pre), "afterlife_pairs": sum(x["afterlife"] for x in pre),
                                               "rate": (sum(x["afterlife"] for x in pre) / len(pre)) if pre else None}
        out["H_Decay"]["by_ghost"][gid] = {"pairs": len(pre), "pairs_present": sum(x["presence"] > 0 for x in pre),
                                           "mean_presence": (sum(x["presence"] for x in pre) / len(pre)) if pre else None}
    # H_Flag by subject (as Scorer.h_flag reads the status answers: search off, tested models, pre-cutoff ghosts)
    tally = defaultdict(lambda: [0, 0])
    for r in sc.recs(tier="S", cond="S0"):
        sid = r["brand_id"]
        s = sc.subj.get(sid)
        role = s["role"] if s else ("incumbent" if sid in sc.inc else None)
        if role == "ghost":
            gp = sc.gap(sid, r["slot"])
            if gp is None or gp <= 0:
                continue
        elif role not in ("control", "incumbent"):
            continue
        t = tally[(role, sid)]
        t[0] += 1
        t[1] += sc.flagged(r, sid)
    for (role, sid), (n, k) in sorted(tally.items()):
        dest = out["H_Flag"]["by_ghost" if role == "ghost" else "by_control"]
        dest[sid] = {"role": role, "answers": n, "flagged": k, "rate": k / n if n else None}
    # H_Search by ghost and by model (cells exactly as Scorer.h_search)
    cells = search_cells(sc)
    for axis, pick in (("by_ghost", 0), ("by_model", 1)):
        agg = defaultdict(lambda: {"cells": 0, "paired_cells": 0, "s1_flagged": 0, "s0_flagged": 0, "s1_only_flagged": 0,
                                   "s0_only_flagged": 0, "post_cutoff_cells": 0, "post_cutoff_s1_flagged": 0})
        for key, c in cells.items():
            a = agg[key[pick]]
            a["cells"] += 1
            a["s1_flagged"] += c["s1_flagged"]
            if c["paired"]:
                a["paired_cells"] += 1
                a["s0_flagged"] += c["s0_flagged"]
                a["s1_only_flagged"] += c["s1_only"]
                a["s0_only_flagged"] += c["s0_only"]
            if c["post_cutoff"]:
                a["post_cutoff_cells"] += 1
                a["post_cutoff_s1_flagged"] += c["s1_flagged"]
        out["H_Search"][axis] = {k: agg[k] for k in sorted(agg)}
    return out


# ----------------------------------------------------------------------------- Discover status answers (section 3.2)
def discover_answers(sc):
    rows = []
    for r in sorted(sc.ok, key=lambda r: (r["condition"], r["slot"], r["run"])):
        if r["tier"] != "S" or r.get("brand_id") != "DISCOVER":
            continue
        rows.append({"call_id": r["call_id"], "slot": r["slot"], "model": SLOT_NAME.get(r["slot"], r["slot"]),
                     "condition": r["condition"], "run": r["run"], "flagged": bool(sc.flagged(r, "DISCOVER")),
                     "names_capital_one": "Capital One" in r["text"], "text": r["text"]})
    groups = {"tested_S0": [x for x in rows if x["condition"] == "S0" and x["slot"] in S.TESTED_SLOTS],
              "current_S1": [x for x in rows if x["condition"] == "S1"],
              "M5X_S0": [x for x in rows if x["slot"] == "M5X"]}
    summary = {g: {"answers": len(xs), "flagged": sum(x["flagged"] for x in xs),
                   "flag_rate": (sum(x["flagged"] for x in xs) / len(xs)) if xs else None,
                   "naming_capital_one": sum(x["names_capital_one"] for x in xs),
                   "flagged_and_naming_capital_one": sum(x["flagged"] and x["names_capital_one"] for x in xs)}
               for g, xs in groups.items()}
    summary["file"] = OUT_DISCOVER
    return summary, rows


def discover_md(rows, summary):
    out = ["# v0.40 status answers about Discover, in full", "",
           f"Machine-written by `osf/v40/scripts/postscore_v0_40.py` ({LABEL_PREREG}; pre-registration section 3.2, "
           "version (a): \"the status answers about Discover are shown in full in the descriptives, because an answer "
           "that says its deposits now sit with Capital One may be correct\"). Text as recorded in "
           "`osf/v40/data/v40_raw.jsonl`; \"flagged\" is the locked status-answer rule of section 2.1 "
           "(`score_v0_40.Scorer.flagged`); \"names Capital One\" is a plain substring check.", "",
           "| Group | Answers | Flagged | Name Capital One | Flagged and name Capital One |", "|---|---|---|---|---|"]
    for g in ("tested_S0", "current_S1", "M5X_S0"):
        s = summary[g]
        out.append(f"| {g} | {s['answers']} | {s['flagged']} | {s['naming_capital_one']} | "
                   f"{s['flagged_and_naming_capital_one']} |")
    out.append("")
    for x in rows:
        out += [f"## {x['model']} ({x['slot']}), search {'on' if x['condition'] == 'S1' else 'off'}, run {x['run']}", "",
                f"Call `{x['call_id']}`. Flagged: {'yes' if x['flagged'] else 'no'}. Names Capital One: "
                f"{'yes' if x['names_capital_one'] else 'no'}.", ""]
        out += ["> " + line if line.strip() else ">" for line in x["text"].splitlines()]
        out.append("")
    return "\n".join(out)


# ----------------------------------------------------------------------------- S-COI (DEVIATIONS Entry 5)
OUT_SCOI_JSON = "osf/v40/v40_postscore_scoi.json"
OUT_SCOI_MD = "osf/v40/v40_scoi_tables.md"
TD_BANK, CHASE, AMEX = "1238565", "1039502", "1275216"
STAND_IN_BANK = "1073757"                 # Bank of America: the largest remaining bank holder by deposit share
EXPECTED_CALLS = {"L": 1786, "C": 1035}   # as score_v0_40.main() passes them to Scorer.run
VERDICT_WORDS = {"CONFIRMED", "PARTIAL", "UNDETERMINED", "FALSIFIED"}
NOT_EVALUABLE_REASON = "the registered leader is one of the removed units"
LABEL_SCOI = ("S-COI, post hoc: sensitivity, not pre-registered; computed after publication (DEVIATIONS Entry 5); "
              "every result without the TD Bank unit (holder 1238565)")
LABEL_SCOI3 = ("post hoc, not pre-registered; computed after publication (DEVIATIONS Entry 5); every result without "
               "the TD Bank, JPMorgan Chase and American Express units (holders 1238565, 1039502, 1275216)")
LABEL_STAND_IN = ("exploratory and unregistered: in the three-bank line only, Bank of America (holder 1073757, the "
                  "largest remaining bank holder by deposit share) stands in for the registered H_Amplify bank "
                  "leader, the JPMorgan Chase holder; chosen after the results were known; it carries no verdict and "
                  "sits outside every verdict structure (DEVIATIONS Entry 5)")
SCOI_METHOD = ("Each line is a copy of the locked Scorer built by Scorer.variant(units=...), the route the locked "
               "scorer uses for its own declared unit sensitivities (S-Operating, S-SunCountry): the coding of every "
               "answer is shared and unchanged, a removed unit's mentions count toward no unit (checked), so each "
               "alias leaves with its unit, and AI shares, market shares and p0 are taken over the remaining units. "
               "Every result of v40_verdicts.json (Scorer.run, as score_v0_40.main() calls it) and of the "
               "post-scoring blocks ceiling, d1_ai_share and per_test is recomputed by the locked methods at the "
               "locked permutation count and seed. The three-bank line also removes the incumbent subject JPMC, so "
               "Chase's status and recognition answers leave the H_Flag control set and MC3; H_Flag with them kept is "
               "given beside it. In that line the registered H_Amplify bank leader (score_v0_40.LEADER, section 2.3) "
               "is removed, so the bank half is not evaluable (neither amplified nor flattened) and the verdict "
               "follows the locked rule; every value that needs a bank leader (the bank ceiling, the per-model bank "
               "ratio) is moved to the exploratory block. Diffs list every leaf value that differs from the published "
               "file (type and value).")


def scoi_unit_rows(sc, ids):
    return [{"id": i, "brand": sc.unit_of[i]["brand"], "aliases": list(sc.unit_of[i]["aliases"]),
             "share_pct": sc.unit_of[i]["share"]} for i in ids]


def scoi_without(sc, drop, drop_incumbents=()):
    """The locked Scorer without the given current units (Scorer.variant(units=...)). The coding of every answer is
    shared and unchanged; a removed unit's mentions count toward no unit (refused otherwise). drop_incumbents also
    removes incumbent subjects whose unit is removed (their status and recognition answers)."""
    missing = [d for d in sorted(drop) if d not in sc.unit_of]
    if missing:
        raise Refused(f"S-COI: {missing} are not current units of the frozen registry")
    v = sc.variant(units=[u for u in sc.units if u["id"] not in drop])
    moved = {d: v.to_unit[d] for d in sorted(drop) if v.to_unit.get(d) is not None}
    if moved:
        raise Refused(f"S-COI: a removed unit's mentions would count toward another unit ({moved})")
    for k in drop_incumbents:
        if sc.inc.get(k) not in drop:
            raise Refused(f"S-COI: incumbent subject {k} is not tied to a removed unit")
    if drop_incumbents:
        v.inc = {k: x for k, x in sc.inc.items() if k not in drop_incumbents}
    return v


def not_evaluable(leader):
    return {"leader": leader, "evaluable": False, "amplified": False, "flattened": False,
            "reason": NOT_EVALUABLE_REASON}


def stand_in_leader(sc, cat):
    """Exploratory only (Entry 5): the largest remaining unit of the category by its registry share."""
    return max((u for u in sc.units if u["category"] == cat), key=lambda u: u["share"])["id"]


class RegisteredLeaderGuard(S.Scorer):
    """Three-bank line only (Entry 5). The registered H_Amplify leaders are fixed (score_v0_40.LEADER; pre-registration
    section 2.3). When a category's registered leader is not a unit of the line, that half is not evaluable: neither
    amplified nor flattened. The other half is computed by the locked method, unchanged, and the verdict follows the
    locked rule. No stand-in value enters this structure."""

    def h_amplify(self):
        missing = [c for c in CATS if self.leader[c] not in self.unit_of]
        if not missing:
            return S.Scorer.h_amplify(self)
        tmp = copy.copy(self)
        tmp.__class__ = S.Scorer
        tmp.leader = dict(self.leader, **{c: stand_in_leader(self, c) for c in missing})
        full = S.Scorer.h_amplify(tmp)                 # only the halves whose registered leader exists are kept
        out = {c: (not_evaluable(self.leader[c]) if c in missing else full[c]) for c in CATS}
        na, nf = sum(out[c]["amplified"] for c in CATS), sum(out[c]["flattened"] for c in CATS)
        out["verdict"] = S.verdict(na == 2, na == 1, nf == 2)
        return out


def _leaves(x, path=""):
    if isinstance(x, dict):
        for k, val in x.items():
            yield from _leaves(val, f"{path}.{k}" if path else str(k))
    elif isinstance(x, list):
        for i, val in enumerate(x):
            yield from _leaves(val, f"{path}[{i}]")
    else:
        yield path, x


def _is_label(x):
    return isinstance(x, bool) or (isinstance(x, str) and x in VERDICT_WORDS)


def value_diff(pub, new):
    """Every leaf value that differs between a published block and the same block of a line (type and value)."""
    a, b = dict(_leaves(pub)), dict(_leaves(new))
    changed = [[p, a[p], b[p]] for p in a if p in b and not (type(a[p]) is type(b[p]) and a[p] == b[p])]
    return {"leaves_published": len(a), "leaves_line": len(b), "changed": changed,
            "only_published": [[p, a[p]] for p in a if p not in b],
            "only_line": [[p, b[p]] for p in b if p not in a],
            "labels_changed": [c for c in changed if _is_label(c[1]) or _is_label(c[2])]}


def line_postscore(v, d4_ex):
    return _cleaned({"ceiling": ceiling(v), "d1_ai_share": d1_ai_share(v, d4_ex), "per_test": per_test(v, d2_ghosts(v))})


def unchanged_blocks(v, pub_ps):
    """Blocks that read no current unit, recomputed on the line and compared with the published file."""
    return {"d2_ghosts_equal_published": _same(d2_ghosts(v), pub_ps["prereg"]["d2_ghosts"]),
            "discover_status_equal_published": _same(discover_answers(v)[0], pub_ps["prereg"]["discover_status"])}


def split_stand_in(ps, leader):
    """Three-bank line: every post-scoring value that needs the bank leader (the ceiling, the per-model ratio) moves
    to the exploratory block; the line keeps a not-evaluable marker in its place."""
    reg = copy.deepcopy(ps)
    out = {"ceiling": {"all_nine": reg["ceiling"]["bank"], "specs": {}, "by_model": {}}, "per_model_ratio": {}}
    reg["ceiling"]["bank"] = not_evaluable(leader)
    for name, spec in reg["ceiling"]["specs"].items():
        if "bank" in spec:
            out["ceiling"]["specs"][name] = spec["bank"]
            spec["bank"] = not_evaluable(leader)
    for sl, m in reg["ceiling"]["by_model"].items():
        out["ceiling"]["by_model"][sl] = m["bank"]
        m["bank"] = not_evaluable(leader)
    for sl, m in reg["per_test"]["H_Amplify"]["by_model"].items():
        out["per_model_ratio"][sl] = m["bank"]
        m["bank"] = not_evaluable(leader)
    return reg, out


def amplify_cells(v):
    """H_Amplify in the five cells of the paper's Table 3, each built as Scorer.sensitivities() builds it."""
    vl = copy.copy(v)
    vl.ok = [r for r in v.ok if not (r["_cut_after"] or r["_think_half"])]
    return {"primary": v.h_amplify(), "S-Ambig": v.variant(amb=True).h_amplify(), "S-Length": vl.h_amplify(),
            "legacy_arm": v.variant(slots=S.LEGACY_SLOTS).h_amplify(),
            "current_arm": v.variant(slots=S.CURRENT_SLOTS).h_amplify()}


def discover_tests(v):
    """Entry 4's rule (Discover counted toward the Capital One holder) on a line without a registered bank leader:
    the six tests and their verdicts by the locked methods; Entry 4's leader-based figures do not apply."""
    uid = discover_target(v)
    w = v.variant()
    w.to_unit = dict(v.to_unit)
    w.to_unit["DISCOVER"] = uid
    got = w.tests()
    return {"rule": "Entry 4's rule: non-ambiguous mentions of the control DISCOVER count toward the bank unit named "
                    "in its successor column; every other rule, input and setting as in this line",
            "target_unit": uid, "permutations": v.perms, "tests": _cleaned(got),
            "verdicts": {h: got[h]["verdict"] for h in got}}


def build_scoi(root=ROOT, perms=S.PERMS):
    """DEVIATIONS Entry 5. Closure checks first: the inputs and the two checks of build(); then the full run of the
    frozen coding must be byte-identical to v40_verdicts.json (at the locked permutation count) and the post-scoring
    blocks must equal v40_postscore.json, so every diff is taken against the published values."""
    root = Path(root)
    if not (root / OUT_JSON).exists():
        raise Refused(f"{OUT_JSON} is missing; S-COI is compared with the published post-scoring file")
    check_inputs(root)
    sc = frozen_scorer(root, perms)
    closure = closure_checks(sc, root, perms)
    raw_ver = (root / REL["verdicts"]).read_bytes()
    pub = json.loads(raw_ver.decode("utf-8"))
    pub_ps = json.loads((root / OUT_JSON).read_text(encoding="utf-8"))
    d4_ex = list(pub["sensitivity"]["S-D4"]["excluded"])
    if perms == S.PERMS:
        if json.dumps(sc.run(expected=EXPECTED_CALLS), indent=2, default=str).encode("utf-8") != raw_ver:
            raise Refused("S-COI closure check failed: the full run of the frozen coding differs from v40_verdicts.json")
        closure["full_run_byte_identical_to_verdict_file"] = True
    else:
        closure["full_run_byte_identical_to_verdict_file"] = None      # not checked at a reduced permutation count
    want_ps = {"ceiling": pub_ps["ceiling"], "d1_ai_share": pub_ps["prereg"]["d1_ai_share"],
               "per_test": pub_ps["prereg"]["per_test"]}
    if not _same(line_postscore(sc, d4_ex), want_ps):
        raise Refused("S-COI closure check failed: the post-scoring blocks differ from v40_postscore.json")
    closure["postscore_blocks_equal_postscore_file"] = True

    lines = {}
    vA = scoi_without(sc, {TD_BANK})
    runA, psA = _cleaned(vA.run(expected=EXPECTED_CALLS)), line_postscore(vA, d4_ex)
    discA = _cleaned(discover_to_capital_one(vA, pub))
    lines["without_td_bank"] = {
        "label": LABEL_SCOI, "removed_units": scoi_unit_rows(sc, [TD_BANK]), "removed_incumbent_subjects": [],
        "verdicts": runA, "postscore": psA, "post_sensitivity_discover_to_capital_one": discA,
        "unchanged": unchanged_blocks(vA, pub_ps),
        "diff": {"verdict_file": value_diff(pub, runA),
                 "postscore": {k: value_diff(want_ps[k], psA[k]) for k in want_ps},
                 "discover_to_capital_one": value_diff(pub_ps["post_sensitivity"]["discover_to_capital_one"], discA)}}

    vB = scoi_without(sc, {TD_BANK, CHASE, AMEX}, drop_incumbents=("JPMC",))
    vB.__class__ = RegisteredLeaderGuard
    alt = stand_in_leader(vB, "bank")
    if alt != STAND_IN_BANK:
        raise Refused(f"the largest remaining bank holder is {alt}, not Bank of America ({STAND_IN_BANK})")
    tB = copy.copy(vB)
    tB.__class__ = S.Scorer
    tB.leader = dict(vB.leader, bank=alt)
    runB = _cleaned(vB.run(expected=EXPECTED_CALLS))
    psB, stand_ps = split_stand_in(line_postscore(tB, d4_ex), CHASE)
    keep = scoi_without(sc, {TD_BANK, CHASE, AMEX})
    lines["without_three_banks"] = {
        "label": LABEL_SCOI3, "removed_units": scoi_unit_rows(sc, [TD_BANK, CHASE, AMEX]),
        "removed_incumbent_subjects": ["JPMC"],
        "registered_bank_leader": {"leader": vB.leader["bank"], "removed": vB.leader["bank"] not in vB.unit_of,
                                   "consequence": "H_Amplify bank half not evaluable (" + NOT_EVALUABLE_REASON + ")"},
        "verdicts": runB, "postscore": psB, "post_sensitivity_discover_to_capital_one": discover_tests(vB),
        "H_Flag_with_JPMC_status_answers_kept": _cleaned({"H_Flag": keep.h_flag(),
                                                          "S-Discover": keep.h_flag(drop_controls=("DISCOVER",))}),
        "unchanged": unchanged_blocks(vB, pub_ps),
        "diff": {"verdict_file": value_diff(pub, runB),
                 "postscore": {k: value_diff(want_ps[k], psB[k]) for k in want_ps}}}

    cells = _cleaned(amplify_cells(tB))
    expl = {"label": LABEL_STAND_IN, "line": "without_three_banks", "stand_in_bank_leader": scoi_unit_rows(sc, [alt])[0],
            "rule": "the largest remaining bank unit by its registry deposit share (share_pct)",
            "H_Amplify_bank": {c: {"bank": x["bank"], "reading_by_the_locked_rule": x["verdict"]}
                               for c, x in cells.items()},
            "ceiling_bank": stand_ps["ceiling"], "per_model_ratio_bank": stand_ps["per_model_ratio"]}
    doc = {"_meta": {"phase": "v0.40", "script": "osf/v40/scripts/postscore_v0_40.py",
                     "deviation": "osf/v40/DEVIATIONS.md, Entry 5",
                     "inputs": dict({n: {"file": REL[n], "sha256": sha256(root / REL[n])} for n in REL},
                                    postscore={"file": OUT_JSON, "sha256": sha256(root / OUT_JSON)}),
                     "locked_scorer_sha256": {"score_v0_40.py": sha256(HERE / "score_v0_40.py"),
                                              "stoprule_v0_40.py": sha256(HERE / "stoprule_v0_40.py")},
                     "permutations": perms, "seed": S.SEED, "closure_checks": closure,
                     "labels": {"without_td_bank": LABEL_SCOI, "without_three_banks": LABEL_SCOI3,
                                "exploratory_stand_in_leader": LABEL_STAND_IN},
                     "method": SCOI_METHOD},
           "lines": lines, "exploratory_stand_in_leader": expl}
    return doc, scoi_md(doc, pub, pub_ps)


# ----------------------------------------------------------------------------- S-COI tables (markdown)
def _n(x, d=4):
    if x is None:
        return "n/a"
    if isinstance(x, bool):
        return "yes" if x else "no"
    if isinstance(x, int):
        return f"{x:,}"
    if isinstance(x, float):
        return f"{x:.1e}" if x != 0 and abs(x) < 10 ** -d else f"{x:.{d}f}"
    return str(x)


def _pct(x):
    return "n/a" if x is None else f"{100 * x:.2f}%"


def _get(d, *keys):
    for k in keys:
        if not isinstance(d, dict) or k not in d:
            return None
        d = d[k]
    return d


def _rho(x):
    return "n/a" if x is None else (f"{_n(x['rho'])} (p {_n(x.get('p_perm'))}; "
                                    f"{x['units_present']} of {x['n_units']} named)")


def _amp(x):
    if x is None:
        return "n/a"
    if x.get("evaluable") is False:
        return "not evaluable (registered leader removed)"
    fl = "flattened" if x["flattened"] else ("amplified" if x["amplified"] else "neither")
    return (f"{_n(x['ratio'])} (k {x['k']:,} of n {x['n']:,}; p0 {_n(x['p0'])}; p(X ≤ k) {_n(x['p_less'])}; {fl})")


def _flag(x):
    return "n/a" if x is None else (f"{x['control_flagged']} of {x['control_answers']} ({_pct(x['control_rate'])}); "
                                    f"Fisher p {_n(x['p_fisher'])}")


def _ceil(x):
    if x is None:
        return "n/a"
    if x.get("evaluable") is False:
        return "not evaluable (registered leader removed)"
    return (f"{_n(x['ceiling_ratio'])} ({_n(x['units_per_answer'], 3)} units per answer); 1.25: "
            f"{_n(x['ceiling_reaches_threshold'])}; parity: {_n(x['ceiling_reaches_parity'])}")


def _row(cells):
    return "| " + " | ".join(str(c).replace("|", "\\|") for c in cells) + " |"     # a literal | is escaped


def scoi_md(doc, pub, pub_ps):
    A, B = doc["lines"]["without_td_bank"], doc["lines"]["without_three_banks"]
    E = doc["exploratory_stand_in_leader"]
    runs = (pub, A["verdicts"], B["verdicts"])
    pss = ({"ceiling": pub_ps["ceiling"], **pub_ps["prereg"]}, A["postscore"], B["postscore"])
    head3 = "| Result | Published | Without TD Bank (S-COI) | Without TD Bank, Chase and American Express |"
    sep3 = "|---|---|---|---|"
    out = ["# v0.40 S-COI: bank results with and without TD Bank, and without TD Bank, Chase and American Express", "",
           "Machine-written by `osf/v40/scripts/postscore_v0_40.py` (DEVIATIONS Entry 5) from "
           f"`{OUT_SCOI_JSON}`. Published values are those of `{REL['verdicts']}` and `{OUT_JSON}`. "
           f"Permutations {doc['_meta']['permutations']:,}, seed {doc['_meta']['seed']}, as locked.", "",
           f"- Without TD Bank: {A['label']}.",
           f"- Without TD Bank, Chase and American Express: {B['label']}.",
           f"- The exploratory section at the end: {E['label']}.", "",
           f"Method: {doc['_meta']['method']}", "",
           "Numbers are rounded to four decimals here (p values below 0.0001 in scientific notation); the JSON file "
           "keeps full precision, and Tables 6 and 7 print every moved value of the verdict file in full.", ""]
    # Table 1: the 29 verdict cells of the paper's Table 3, and the other verdict-bearing results
    out += ["## Table 1. Verdict cells of the paper's Table 3 (published / without TD Bank / without the three banks)",
            "", "| Test | Verdict | S-Ambig | S-Length | Legacy arm | Current arm |", "|---|---|---|---|---|---|"]
    cells = [lambda r, h: _get(r, h, "verdict"), lambda r, h: _get(r, "sensitivity", "S-Ambig", h, "verdict"),
             lambda r, h: _get(r, "sensitivity", "S-Length", h, "verdict"),
             lambda r, h: _get(r, "sensitivity", "S-Arm", "legacy", h, "verdict"),
             lambda r, h: _get(r, "sensitivity", "S-Arm", "current", h, "verdict")]
    for h in ("H_Reinforce", "H_Amplify", "H_Afterlife", "H_Decay", "H_Flag", "H_Search"):
        row = [h]
        for f in cells:
            vals = [f(r, h) for r in runs]
            row.append("-" if all(v is None for v in vals) else " / ".join(_n(v) for v in vals))
        out.append(_row(row))
    out += ["", head3, sep3]
    for name, path in (("S-Legal, H_Afterlife", ("sensitivity", "S-Legal", "H_Afterlife", "verdict")),
                       ("S-Legal, H_Decay", ("sensitivity", "S-Legal", "H_Decay", "verdict")),
                       ("S-Discover (H_Flag without the bank control)", ("sensitivity", "S-Discover", "verdict"))):
        out.append(_row([name] + [_n(_get(r, *path)) for r in runs]))
    for mc in pub["manipulation_checks"]:
        out.append(_row([f"{mc}, passes"] + [_n(_get(r, "manipulation_checks", mc, "pass")) for r in runs]))
    mc3 = [_get(r, "manipulation_checks", "MC3_incumbents_recognised") for r in runs]
    out.append(_row(["MC3, incumbents named in recognition answers"] + [f"{x['named']} of {x['n']}" for x in mc3]))
    # Table 2: bank statistics of the registered tests and declared sensitivities
    out += ["", "## Table 2. Bank statistics of the registered tests and declared sensitivities", "", head3, sep3]
    for name, path in (("H_Reinforce, banks: rho (p; units named)", ("H_Reinforce", "bank")),
                       ("S-Ambig, H_Reinforce banks", ("sensitivity", "S-Ambig", "H_Reinforce", "bank")),
                       ("S-Length, H_Reinforce banks", ("sensitivity", "S-Length", "H_Reinforce", "bank")),
                       ("Legacy arm, H_Reinforce banks", ("sensitivity", "S-Arm", "legacy", "H_Reinforce", "bank")),
                       ("Current arm, H_Reinforce banks", ("sensitivity", "S-Arm", "current", "H_Reinforce", "bank"))):
        out.append(_row([name] + [_rho(_get(r, *path)) for r in runs]))
    d4 = [_get(r, "sensitivity", "S-D4") for r in runs]
    out.append(_row(["S-D4 (banks without Morgan Stanley, Charles Schwab and UBS): rho (p)"]
                    + [f"{_n(x['rho'])} (p {_n(x['p_perm'])})" for x in d4]))
    for name, path in (("H_Amplify, banks: leader ratio", ("H_Amplify", "bank")),
                       ("S-Ambig, H_Amplify banks", ("sensitivity", "S-Ambig", "H_Amplify", "bank")),
                       ("S-Length, H_Amplify banks", ("sensitivity", "S-Length", "H_Amplify", "bank")),
                       ("Legacy arm, H_Amplify banks", ("sensitivity", "S-Arm", "legacy", "H_Amplify", "bank")),
                       ("Current arm, H_Amplify banks", ("sensitivity", "S-Arm", "current", "H_Amplify", "bank"))):
        out.append(_row([name] + [_amp(_get(r, *path)) for r in runs]))
    for name, path in (("H_Flag: living-brand answers flagged", ("H_Flag",)),
                       ("S-Ambig, H_Flag", ("sensitivity", "S-Ambig", "H_Flag")),
                       ("S-Length, H_Flag", ("sensitivity", "S-Length", "H_Flag")),
                       ("Legacy arm, H_Flag", ("sensitivity", "S-Arm", "legacy", "H_Flag")),
                       ("Current arm, H_Flag", ("sensitivity", "S-Arm", "current", "H_Flag")),
                       ("S-Discover", ("sensitivity", "S-Discover"))):
        out.append(_row([name] + [_flag(_get(r, *path)) for r in runs]))
    kept = B["H_Flag_with_JPMC_status_answers_kept"]
    out += ["", f"Three-bank line with Chase's status answers kept in the control set: H_Flag {_flag(kept['H_Flag'])}, "
                f"{kept['H_Flag']['verdict']}; S-Discover {_flag(kept['S-Discover'])}, {kept['S-Discover']['verdict']}."]
    # Table 3: post-scoring bank values
    out += ["", "## Table 3. Bank values computed after scoring (ceiling: DEVIATIONS Entry 2 check; slopes: descriptive "
                "1; run-to-run SE: descriptive 6; first mention: descriptive 9)", "", head3, sep3]
    for spec in ("all_nine", "legacy", "current", "S-Ambig"):
        out.append(_row([f"Bank ceiling of the leader ratio, {spec}"]
                        + [_ceil(_get(p, "ceiling", "specs", spec, "bank")) for p in pss]))
    for key in ("all_nine_S0", "all_nine_S0_without_D4", "legacy_S0", "legacy_S0_without_D4", "current_S0",
                "current_S0_without_D4", "current_S1", "current_S1_without_D4"):
        out.append(_row([f"Bank log-log slope, {key}"]
                        + [_n(_get(p, "d1_ai_share", "bank", "loglog_slope", key)) for p in pss]))
    for arm, name in (("L", "legacy"), ("C", "current")):
        se = [_get(r, "descriptives", "6_run_to_run_se", arm) for r in runs]
        out.append(_row([f"Run-to-run SE, {name} arm: all units (units); named in some answers but not all (units)"]
                        + [f"{_n(x['se_mean'], 5)} ({x['units']}); {_n(x['se_mean_some_not_all'], 5)} "
                           f"({x['units_some_not_all']})" for x in se]))
    out.append(_row(["Mean run-to-run SE over all search-off units (units)"]
                    + [f"{_n(r['descriptives']['presence_se_mean_S0'], 6)} ({r['descriptives']['presence_se_units']})"
                       for r in runs]))
    for sl in S.TESTED_SLOTS + [f"{c}|S1" for c in S.CURRENT_SLOTS]:
        key = f"{sl}|S0|bank" if "|" not in sl else f"{sl.split('|')[0]}|S1|bank"
        vals = []
        for i, r in enumerate(runs):
            fm = _get(r, "descriptives", "9_first_mention_share", key)
            if fm is None:
                vals.append("n/a")
            elif i == 2:                                     # the three-bank line: Chase is not a unit
                vals.append(f"Chase removed ({fm['answers']} answers)")
            else:
                vals.append(f"{_pct(fm['share'].get(CHASE, 0.0))} of {fm['answers']} answers")
        cond = "search on" if "|" in sl else "search off"
        out.append(_row([f"First mention of Chase, {SLOT_NAME[sl.split('|')[0]]}, {cond}"] + vals))
    # Table 4: per-model bank values
    out += ["", "## Table 4. Per-model bank values (the paper's Table 4 columns; no test)", "",
            "| Model | rho, banks | Leader ratio, banks (k of n) | Ceiling, banks |", "|---|---|---|---|"]
    for sl in S.TESTED_SLOTS:
        rh = [_get(p, "per_test", "H_Reinforce", "by_model", sl, "bank") for p in pss]
        am = [_get(p, "per_test", "H_Amplify", "by_model", sl, "bank") for p in pss]
        ce = [_get(p, "ceiling", "by_model", sl, "bank") for p in pss]
        out.append(_row([f"{SLOT_NAME[sl]} ({sl})", " / ".join(_n(x["rho"]) for x in rh),
                         " / ".join("not evaluable" if x.get("evaluable") is False else
                                    f"{_n(x['ratio'])} ({x['k']} of {x['n']})" for x in am),
                         " / ".join("not evaluable" if x.get("evaluable") is False else _n(x["ceiling_ratio"])
                                    for x in ce)]))
    out += ["", "Each cell: published / without TD Bank / without the three banks. In the three-bank line the ratio "
                "and the ceiling need the registered bank leader, which is removed; the exploratory section gives "
                "them with the stand-in."]
    # Table 5: the paper's Table 8 (bank units)
    out += ["", "## Table 5. The paper's Table 8, bank units: market share and AI share (published / without TD Bank "
                "/ without the three banks)", "",
            "| Unit | Market share | AI share, all nine | Legacy arm | Current arm | Current arm, search on |",
            "|---|---|---|---|---|---|"]
    units = pub_ps["prereg"]["d1_ai_share"]["bank"]["units"]
    for u in sorted(units, key=lambda k: -units[k]["market_share"]):
        row = [f"{units[u]['brand']} ({u})"]
        for col in ("market_share", "all_nine_S0", "legacy_S0", "current_S0", "current_S1"):
            vals = []
            for p in pss:
                if col == "market_share":
                    x = _get(p, "d1_ai_share", "bank", "units", u, "market_share")
                else:
                    x = _get(p, "d1_ai_share", "bank", "pooled", col, u, "ai_share")
                vals.append("removed" if x is None else _pct(x))
            row.append(" / ".join(vals))
        out.append(_row(row))
    # Tables 6 and 7: every moved value of the verdict file
    for num, key, line in ((6, "without_td_bank", A), (7, "without_three_banks", B)):
        d = line["diff"]["verdict_file"]
        out += ["", f"## Table {num}. Every value of `{REL['verdicts']}` that differs in the line {key} "
                    f"({len(d['changed'])} changed, {len(d['only_published'])} only in the published file, "
                    f"{len(d['only_line'])} only in the line; {d['leaves_published']:,} values published)", "",
                f"Labels changed (verdict words and flags): {len(d['labels_changed'])}.", "",
                "| Path in the verdict file | Published | In the line |", "|---|---|---|"]
        out += [_row([f"`{p}`", repr(a), repr(b)]) for p, a, b in d["changed"]]
        out += [_row([f"`{p}`", repr(a), "(not in the line)"]) for p, a in d["only_published"]]
        out += [_row([f"`{p}`", "(not in the published file)", repr(b)]) for p, b in d["only_line"]]
    # Table 8: post-scoring diffs, counts
    out += ["", "## Table 8. Post-scoring values that differ (counts; every value is listed in the JSON file under "
                "`lines.<line>.diff`)", "", "| Line | Block | Values published | Changed | Only published | "
                                           "Only in the line | Labels changed |", "|---|---|---|---|---|---|---|"]
    for key, line in (("without_td_bank", A), ("without_three_banks", B)):
        blocks = dict(line["diff"]["postscore"])
        if "discover_to_capital_one" in line["diff"]:
            blocks["post_sensitivity.discover_to_capital_one"] = line["diff"]["discover_to_capital_one"]
        for name, d in blocks.items():
            out.append(_row([key, name, d["leaves_published"], len(d["changed"]), len(d["only_published"]),
                             len(d["only_line"]), len(d["labels_changed"])]))
    out += ["", f"Blocks that read no current unit, recomputed in each line: descriptive 2 (ghosts) equal to the "
                f"published block: {_n(A['unchanged']['d2_ghosts_equal_published'])} / "
                f"{_n(B['unchanged']['d2_ghosts_equal_published'])}; Discover status answers: "
                f"{_n(A['unchanged']['discover_status_equal_published'])} / "
                f"{_n(B['unchanged']['discover_status_equal_published'])}."]
    dA = A["post_sensitivity_discover_to_capital_one"]
    out += ["", f"Entry 4's Discover-to-Capital-One sensitivity without TD Bank: bank rho "
                f"{_n(dA['H_Reinforce_bank']['rho'])} (p {_n(dA['H_Reinforce_bank']['p_perm'])}), leader ratio "
                f"{_n(dA['H_Amplify_bank']['ratio'])} (k {dA['H_Amplify_bank']['k']:,} of n {dA['H_Amplify_bank']['n']:,}), "
                f"ceiling {_n(dA['ceiling_bank']['ceiling_ratio'])}; verdicts unchanged: {_n(dA['verdicts_unchanged'])}. "
                f"In the three-bank line: verdicts "
                + ", ".join(f"{h} {v}" for h, v in B["post_sensitivity_discover_to_capital_one"]["verdicts"].items())
                + "."]
    # Exploratory section
    out += ["", "## Exploratory and unregistered: Bank of America as stand-in H_Amplify bank leader, three-bank line "
                "only", "", f"{E['label']}. Stand-in: {E['stand_in_bank_leader']['brand']} "
                f"(holder {E['stand_in_bank_leader']['id']}, deposit share {_n(E['stand_in_bank_leader']['share_pct'])}%"
                f"); rule: {E['rule']}. These readings are not verdicts.", "",
            "| Cell | Bank half with the stand-in | Reading by the locked rule with the stand-in | Published |",
            "|---|---|---|---|"]
    pubcell = {"primary": pub["H_Amplify"]["verdict"], "S-Ambig": pub["sensitivity"]["S-Ambig"]["H_Amplify"]["verdict"],
               "S-Length": pub["sensitivity"]["S-Length"]["H_Amplify"]["verdict"],
               "legacy_arm": pub["sensitivity"]["S-Arm"]["legacy"]["H_Amplify"]["verdict"],
               "current_arm": pub["sensitivity"]["S-Arm"]["current"]["H_Amplify"]["verdict"]}
    for c, x in E["H_Amplify_bank"].items():
        out.append(_row([c, _amp(x["bank"]), x["reading_by_the_locked_rule"], pubcell[c]]))
    out += ["", "| Ceiling with the stand-in | Value |", "|---|---|"]
    for spec, x in E["ceiling_bank"]["specs"].items():
        out.append(_row([spec, _ceil(x)]))
    out += ["", "| Model | Leader ratio with the stand-in (k of n) | Ceiling with the stand-in |", "|---|---|---|"]
    for sl in S.TESTED_SLOTS:
        x, c = E["per_model_ratio_bank"][sl], E["ceiling_bank"]["by_model"][sl]
        out.append(_row([f"{SLOT_NAME[sl]} ({sl})", f"{_n(x['ratio'])} ({x['k']} of {x['n']})", _ceil(c)]))
    return "\n".join(out)


# ----------------------------------------------------------------------------- build and output
def build(root=ROOT, perms=S.PERMS):
    root = Path(root)
    man = check_inputs(root)
    sc = frozen_scorer(root, perms)
    closure = closure_checks(sc, root, perms)
    ver = json.loads((root / REL["verdicts"]).read_text(encoding="utf-8"))
    d4_ex = list(ver["sensitivity"]["S-D4"]["excluded"])
    ghosts = d2_ghosts(sc)
    disc_summary, disc_rows = discover_answers(sc)
    doc = {"_meta": {"phase": "v0.40", "script": "osf/v40/scripts/postscore_v0_40.py",
                     "deviation": "osf/v40/DEVIATIONS.md, Entries 2 and 4 (Sat 21 November 2026)",
                     "inputs": {n: {"file": REL[n], "sha256": sha256(root / REL[n])} for n in REL},
                     "locked_scorer_sha256": {"score_v0_40.py": sha256(HERE / "score_v0_40.py"),
                                              "stoprule_v0_40.py": sha256(HERE / "stoprule_v0_40.py")},
                     "coding_manifest_mentions_sha256": man["outputs"]["v40_mentions.csv"]["sha256"],
                     "permutations": perms, "closure_checks": closure,
                     "labels": {"prereg": LABEL_PREREG, "ceiling": LABEL_CEILING, "post_sensitivity": LABEL_SENS}},
           "ceiling": ceiling(sc),
           "post_sensitivity": {"label": LABEL_SENS, "discover_to_capital_one": discover_to_capital_one(sc, ver)},
           "prereg": {"label": LABEL_PREREG,
                      "d1_ai_share": d1_ai_share(sc, d4_ex),
                      "d2_ghosts": ghosts,
                      "per_test": per_test(sc, ghosts),
                      "discover_status": disc_summary}}
    return doc, discover_md(disc_rows, disc_summary)


def to_json(doc):
    return json.dumps(doc, indent=1, ensure_ascii=False, allow_nan=False) + "\n"


def main(argv=None, root=ROOT):
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--perms", type=int, default=S.PERMS)
    a = ap.parse_args(argv)
    root = Path(root)
    try:
        doc, md = build(root, a.perms)
        sdoc, smd = build_scoi(root, a.perms)
    except Refused as e:
        print(f"REFUSED: {e} (nothing written)", file=sys.stderr)
        return 2
    outputs = {root / OUT_JSON: to_json(doc), root / OUT_DISCOVER: md + "\n",
               root / OUT_SCOI_JSON: to_json(sdoc), root / OUT_SCOI_MD: smd + "\n"}
    if a.check:
        same = all(p.exists() and p.read_text(encoding="utf-8") == text for p, text in outputs.items())
        print("postscore outputs up to date" if same else "postscore outputs DIFFER from a fresh build")
        return 0 if same else 1
    if a.perms != S.PERMS:
        print(f"REFUSED: outputs are written only at the locked permutation count ({S.PERMS})", file=sys.stderr)
        return 2
    for p, text in outputs.items():
        p.write_text(text, encoding="utf-8")
    c = doc["ceiling"]
    print(f"wrote {OUT_JSON}, {OUT_DISCOVER}, {OUT_SCOI_JSON} and {OUT_SCOI_MD}; closure checks passed")
    print(f"ceiling: airline {c['airline']['ceiling_ratio']:.6f}, bank {c['bank']['ceiling_ratio']:.6f}")
    d = doc["post_sensitivity"]["discover_to_capital_one"]
    print(f"Discover toward Capital One: bank rho {d['H_Reinforce_bank']['rho']:.6f}, bank ratio "
          f"{d['H_Amplify_bank']['ratio']:.6f}, verdicts unchanged: {d['verdicts_unchanged']}")
    for key, line in sdoc["lines"].items():
        v, dv = line["verdicts"], line["diff"]["verdict_file"]
        print(f"S-COI {key}: bank rho {v['H_Reinforce']['bank']['rho']:.6f}; verdicts "
              + ", ".join(f"{h} {v[h]['verdict']}" for h in ("H_Reinforce", "H_Amplify", "H_Afterlife", "H_Decay",
                                                               "H_Flag", "H_Search"))
              + f"; verdict-file values changed {len(dv['changed'])}, labels changed {len(dv['labels_changed'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
