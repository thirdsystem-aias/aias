#!/usr/bin/env python3
"""inputs_t1_t3_v1_30.py: v1.30 input manifest, part 2 (DRAFT r2). Hashes and structure only.

Closes r1's OPEN item 1. It pins, to a commit, a path, a git blob id and a SHA-256:
  * every raw Phase A and Phase B file of t1, t2 and t3 that the locked v0.41 loading path
    (`score_v41.load_wave`, tag v0.41-scoring-locked = 119a8b9) reads, plus the files gate G5
    recounts (v0.19 `phase_b_responses.jsonl`, v0.23 `v23_phase_b_raw.json`);
  * the helper modules that path imports (score_v0_31, score_v33, score_v20/21/22 and the two
    content modules they import) and the three registries it reads; score_v22 is also the
    v0.22 certified matcher of gate G8;
  * the t4 and t5 Phase A coded tables that S-P reads for recognition (published; the S-Q
    copies are checked equal to them by hash);
  * the v0.32 records the V32 arm relies on beyond r1's pins: its scorer (slot order of
    counts_A and counts_B), its acquisition runner (the `recognized` labels) and its registry;
  * two verdict files read ONLY for manipulation-check counts (S-S1's "search rarely used" flag
    from MC_Search; G5 support from MC_Complete and MC_Served), and v0.45's J1 judge record cited
    beside S-P.
It checks by script that each t1, t2 and t3 file is byte-identical (same blob) where v0.34 (t2),
v0.41's acquisition lock (t3) and AIAS 2.0's data lock (the three AIAS 2.0 rounds) recorded it,
so one set of pins serves v0.34, v0.41 and AIAS 2.0. Records on untagged commits are copied into
prereg/imported/ with `--import` and checked byte for byte on every run.

Blindness (v1.30 section 12): no value column is read. The script reads headers, identifier
columns (model, frame, frame_id, probe_id, slot, brand names), row and line counts, JSON keys and
hashes. It never reads `mentioned`, `recognized`, `r_level`, `brand_mentions` values, counts,
pi, phi, C_P or P, and never matches answer text. No network, no model.

Usage:
  python3 inputs_t1_t3_v1_30.py [--repo /Users/pablou/aias] [--out inputs_t1_t3_v1_30.json] [--import]
"""
import argparse
import csv
import hashlib
import io
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
IMPORTED = HERE / "imported"
T13 = "v0.41-scoring-locked"           # 119a8b9: the locked v0.41 loading path and its inputs
BASE = {"t1": "osf", "t2": "osf/v34/data", "t3": "osf/v41/data"}
V23 = {"t1": "osf/v23/data", "t2": "osf/v34/data/v23", "t3": "osf/v41/data/v23"}
SUBS = ("19", "20", "21", "22", "23")
L6 = ["claude-opus-4-5", "claude-sonnet-4-5", "gpt-4o", "gpt-4o-mini", "gemini-2.5-flash", "gemini-2.5-flash-lite"]
# Where else each wave's files were recorded (same blob expected): label -> ref
ALSO = {"t1": {"v0.34 (342171d)": "342171d", "AIAS 2.0 data lock": "aias-2-0-data-locked"},
        "t2": {"v0.34 (342171d)": "342171d", "AIAS 2.0 data lock": "aias-2-0-data-locked"},
        "t3": {"v0.41 acquisition lock": "v0.41-acquisition-locked", "AIAS 2.0 data lock": "aias-2-0-data-locked"}}


def raw_files(w):
    b, v = BASE[w], V23[w]
    out = [(f"{w}_v19_phase_a_results", f"{b}/v19/phase_a_results.csv"),
           (f"{w}_v19_phase_b_results", f"{b}/v19/phase_b_results.csv"),
           (f"{w}_v19_phase_b_responses", f"{b}/v19/phase_b_responses.jsonl")]
    for s in ("20", "21", "22"):
        out += [(f"{w}_v{s}_phase_a_results", f"{b}/v{s}/phase_a_results.csv"),
                (f"{w}_v{s}_phase_b_results", f"{b}/v{s}/phase_b_results.csv")]
    out += [(f"{w}_v23_phase_a_scored", f"{v}/v23_phase_a_scored.json"),
            (f"{w}_v23_phase_b_scored", f"{v}/v23_phase_b_scored.json"),
            (f"{w}_v23_phase_b_raw", f"{v}/v23_phase_b_raw.json")]
    return out


# (label, ref, path, role)
PINNED = []
for _w in ("t1", "t2", "t3"):
    PINNED += [(lab, T13, p, f"{_w} raw (v0.41 loading path)") for lab, p in raw_files(_w)]
PINNED += [
    ("loader_score_v41", T13, "osf/v41/scripts/score_v41.py", "v0.41 loading path (load_wave)"),
    ("helper_score_v0_31", T13, "scripts/score_v0_31.py", "imported by load_wave (counts extractors, PANEL)"),
    ("helper_score_v33", T13, "scripts/score_v33.py", "imported by load_wave (RECON_CFG, recognition)"),
    ("matcher_score_v20", T13, "scripts/score_v20.py", "certified matcher v0.20"),
    ("matcher_score_v21", T13, "scripts/score_v21.py", "certified matcher v0.21"),
    ("matcher_score_v22", T13, "scripts/score_v22.py", "certified matcher v0.22 (also gate G8)"),
    ("content_v0_31", T13, "prereg/v0_31_cpc_baseline_content.py", "imported by score_v0_31"),
    ("content_v0_33", T13, "prereg/v0_33_provider_asymmetry_content.py", "imported by score_v33"),
    ("registry_v0_20", T13, "prereg/v0_20_registry.json", "registry read by the v0.20 matcher path"),
    ("registry_v0_21", T13, "prereg/v0_21_registry.json", "registry read by the v0.21 matcher path"),
    ("registry_v0_22", T13, "prereg/v0_22_automotive_content.py", "registry read by the v0.22 matcher path and G8"),
]
for _s in SUBS:
    PINNED += [(f"t4_phase_a_coded_v{_s}", "v0.42-scoring-locked", f"osf/v42/data/coded/v{_s}_phase_a.csv",
                "S-P recognition at t4"),
               (f"t5_phase_a_coded_v{_s}", "v0.45-scoring-locked", f"osf/v45/data/coded/v{_s}_phase_a.csv",
                "S-P recognition at t5")]
PINNED += [
    ("v032_scorer", "e500894", "scripts/score_v32.py", "record: SLOTS order of counts_A and counts_B"),
    ("v032_registry", "e500894", "registries/v0_32_registry.json", "record: v0.32's own name list"),
    ("v032_acquisition_runner", "e28c456", "scripts/run_acquisition_v32.py", "record: `recognized` labels (parse_yes_no)"),
    ("t4_verdicts_mc_only", "v0.42-scoring-locked", "osf/v42/v42_verdicts.json",
     "read ONLY manipulation_checks.MC_Search (S-S1 flag); MC_Complete/MC_Served counts were read for G5"),
    ("t5_verdicts_mc_only", "v0.45-scoring-locked", "osf/v45/v45_verdicts.json",
     "read ONLY manipulation_checks_t5.MC_Search (S-S1 flag); MC_Complete/MC_Served counts were read for G5"),
    ("t5_judge_J1_record", "v0.45-scoring-locked", "osf/v45/data/judge_parity_J1_v0_45.json",
     "record cited beside S-P (v0.23 recognition judge at t5); not read by the scorer"),
]
IMPORT = {"v032_scorer": "v32_score_v32.py", "v032_registry": "v32_registry_v0_32.json",
          "v032_acquisition_runner": "v32_run_acquisition_v32.py"}
SQ_PHASE_A = {f"t4_phase_a_coded_v{s}": ("v0.45-scored", f"osf/v45/sensitivity/t4_SQ/coded/v{s}_phase_a.csv") for s in SUBS}
SQ_PHASE_A.update({f"t5_phase_a_coded_v{s}": ("v0.45-scored", f"osf/v45/sensitivity/out/coded_t5/v{s}_phase_a.csv")
                   for s in SUBS})
V42_FRAME_IDS = "v0.42-scoring-locked"   # coded Phase B files carry (probe_id, frame_id)


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True).stdout


def blob_id(repo, ref, path):
    r = subprocess.run(["git", "-C", str(repo), "rev-parse", "-q", "--verify", f"{ref}:{path}"],
                       capture_output=True)
    return r.stdout.decode().strip() if r.returncode == 0 else None


def blob(repo, ref, path):
    data = git(repo, "show", f"{ref}:{path}")
    return {"ref": ref, "commit": git(repo, "rev-parse", f"{ref}^{{commit}}").decode().strip(), "path": path,
            "blob": git(repo, "rev-parse", f"{ref}:{path}").decode().strip(),
            "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)}, data


def rows(data):
    return list(csv.DictReader(io.StringIO(data.decode("utf-8"))))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default="/Users/pablou/aias")
    ap.add_argument("--out", default=str(HERE / "inputs_t1_t3_v1_30.json"))
    ap.add_argument("--import", dest="do_import", action="store_true")
    a = ap.parse_args()
    repo = Path(a.repo)
    inputs, data, checks, counts = [], {}, {}, {}
    for label, ref, path, role in PINNED:
        rec, raw = blob(repo, ref, path)
        rec.update(label=label, role=role)
        inputs.append(rec)
        data[label] = raw

    # 1. same blob where v0.34, v0.41's acquisition lock and AIAS 2.0 recorded each t1-t3 file
    same = {}
    for w in ("t1", "t2", "t3"):
        for label, path in raw_files(w):
            mine = next(i["blob"] for i in inputs if i["label"] == label)
            for name, ref in ALSO[w].items():
                other = blob_id(repo, ref, path)
                same[f"{label}@{name}"] = other == mine
    checks["t1_t3_same_blob_at_v034_v041acq_aias20"] = all(same.values())
    counts["same_blob_detail_failures"] = [k for k, v in same.items() if not v]

    # 2. structure of the t1-t3 raw files (identifier columns and counts only)
    t13 = {}
    v42_frames = {}
    for s in SUBS:
        r = rows(git(repo, "show", f"{V42_FRAME_IDS}:osf/v42/data/coded/v{s}_phase_b.csv"))
        v42_frames[s] = sorted({x["frame_id"] for x in r})
        if not all(x["probe_id"] for x in r):
            checks[f"v42_probe_ids_present_v{s}"] = False
    for w in ("t1", "t2", "t3"):
        rec = {}
        pb19 = rows(data[f"{w}_v19_phase_b_results"])
        rec["v19_parsed_rows"] = len(pb19)
        rec["v19_parsed_cells_per_model_frame"] = sorted(set(Counter((x["panel_model"], x["frame"]) for x in pb19).values()))
        rec["v19_frames_equal_v42"] = sorted({x["frame"] for x in pb19}) == v42_frames["19"]
        rec["v19_models_equal_L6"] = sorted({x["panel_model"] for x in pb19}) == sorted(L6)
        lines = [json.loads(x) for x in data[f"{w}_v19_phase_b_responses"].decode("utf-8").splitlines() if x.strip()]
        rec["v19_responses_lines"] = len(lines)
        rec["v19_responses_per_model"] = sorted(set(Counter(o.get("panel_model") for o in lines).values()))
        rec["v19_responses_frames_per_model"] = sorted({len({o.get("frame") for o in lines if o.get("panel_model") == m}) for m in L6})
        rec["v19_brands"] = len({x["brand"] for x in pb19})
        for s in ("20", "21", "22"):
            pb = rows(data[f"{w}_v{s}_phase_b_results"])
            pa = rows(data[f"{w}_v{s}_phase_a_results"])
            rec[f"v{s}_phase_b_rows"] = len(pb)
            rec[f"v{s}_phase_b_per_model"] = sorted(set(Counter(x["model"] for x in pb).values()))
            rec[f"v{s}_frames_equal_v42"] = sorted({x["frame_id"] for x in pb}) == v42_frames[s]
            rec[f"v{s}_distinct_model_frame"] = len({(x["model"], x["frame_id"]) for x in pb})
            rec[f"v{s}_models_equal_L6"] = sorted({x["model"] for x in pb}) == sorted(L6)
            rec[f"v{s}_phase_a_rows"] = len(pa)
            rec[f"v{s}_phase_a_brands"] = len({x["brand"] for x in pa})
        sb = json.loads(data[f"{w}_v23_phase_b_scored"])
        sa = json.loads(data[f"{w}_v23_phase_a_scored"])
        raw23 = json.loads(data[f"{w}_v23_phase_b_raw"])
        rec["v23_scored_n"] = len(sb)
        rec["v23_scored_per_model"] = sorted(set(Counter(x.get("model_id") for x in sb).values()))
        rec["v23_probes_equal_v42"] = sorted({x.get("probe_id") for x in sb}) == v42_frames["23"]
        rec["v23_brand_ids"] = len(sb[0]["brand_mentions"])     # keys only
        rec["v23_raw_n"] = len(raw23)
        rec["v23_phase_a_scored_n"] = len(sa)
        t13[w] = rec
        ok = (rec["v19_parsed_rows"] == 16 * 6 * 6 and rec["v19_parsed_cells_per_model_frame"] == [16]
              and rec["v19_frames_equal_v42"] and rec["v19_models_equal_L6"] and rec["v19_responses_lines"] == 36
              and rec["v19_responses_per_model"] == [6] and rec["v19_responses_frames_per_model"] == [6]
              and rec["v19_brands"] == 16
              and all(rec[f"v{s}_phase_b_rows"] == 36 and rec[f"v{s}_phase_b_per_model"] == [6]
                      and rec[f"v{s}_frames_equal_v42"] and rec[f"v{s}_distinct_model_frame"] == 36
                      and rec[f"v{s}_models_equal_L6"] and rec[f"v{s}_phase_a_rows"] == 144
                      and rec[f"v{s}_phase_a_brands"] == 24 for s in ("20", "21", "22"))
              and rec["v23_scored_n"] == 36 and rec["v23_scored_per_model"] == [6] and rec["v23_probes_equal_v42"]
              and rec["v23_brand_ids"] == 24 and rec["v23_raw_n"] == 36 and rec["v23_phase_a_scored_n"] == 144)
        checks[f"{w}_raw_structure"] = bool(ok)
    counts["t1_t3_raw"] = t13
    counts["v42_frame_ids"] = v42_frames

    # 3. t4/t5 Phase A coded tables: one row per (unit, model), S0 run 1; S-Q copies equal by hash
    pa = {}
    for label, (ref, path) in SQ_PHASE_A.items():
        mine = next(i for i in inputs if i["label"] == label)
        r = rows(data[label])
        pa[label] = {"rows": len(r), "cond_run": sorted({(x["condition"], x["run"]) for x in r}),
                     "per_unit_model": sorted(set(Counter((x["brand"], x["model"]) for x in r).values())),
                     "columns": list(r[0].keys())}
        checks[f"{label}_one_row_per_unit_model_S0_run1"] = (
            pa[label]["cond_run"] == [("S0", "1")] and pa[label]["per_unit_model"] == [1])
        checks[f"{label}_SQ_copy_same_blob"] = blob_id(repo, ref, path) == mine["blob"]
    counts["phase_a_coded"] = pa

    # 4. v0.32: registry names equal the v0.22 registry names; scorer SLOTS; verdict key structure
    reg32 = json.loads(data["v032_registry"])
    names32 = sorted(b["name"] for c in reg32["cells"].values() for b in c["brands"])
    v22src = data["registry_v0_22"].decode("utf-8")
    checks["v032_registry_24_names"] = len(names32) == 24
    checks["v032_registry_names_in_v022_registry_source"] = all(n in v22src for n in names32)
    checks["v032_scorer_SLOTS_order"] = ('SLOTS = ["claude_opus", "claude_sonnet", "gpt_4o", "gpt_4o_mini",\n'
                                         '         "gemini_flash", "gemini_flash_lite"]') in data["v032_scorer"].decode()
    checks["v032_runner_parse_yes_no"] = "def parse_yes_no" in data["v032_acquisition_runner"].decode()

    # 5. the two verdict files: only the manipulation-check keys the scorer reads exist
    v42 = json.loads(data["t4_verdicts_mc_only"])
    v45 = json.loads(data["t5_verdicts_mc_only"])
    fields = {"flag_search_rarely_used", "s1_answered_calls", "share", "with_search"}
    checks["mc_search_t4_keys"] = all(set(v42["manipulation_checks"]["MC_Search"][m]) >= fields
                                      for m in ("claude-fable-5-2", "gpt-6-astra", "gemini-4-argon"))
    checks["mc_search_t5_keys"] = all(set(v45["manipulation_checks_t5"]["MC_Search"][m]) >= fields
                                      for m in ("claude-fable-5-2", "gpt-6-astra", "gemini-4-argon"))

    # 6. imported copies (records on untagged commits)
    imported = []
    if a.do_import:
        IMPORTED.mkdir(exist_ok=True)
        for label, name in IMPORT.items():
            (IMPORTED / name).write_bytes(data[label])
    for label, name in IMPORT.items():
        p = IMPORTED / name
        here = p.read_bytes() if p.exists() else None
        imported.append({"file": f"prereg/imported/{name}", "label": label,
                         "sha256": hashlib.sha256(data[label]).hexdigest(),
                         "present": here is not None, "equals_source": here == data[label]})
    checks["imported_copies_present_and_equal"] = all(i["present"] and i["equals_source"] for i in imported)

    # 7. r1's manifest still verifies (every pinned blob re-hashed)
    r1 = json.loads((HERE / "inputs_v1_30.json").read_text())
    bad = []
    for rec in r1["inputs"] + r1["tie_errata_drafts"]["files"]:
        if hashlib.sha256(git(repo, "show", f"{rec['commit']}:{rec['path']}")).hexdigest() != rec["sha256"]:
            bad.append(rec["path"])
    for rec in r1["imported"]:
        if hashlib.sha256((HERE.parent / rec["file"]).read_bytes()).hexdigest() != rec["sha256"]:
            bad.append(rec["file"])
    checks["r1_manifest_reverified"] = not bad
    counts["r1_manifest_failures"] = bad

    out = {"script": "inputs_t1_t3_v1_30.py (v1.30 DRAFT r2)",
           "blindness": "hashes, identifier columns, row counts and JSON keys only; no value column read",
           "inputs": inputs, "imported": imported, "counts": counts, "checks": checks}
    Path(a.out).write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n")
    bad = [k for k, v in checks.items() if v is not True]
    print(f"inputs: {len(inputs)} pinned, {len(imported)} imported copies; r1 manifest re-verified: "
          f"{checks['r1_manifest_reverified']}")
    print("checks:", len(checks), "| not passing:", bad if bad else "none")
    print("wrote", a.out)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
