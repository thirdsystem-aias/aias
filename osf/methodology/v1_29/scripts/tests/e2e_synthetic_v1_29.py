#!/usr/bin/env python3
"""e2e_synthetic_v1_29.py -- end-to-end dry run of score_v1_29.score on synthetic inputs (no coder, no network).

Built from Paper A's coded answers: P0 = Paper A's answers of each CEP; P1 = Paper A's answers of the matching CEP
(SB-<id> <-> <id>) with the brand set changed by one registry brand in 15% of answers (seed 7); C0 = Paper A's controls.
The probe file and the placeholder set are the dry-run files of the set builder (dryrun/). A set anchor dated before the
first call is written, so no VOID condition holds. v1.19's split codes are reduced to 4 in this process (time); the
real analysis uses all 64. Writes OUT/_score/v129_verdicts.json and v129_unit_table.csv; with --record PATH also a
short summary record. Usage: python e2e_synthetic_v1_29.py OUT_DIR [--record PATH]"""
import argparse
import csv
import json
import random
import shutil
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import score_v1_29 as S  # noqa: E402

A, B = S.A, S.B
V = S.V129


def build_inputs(out):
    out = Path(out)
    shutil.rmtree(out, ignore_errors=True)
    (out / "coded").mkdir(parents=True)
    probes_path = V / "dryrun/probes_v1_29_dryrun.jsonl"
    probes = S.load_probes(probes_path)
    psha = S.sha256_file(probes_path)
    rows_a, registry = A.read_coded(S.A_CODED)
    named = {}
    for r in rows_a:
        k = (r["substrate"], r["model"], r["probe_id"], r["run"])
        named.setdefault(k, set())
        if r["mentioned"]:
            named[k].add(r["brand"])
    rng = random.Random(7)
    settings = A._acquire().SETTINGS
    raw, ment = [], []
    for p in probes:
        for m in S.MODELS:
            for run in (1, 2, 3):
                src = p["paper_a_probe_id"] if p["arm"] in ("P0", "C0") else p["cep_id"][3:]
                k = (p["substrate"], m, src, run)
                if k not in named:
                    continue
                brands = set(named[k])
                if p["arm"] == "P1" and rng.random() < 0.15:
                    brands ^= {rng.choice(sorted(registry[p["substrate"]]))}
                cid = f"{p['substrate']}|{p['probe_id']}|{m}|S0|{run}"
                raw.append({"phase": "v1.29", "call_id": cid, "arm": p["arm"], "substrate": p["substrate"],
                            "probe_id": p["probe_id"], "model_requested": m, "served_model": m, "condition": "S0",
                            "run": run, "prompt": p["prompt"], "text": "synthetic answer", "status": "ok",
                            "error": None, "finish_reason": "stop", "settings": settings, "probes_sha256": psha,
                            "started_utc": "2026-12-19T07:00:00+00:00", "finished_utc": "2026-12-19T07:00:01+00:00"})
                for b in sorted(registry[p["substrate"]]):
                    ment.append({"call_id": cid, "substrate": p["substrate"], "probe_id": p["probe_id"], "model": m,
                                 "run": run, "brand": b, "mentioned": int(b in brands)})
    rp = out / "v129_raw.jsonl"
    rp.write_text("".join(json.dumps(r) + "\n" for r in raw))
    with open(out / "coded/v112_mentions.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=A.MENTION_FIELDS)
        w.writeheader()
        w.writerows(ment)
    shutil.copy(S.A_CODED / "registry_v1_12.json", out / "coded/registry_v1_12.json")
    arec = json.loads((S.A_CODED / "coding_record_v1_12.json").read_text())
    (out / "coded/coding_record_v1_29.json").write_text(json.dumps({"raw_sha256": S.sha256_file(rp),
                                                                    "paper_a_record": arec}))
    setd = json.loads((V / "dryrun/parallel_set_v1_29_dryrun.json").read_text())
    setd["probes_sha256"] = psha
    (out / "set.json").write_text(json.dumps(setd))
    (out / "set_anchor.json").write_text(json.dumps({"probes_sha256": psha,
                                                     "osf_verified_utc": "2026-12-18T12:00:00+00:00"}))
    return rp, probes_path, len(raw)


def run(out, codes=(0, 2, 4, 6)):
    saved = B.split_codes
    B.split_codes = lambda: list(codes)
    try:
        rp, probes_path, n = build_inputs(out)
        t0 = time.time()
        doc = S.score(rp, Path(out) / "coded", Path(out) / "_score", n_perm=199, n_boot=199, probes_path=probes_path,
                      set_path=Path(out) / "set.json", set_anchor_path=Path(out) / "set_anchor.json", locked_h32=False,
                      coded_sq_dir=Path(out) / "coded")   # S8 path: the synthetic answers hold no typographic quote
        return doc, n, round(time.time() - t0, 1)
    finally:
        B.split_codes = saved


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--record")
    a = ap.parse_args()
    doc, n, secs = run(a.out)
    su = doc["tests"]["H32b_SameUniverse"]
    rec = {"phase": "v1.29", "kind": "end-to-end scorer dry run on synthetic inputs (no model, no coder)",
           "split_codes_used": [0, 2, 4, 6], "raw_records": n, "seconds": secs, "verdicts": doc["verdicts"],
           "headline": doc["headline"], "reading_cell": doc["reading_cell"],
           "delta_a": su["delta_a"], "label_not_a_verdict": su.get("label_not_a_verdict"),
           "delta_a_ci90": (su.get("bootstrap") or {}).get("ci90_delta_a"),
           "VOID": {k: v for k, v in doc["VOID"].items() if k != "probes_lacking_two_models"},
           "MC_Complete_share": doc["MC"]["MC_Complete"]["share"],
           "MC_Situation": {x: doc["MC_Situation"][x]["passed"] for x in ("P0", "P1")},
           "sensitivities_changed": doc["sensitivities"]["changed"], "tie_sensitive": doc["sensitivities"]["tie_sensitive"],
           "descriptive_keys": sorted(doc["descriptives"]), "environment": doc["environment"],
           "scorer_sha256": doc["inputs"]["scorer_sha256"]}
    print(json.dumps(rec, indent=1)[:2500])
    if a.record:
        Path(a.record).write_text(json.dumps(rec, indent=1) + "\n")


if __name__ == "__main__":
    main()
