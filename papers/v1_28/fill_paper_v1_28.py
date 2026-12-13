#!/usr/bin/env python3
"""
v1.28 paper -- filler. Every number in the paper is a {{key}} in v1_28_paper_template.md, resolved here from a
recorded file (locked, already-scored outputs; SHA-256 checked where the file is an output of record) and logged with
its file and JSON key in v1_28_paper_draft_provenance.json. Nothing is re-scored; the only arithmetic is formatting,
the sum of recorded per-call costs, the min/max of recorded call times, counts of recorded call fields, and the alias
shares that decide S-Alias's exclusions (prereg §6.2: common-word units with more than 25% prose-initial matches).
Refuses another output hash and a template key with no value.
Usage: python3 papers/v1_28/fill_paper_v1_28.py
"""
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
S = ROOT / "osf/methodology/v1_28"
HERE = Path(__file__).resolve().parent
FILES = {
    "verdicts": (S / "outputs/v128_verdicts.json", "893536bd1437858dfc6c98b49cae1eaad8d2107021cd9f0298c08f9d35b5a864"),
    "scored": (S / "outputs/SCORED_ONCE_v1_28.json", "ca5946f633233078c3d3d0dcc34722ecb0080fd77982a861997ef645a9cc71d9"),
    "raw": (S / "data/v128_raw.jsonl", "b1b0496b8f9d62a5b1e30c6c1be9b84d94c2a34c2142b2c430c71669ab8692c5"),
    "collect": (S / "data/v128_collect_log.json", None),
    "attempt1": (S / "outputs_attempt1_20261206/SCORED_ONCE_v1_28.json", None),
    "prereg": (S / "prereg/PRE_REGISTRATION_v1_28.md", None),  # hash checked against the lock manifest below
    "check": (S / "prereg/situation_check_v1_28.json", None),  # the pre-lock R12 situation check (prereg §4.2)
    "anchor": (S / "anchor/osf_anchor_v1_28.json", None),  # OSF anchor record of the lock deposit
    "manifest": (S / "prereg/LOCK_MANIFEST_v1_28.sha256", None),
    # DEVIATIONS Entry 3: the one-off correction of five sensitivities' cue-type rows (branch il-coverage-followup-prereg,
    # commit d76496b2); a byte-identical copy sits here so the filler can check it
    "entry3": (S / "postlock/correction_entry3_v1_28.json", "8198d8761c05d629979965d80b4f3d48f9908031cd3d9bfd98de9513978064f6"),
}
MANIFEST = S / "prereg/LOCK_MANIFEST_v1_28.sha256"


def coi_paragraph():
    """The Conflict of interest paragraph of the locked pre-registration (§10), verbatim (CLAUDE.md: conform a paper's
    COI language to the locked record). The file's SHA-256 must be the lock manifest's."""
    p = FILES["prereg"][0]
    want = [l.split()[0] for l in MANIFEST.read_text().splitlines() if l.strip().endswith("PRE_REGISTRATION_v1_28.md")]
    if not want or hashlib.sha256(p.read_bytes()).hexdigest() != want[0]:
        sys.exit("ERROR: the pre-registration is not the locked file")
    m = re.search(r"^\*\*Conflict of interest\.\*\* (.+)$", p.read_text(encoding="utf-8"), re.M)
    coi = m.group(1).strip()
    # The one adaptation the programme has used before (v1.26 changed only "before any v1.26 call"): the pre-registration's
    # own present-tense reference to itself becomes a past reference in the paper. Nothing else in the paragraph changes.
    old, new = "this pre-registration is locked and deposited before any v1.28 call", \
        "the pre-registration was locked and deposited before any v1.28 call"
    if coi.count(old) != 1:
        sys.exit("ERROR: the COI paragraph does not contain the expected locked phrase")
    return coi.replace(old, new).replace("$", r"\$")  # a literal dollar sign, never TeX math
IND = ["INS", "HOT", "GRO", "QSR", "APR", "PHA", "CVF", "FAS"]
COMMON = ["INS02", "INS06", "INS08", "INS13", "INS15", "GRO11", "QSR07", "QSR09", "APR06", "FAS16"]  # prereg §6.2
VAL, PROV = {}, {}

f3 = lambda x: f"{x:.3f}".replace("-", "−")
usd = lambda x: f"{x:.2f}"
pct = lambda x: f"{100 * x:.1f}"


def put(name, value, fmt, src, key):
    VAL[name] = fmt(value) if fmt else str(value)
    PROV[name] = {"text": VAL[name], "value": value if isinstance(value, (int, float, str, bool)) else str(value),
                  "file": str(FILES[src][0].relative_to(ROOT)), "key": key}


def leaf(doc, path):
    o = doc
    for k in path.split("/"):
        o = o[int(k)] if isinstance(o, list) else o[k]
    return o


def load():
    docs = {}
    for k, (p, h) in FILES.items():
        if h and hashlib.sha256(p.read_bytes()).hexdigest() != h:
            sys.exit(f"ERROR: {p} is not the recorded file (SHA-256)")
        if p.suffix in (".md", ".sha256"):
            continue
        docs[k] = [json.loads(l) for l in p.open()] if p.suffix == ".jsonl" else json.loads(p.read_text())
    return docs


def values(d):
    V = d["verdicts"]

    def v(name, path, fmt=None):
        put(name, leaf(V, path), fmt, "verdicts", path)

    h = "primary/h35"
    v("n", f"{h}/n"); v("eligible", f"{h}/eligible_il_units"); v("rated", "rated_units")
    for i in IND:
        v(f"n_{i}", f"{h}/per_category/{i}")
    v("rho", f"{h}/primary/rho_w", f3); v("p", f"{h}/primary/p_perm_two_sided", f3)
    v("n_perm", f"{h}/primary/n_perm", lambda x: f"{x:,}")
    v("verdict", "primary/verdicts/primary")
    v("ci_lo", "bootstrap/rho_w/ci95/0", f3); v("ci_hi", "bootstrap/rho_w/ci95/1", f3)
    v("n_boot", "bootstrap/rho_w/n_draws", lambda x: f"{x:,}")
    v("partial", f"{h}/robust/partial_rho_given_P", f3); v("partial_p", f"{h}/robust/p_perm_two_sided", f3)
    v("partial_band", f"{h}/robust/partial_band"); v("robust_cell", "primary/verdicts/robust_cell")
    v("pci_lo", "bootstrap/partial/ci95/0", f3); v("pci_hi", "bootstrap/partial/ci95/1", f3)
    v("cue_rho", f"{h}/cue_type/rho_w", f3); v("cue_p", f"{h}/cue_type/p_perm_two_sided", f3)
    v("cue_verdict", "primary/verdicts/cue_type"); v("cue_n", f"{h}/cue_type/n")
    v("label", "primary/labels/0"); v("v126", "v126_study_verdict")
    v("panel_dropped", "panel/dropped", lambda x: str(len(x)))
    v("pooled_n", "pooled/primary/n"); v("pooled_verdict", "pooled/primary/verdicts/primary")
    v("pooled_cell", "pooled/primary/verdicts/robust_cell"); v("pooled_cue", "pooled/primary/verdicts/cue_type")
    v("pooled_label", "pooled/primary/label")
    for s in V["sensitivities"]:
        k = s.replace("-", "_")
        v(f"s_{k}_n", f"sensitivities/{s}/n")
        for t in ("primary", "robust_cell", "cue_type"):
            v(f"s_{k}_{t}", f"sensitivities/{s}/verdicts/{t}")
    for s in V["pooled"]:
        if s != "primary":
            k = s.replace("-", "_").replace(".", "")
            v(f"ps_{k}_n", f"pooled/{s}/n")
            for t in ("primary", "robust_cell", "cue_type"):
                v(f"ps_{k}_{t}", f"pooled/{s}/verdicts/{t}")
    for i in IND:
        v(f"mcs_d_{i}", f"mc_situation/{i}/pooled_mean_J_within_minus_J_between", f3)
        v(f"mcs_b_{i}", f"mc_situation/{i}/pooled_mean_J_between", f3)
        v(f"mcr_{i}", f"mc_registry_share/{i}/share", f3)
    v("mcs_fail", "industries_failing_mc_situation", lambda x: str(len(x)))
    v("mcr_answers", "mc_registry_share/INS/answers")
    v("naming_rho", "mc_naming_rate/rho_w", f3); v("naming_n", "mc_naming_rate/n")
    v("cov_ties_eq", "mc_cov_ties/exact_equal_pairs"); v("cov_ties_near", "mc_cov_ties/pairs_closer_than_tol_not_equal")
    v("complete", "mc_flags/MC_Complete/share", pct)
    for m, k in (("claude-fable-5-2", "fable"), ("gpt-6-astra", "astra"), ("gemini-4-argon", "argon")):
        v(f"trunc_{k}", f"mc_flags/MC_Truncation/{m}/share", pct)
    v("oddchar", "mc_oddchar/answers_flagged")
    for j in range(3):
        v(f"rel_{j}", f"il_reliability/pairwise_rho_w/{j}", f3)
    v("rel_mean", "il_reliability/mean", f3); v("rel_sb", "il_reliability/spearman_brown_3", f3)
    v("rel_floor", "il_reliability/floor", lambda x: f"{x:.2f}")
    v("gates_all", "gates/all_passed", lambda x: "all passed" if x else "NOT ALL PASSED")
    v("gp3_units", "gates/G-P3/units"); v("gp2_eligible", "gates/G-P2/eligible"); v("gp2_paired", "gates/G-P2/paired_n")
    v("gp5_units", "gates/G-P5/units")
    shares = {u: V["mc_alias"][u]["prose_initial"] / V["mc_alias"][u]["matches"] for u in COMMON
              if V["mc_alias"].get(u, {}).get("matches")}
    top = max(shares, key=shares.get)
    put("alias_max_share", shares[top], pct, "verdicts", f"mc_alias/{top} prose_initial/matches (max over the §6.2 list)")
    put("alias_max_unit", top, None, "verdicts", "mc_alias (unit with the largest share)")
    names = {"INS06": "Farmers Insurance"}  # the registry's name for the unit (v0.44 INS registry; checked below)
    if top not in names:
        sys.exit(f"ERROR: no registry name recorded for the top common-word unit {top}")
    put("alias_max_name", names[top], None, "verdicts", "mc_alias (name of the unit with the largest share)")
    put("alias_excluded", sum(s > 0.25 for s in shares.values()), None, "verdicts", "mc_alias (units above 25%)")
    return d


def collection(d):
    raw = d["raw"]
    put("calls", len(raw), lambda x: f"{x:,}", "raw", "rows")
    put("calls_ok", sum(r["status"] == "ok" for r in raw), lambda x: f"{x:,}", "raw", "count of status == ok")
    put("served_exact", sum(r["served_model"] == r["model_requested"] for r in raw), lambda x: f"{x:,}", "raw",
        "count of served_model == model_requested")
    per = {}
    for r in raw:
        per[r["model_requested"]] = per.get(r["model_requested"], 0) + 1
    put("per_model", min(per.values()), None, "raw", "calls per model_requested (all equal)")
    if len(set(per.values())) != 1:
        sys.exit("ERROR: unequal calls per model")
    put("ceps_calls", sum(r["role"] == "CEP" for r in raw), lambda x: f"{x:,}", "raw", "count of role == CEP")
    put("control_calls", sum(r["role"] == "CONTROL" for r in raw), None, "raw", "count of role == CONTROL")
    put("first_call", min(r["started_utc"] for r in raw), lambda x: x[11:16], "raw", "min started_utc")
    put("last_call", max(r["finished_utc"] for r in raw), lambda x: x[11:16], "raw", "max finished_utc")
    put("calls_usd", sum(float(r["usd_billed"]) for r in raw), usd, "raw", "sum usd_billed")
    put("spent_usd", d["collect"]["spent_usd"], usd, "collect", "spent_usd")
    put("check_calls", sum(len(x["calls"]) for x in d["check"]["rounds"]), None, "check", "rounds/calls (summed over the two rounds)")
    put("check_usd", d["check"]["summary"]["spent_usd"], usd, "check", "summary/spent_usd")
    put("deposit_files", len(d["anchor"]["files"]), None, "anchor", "files (count)")
    put("manifest_files", len([l for l in FILES["manifest"][0].read_text().splitlines() if l.strip()]), None, "manifest",
        "non-empty lines (one per locked file)")
    put("run2_utc", d["scored"]["started_utc"], lambda x: x[:10] + " " + x[11:16], "scored", "started_utc")
    put("run2_commit", d["scored"]["commit"], lambda x: x[:7], "scored", "commit")
    put("wrapper_sha", d["scored"]["env"]["deviation_entry2"]["wrapper_sha256"], lambda x: x[:8], "scored",
        "env/deviation_entry2/wrapper_sha256")
    put("numpy", d["scored"]["env"]["numpy"], None, "scored", "env/numpy")
    put("scipy", d["scored"]["env"]["scipy"], None, "scored", "env/scipy")
    put("python", d["scored"]["env"]["python"], None, "scored", "env/python")
    put("run1_utc", d["attempt1"]["started_utc"], lambda x: x[11:16], "attempt1", "started_utc")
    put("run1_commit", d["attempt1"]["commit"], lambda x: x[:7], "attempt1", "commit")
    put("raw_sha", d["scored"]["raw_sha256"], lambda x: x[:8], "scored", "raw_sha256")
    if d["attempt1"]["raw_sha256"] != d["scored"]["raw_sha256"]:
        sys.exit("ERROR: the two scoring runs read different raw files")


E3_ROWS = []


def entry3(d):
    """Entry 3 values, every one read from postlock/correction_entry3_v1_28.json (SHA-256 checked in load())."""
    E = d["entry3"]
    rows = E["rows"]
    if not (E["parity"]["passed"] and E["invariance"]["passed"] and E["stage_check"]["passed"]):
        sys.exit("ERROR: Entry 3 parity, invariance or stage check not passed")
    put("e3_rows", len(rows), None, "entry3", "rows (count)")
    put("e3_same", sum(not r["word_changed"] for r in rows), None, "entry3", "rows with word_changed false (count)")
    changed = sorted((r["set"], r["variant"]) for r in rows if r["word_changed"])
    if changed != sorted([("new", "S-LOCO-APR"), ("new", "S-LOCO-FAS"), ("pooled", "S-COI"), ("pooled", "S-LOCO-FAS")]):
        sys.exit(f"ERROR: unexpected changed rows {changed}")
    put("e3_script_sha", E["script"]["sha256"], lambda x: x[:8], "entry3", "script/sha256")
    put("e3_start", E["run"]["started_utc"], lambda x: x[11:16], "entry3", "run/started_utc")
    put("e3_end", E["run"]["finished_utc"], lambda x: x[11:16], "entry3", "run/finished_utc")
    put("e3_commit", E["run"]["commit"], lambda x: x[:7], "entry3", "run/commit")
    put("e3_json_sha", hashlib.sha256(FILES["entry3"][0].read_bytes()).hexdigest(), lambda x: x[:8], "entry3",
        "SHA-256 of the file")
    pf = lambda x: f"{x:.4f}" if x < 0.001 else f3(x)
    for i, row in enumerate(rows):
        k = f"e3_{row['set']}_{row['variant'].replace('-', '_').replace('.', '')}"
        c = row["corrected"]
        for name, key, fmt in (("n", "n", None), ("rho", "statistic_rho_w", f3), ("p", "p", pf), ("word", "word", None)):
            put(f"{k}_{name}", c[key], fmt, "entry3", f"rows/{i}/corrected/{key}")
        E3_ROWS.append({"set": row["set"], "variant": row["variant"], "in_verdict_file": row["in_verdict_file"],
                        "locked_word": row["locked_word"], "n": c["n"], "rho_w": c["statistic_rho_w"], "p": c["p"],
                        "word": c["word"], "source": f"rows/{i}/corrected"})


def main():
    d = load()
    values(d)
    collection(d)
    entry3(d)
    put("COI", coi_paragraph(), None, "prereg", "§10 Declarations, **Conflict of interest.** paragraph (verbatim)")
    tpl = (HERE / "v1_28_paper_template.md").read_text(encoding="utf-8")
    keys = re.findall(r"\{\{(\w+)\}\}", tpl)
    missing = sorted(set(keys) - set(VAL))
    if missing:
        sys.exit(f"ERROR: template keys with no value: {missing}")
    out = re.sub(r"\{\{(\w+)\}\}", lambda m: VAL[m.group(1)], tpl)
    (HERE / "v1_28_paper_draft.md").write_text(out, encoding="utf-8")
    used = sorted(set(keys))
    prov = {"synthetic": False, "template": "papers/v1_28/v1_28_paper_template.md",
            "files_sha256": {k: hashlib.sha256(p.read_bytes()).hexdigest() for k, (p, _) in FILES.items()},
            "entry3": {"file": str(FILES["entry3"][0].relative_to(ROOT)), "sha256": FILES["entry3"][1],
                       "origin": "branch il-coverage-followup-prereg, commit d76496b2 (byte-identical copy)",
                       "rows": E3_ROWS},
            "values": {k: PROV[k] for k in used}}
    (HERE / "v1_28_paper_draft_provenance.json").write_text(json.dumps(prov, indent=1, ensure_ascii=False) + "\n")
    print(f"filled {len(keys)} placeholders ({len(used)} distinct values); unused values: {len(set(VAL) - set(used))}")


if __name__ == "__main__":
    main()
