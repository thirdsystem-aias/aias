#!/usr/bin/env python3
"""Rehearsal lane B: schema check (keys and columns only, no values) of the real component outputs that the
Preview scorer will read on the real day, against the synthetic fixture the rehearsal runs on (Synth). Reads no
score into any statistic: only JSON key sets and CSV headers are compared."""
import csv, io, json, re, subprocess, sys, tempfile
from pathlib import Path
WT = Path(__file__).resolve().parents[2]
REPO = "/Users/pablou/aias"
sys.path.insert(0, str(WT / "osf/aias_6_0_preview/scripts")); sys.path.insert(0, str(WT / "osf/aias_6_0_preview/scripts/tests"))
import score_aias_6_0_preview as S  # noqa
import test_score_aias_6_0_preview as T  # noqa

src = (WT / "osf/aias_6_0_preview/scripts/score_aias_6_0_preview.py").read_text()
scorer_keys = set(re.findall(r'\[\s*"([A-Za-z0-9_\.]+)"\s*\]', src)) | set(re.findall(r'\.get\(\s*"([A-Za-z0-9_\.]+)"', src))

def keys(o, acc=None):
    acc = set() if acc is None else acc
    if isinstance(o, dict):
        for k, v in o.items(): acc.add(k); keys(v, acc)
    elif isinstance(o, list):
        for v in o[:50]: keys(v, acc)
    return acc

def gshow(repo, ref, rel):
    r = subprocess.run(["git", "-C", repo, "show", f"{ref}:{rel}"], capture_output=True)
    return r.stdout.decode("utf-8") if r.returncode == 0 else None

REAL = {  # file -> real-day ref (the ones the runbook's --ref names)
    "osf/v42/v42_verdicts.json": "v0.42-scoring-locked",
    "osf/v42/v42_brand_table.csv": "v0.42-scoring-locked",
    "osf/methodology/v1_14/outputs/stage1/stage1_v1_14.json": "origin/v1.14",
    "osf/methodology/v1_14/outputs/stage1/rank_table_t4_v1_14.csv": "origin/v1.14",
    "osf/methodology/v1_12/v112_verdicts.json": "origin/v1.12",
    "osf/methodology/v1_12/v112_unit_table.csv": "origin/v1.12",
    "osf/methodology/v1_13/v1_13_verdicts.json": "origin/v1.13",
    "osf/methodology/v1_13/registries/brand_domains_v1_13.csv": "origin/v1.13",
    "osf/aias_2_0/aias_2_0_profiles.csv": "aias-2-0-data-locked",
    "osf/v41/v41_three_wave_table.csv": "v0.42-scoring-locked",
}
SYN_REF = {"osf/methodology/v1_14/outputs/stage1/stage1_v1_14.json": "v114-scored",
           "osf/methodology/v1_14/outputs/stage1/rank_table_t4_v1_14.csv": "v114-scored",
           "osf/methodology/v1_12/v112_verdicts.json": "v112-scored", "osf/methodology/v1_12/v112_unit_table.csv": "v112-scored",
           "osf/methodology/v1_13/v1_13_verdicts.json": "v113-scored"}
bad = 0
with tempfile.TemporaryDirectory() as tmp:
    syn = T.Synth(tmp, h5_gates=False, stage2=True)
    for rel, ref in REAL.items():
        real = gshow(REPO, ref, rel); sref = SYN_REF.get(rel, "HEAD"); synt = gshow(str(syn.d), sref, rel)
        if synt is None: synt = gshow(str(syn.d), "HEAD", rel)
        if real is None: print(f"MISSING-REAL {ref}:{rel}"); bad += 1; continue
        if synt is None: print(f"(no synthetic counterpart) {rel}"); continue
        if rel.endswith(".csv"):
            rc = set(next(csv.reader(io.StringIO(real)))); sc = set(next(csv.reader(io.StringIO(synt))))
            miss = sorted(sc - rc)
            print(f"{'DRIFT' if miss else 'ok   '} {rel} @ {ref}: synthetic columns missing in real: {miss}  (real has {len(rc)} cols)")
        else:
            rk, sk = keys(json.loads(real)), keys(json.loads(synt))
            miss = sorted((sk & scorer_keys) - rk)
            print(f"{'DRIFT' if miss else 'ok   '} {rel} @ {ref}: scorer-read keys in synthetic but not in real: {miss}")
        bad += bool(miss)
    # Stage 2: the real file does not exist yet; compare the synthetic stub with what score_v1_14.run_stage2 writes
    v114 = gshow(REPO, "origin/v1.14", "scripts/score_v1_14.py")
    s2 = json.loads(gshow(str(syn.d), "v114-scored", "osf/methodology/v1_14/outputs/stage2/stage2_v1_14.json"))
    for k in sorted(keys(s2) & scorer_keys):
        found = f'"{k}"' in v114
        print(f"{'ok   ' if found else 'DRIFT'} stage2 key {k!r} {'is' if found else 'is NOT'} written by score_v1_14.py run_stage2/stage2_core")
        bad += not found
print("SCHEMA_DRIFT_COUNT", bad)
