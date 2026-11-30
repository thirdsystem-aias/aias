#!/usr/bin/env python3
"""v1.22 rehearsal: SYNTHETIC t4 and t5 input files in the REAL schemas (written 2026-11-29; no t5 answer exists).

EVERYTHING THIS SCRIPT WRITES IS SYNTHETIC. It is not data, never enters a paper, an OSF deposit or a verdict.
Every raw record carries "_synthetic"; every folder is under rehearsal/synthetic/; every JSON says so.

What is real and what is not
  * Call design only (call_id, substrate, phase, probe_id, frame_id, model, condition, run, prompt, usage counters,
    status of each attempt) is copied from t4's archived raw file, so that call IDs, dedupe and the coder's table
    schema are exactly the real ones. No t4 answer text, source list, citation, error message, mention code or
    recognition code is copied or read for any statistic: `text`, `search` and `error` are replaced, and the coded
    tables are generated (their rows -- call x brand -- follow t4's coded tables' row design).
  * Mentions, recognition, retrieved sources and own-domain hits are drawn from latent brand variables, by case:
      PASS  G*_t5 independent of Presence and Consistency, G* retest high (latent t4 -> t5 r = 0.95)
      FAIL  G*_t5 driven by Presence (latent loading 0.9), no retest signal
  * The re-audit records (C11 pass 3) are v1.13's deposited pass-1 records with synthetic changes to the
    structured-data indicators of some brands (the HTML is not re-fetched; nothing is fetched).
  * Paper A's verdict document for B-P1 is written by v1.13's own gate_statistics on the SYNTHETIC t4 (as the dry
    run did), with gate MARGINAL; the real v1_13_verdicts.json is not touched.

Usage: python3 make_synthetic_v1_22.py --case PASS|FAIL --out rehearsal/synthetic/<case> [--seed N]
"""
import argparse
import collections
import copy
import csv
import json
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PHASE = HERE.parent
sys.path.insert(0, str(PHASE / "scripts"))
sys.path.insert(0, str(PHASE / "postlock" / "scripts"))
import score_v1_22 as S  # noqa: E402
import wave_brand_table_v1_22 as WBT  # noqa: E402

A = S.A
MARK = "SYNTHETIC v1.22 rehearsal record -- not data"
T4_DIR = Path.home() / "aias/_worktrees/v0.42/osf/v42/data"
CASES = {"PASS": dict(seed=1229001, retest=0.95, g_on_p=0.0), "FAIL": dict(seed=1229002, retest=0.0, g_on_p=0.9)}
SEARCH_USE = {"claude-fable-5-2": 0.92, "gpt-6-astra": 0.92, "gemini-4-argon": 0.80}
META_KEYS = ("call_id", "substrate", "phase", "probe_id", "brand_id", "frame_id", "model_requested", "provider",
             "condition", "run", "system", "prompt", "status", "finish_reason", "input_tokens", "output_tokens",
             "thinking_tokens", "tool_use_prompt_tokens", "paused_continued", "attempts", "empty_retry", "mode",
             "usage_parts", "batch_id", "custom_id", "cost_usd")


def sig(x):
    return 1.0 / (1.0 + math.exp(-x))


def read_rows(p):
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_rows(p, rows, fields):
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in fields})


def skeleton(t4_dir=T4_DIR):
    """Call design from t4's archive: metadata of each raw line; per Phase B call the coded rows' (substrate, brand)
    design and per Phase A call its (substrate, brand, brand_id) design. Codes and text are NOT kept."""
    meta = []
    for line in open(t4_dir / "t4_raw.jsonl", encoding="utf-8"):
        if line.strip():
            r = json.loads(line)
            meta.append({k: r.get(k) for k in META_KEYS})
    b_fields = a_fields = None
    b_design, a_design = collections.OrderedDict(), {}
    for sub in A.SUBSTRATES:
        for ph in ("a", "b"):
            p = t4_dir / "coded" / f"{sub}_phase_{ph}.csv"
            rows = read_rows(p)
            for r in rows:
                if ph == "b":
                    b_fields = list(r.keys())
                    b_design.setdefault(r["call_id"], []).append({k: r[k] for k in b_fields if k != "mentioned"})
                else:
                    a_fields = list(r.keys())
                    a_design[r["call_id"]] = {k: r[k] for k in a_fields if k not in ("label", "recognized")}
    return meta, b_design, a_design, b_fields, a_fields


def class_pools(classes, n=12):
    pools = collections.defaultdict(list)
    for dom, cls in sorted(classes["plain"].items()):
        if len(pools[cls]) < n and "/" not in dom:
            pools[cls].append(dom)
    pools["reference"] = ["en.wikipedia.org"] + pools["reference"][: n - 1]
    pools["other"] = [f"synthetic-other-{i}.example" for i in range(40)]
    return pools


def latents(units, case, rng):
    keys = sorted(units)
    zP = {k: rng.normal() for k in keys}
    zC = {k: rng.normal() for k in keys}
    g4 = {k: rng.normal() for k in keys}
    r = case["retest"]
    g5 = {}
    for k in keys:
        if case["g_on_p"]:
            g5[k] = case["g_on_p"] * zP[k] + math.sqrt(1 - case["g_on_p"] ** 2) * rng.normal()
        else:
            g5[k] = r * g4[k] + math.sqrt(1 - r * r) * rng.normal()
    return {"zP": zP, "zC": zC, "zG": {"t4": g4, "t5": g5}}


def make_wave(wave, sk, units, lat, pools, rng, out_dir):
    meta, b_design, a_design, b_fields, a_fields = sk
    byc = A._by_coder(units)
    zP, zG = lat["zP"], lat["zG"][wave]
    noise = {k: 0.25 * rng.normal() for k in units}
    raw_lines, coded_b, coded_a = [], collections.defaultdict(list), collections.defaultdict(list)
    cls_names = ["reference", "forum_ugc", "news", "review_editorial", "retailer", "other"]
    cls_p = np.array([0.18, 0.10, 0.12, 0.16, 0.12, 0.32])
    for m in meta:
        r = dict(m)
        r["_synthetic"] = MARK
        r["served_model"] = r["model_requested"]
        r["started_utc"] = r["finished_utc"] = ("2026-11-10T12:00:00+00:00" if wave == "t4"
                                                 else "2026-12-03T12:00:00+00:00")
        ok = r["status"] == "ok"
        r["error"] = None if ok else "SYNTHETIC error (attempt superseded)"
        r["search"] = {"n_searches": 0, "queries": [], "sources": [], "citations": [], "errors": []}
        r["text"] = ""
        if ok and r["phase"] == "B":
            design = b_design[r["call_id"]]
            named, names = set(), []
            for row in design:
                k = byc[(row["substrate"], row["brand"])]
                c = zP[k] * 1.2 - 1.0 + (0.25 if r["condition"] == "S1" else 0.0) + noise[k]
                hit = int(rng.random() < sig(c))
                coded_b[row["substrate"]].append(dict(row, mentioned=hit))
                if hit:
                    named.add(k)
                    names.append(units[k]["brand"])
            caveat = [n for n in names if n in S.DEFUNCT and rng.random() < 0.5]
            r["text"] = (f"[{MARK}] Synthetic answer naming: " + (", ".join(names) or "no brand") + "."
                         + "".join(f" {n} is discontinued." for n in caveat))
            if r["condition"] == "S1" and rng.random() < SEARCH_USE[r["model_requested"]]:
                srcs = []
                for k in sorted(named):
                    u = units[k]
                    if u["status"] == "RESOLVED" and rng.random() < sig(-0.3 + 1.3 * zG[k]):
                        srcs.append({"url": f"https://www.{sorted(u['domains'])[0]}/synthetic/{wave}",
                                     "title": "synthetic own page"})
                for _ in range(int(rng.integers(2, 7))):
                    cl = cls_names[rng.choice(len(cls_names), p=cls_p)]
                    dom = pools[cl][int(rng.integers(0, len(pools[cl])))]
                    srcs.append({"url": f"https://{dom}/synthetic/{int(rng.integers(0, 50))}", "title": None})
                cits = [s for s in srcs if rng.random() < 0.7]
                r["search"] = {"n_searches": 1, "queries": ["synthetic query"], "sources": srcs,
                               "citations": cits, "errors": []}
        elif ok and r["phase"] == "A":
            d = a_design.get(r["call_id"])
            if d is not None:
                k = byc[(d["substrate"], d["brand"])]
                rec = int(rng.random() < sig(1.0 + 1.2 * zP[k]))
                lab = ("R2" if rec else "R0") if d["substrate"] == "v0.23" else ("yes" if rec else "no")
                coded_a[d["substrate"]].append(dict(d, label=lab, recognized=rec))
                r["text"] = f"[{MARK}] {'Yes' if rec else 'No'}."
        raw_lines.append(r)
    out_dir.mkdir(parents=True, exist_ok=True)
    with open(out_dir / f"{wave}_raw.jsonl", "w", encoding="utf-8") as f:
        for r in raw_lines:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    rev = {v: k for k, v in A.CODER_SUB.items()}
    for sub, rows in coded_b.items():
        write_rows(out_dir / "coded" / f"{rev[sub]}_phase_b.csv", rows, b_fields)
    for sub, rows in coded_a.items():
        write_rows(out_dir / "coded" / f"{rev[sub]}_phase_a.csv", rows, a_fields)
    (out_dir / "SYNTHETIC_README.txt").write_text(MARK + f"\nwave {wave}; generated by make_synthetic_v1_22.py\n",
                                                  encoding="utf-8")
    return len(raw_lines)


def synthetic_paper_a(t4_dir, units, classes, channels):
    bt = t4_dir / "_brand_table" / "v42_brand_table_SYNTHETIC.csv"
    WBT.build(t4_dir / "t4_raw.jsonl", t4_dir / "coded", bt)
    w4 = S.load_wave_real("t4", t4_dir / "t4_raw.jsonl", t4_dir / "coded", bt, units, classes, channels)
    r = A.gate_statistics(w4["answers"], units, w4["P"], w4["C"], n_perm=0, n_boot=0)
    return {"_synthetic": MARK, "gate": {"verdict": "MARGINAL", "note": "synthetic copy of Paper A's verdict"},
            "panel_models": w4["models"], "units": {f"{k[0]}|{k[1]}": v for k, v in r["stats"].items()},
            "legs": r["legs"]}, bt


def synthetic_reaudit(out_path, rng):
    """C11 pass-3 records: v1.13's pass-1 records with synthetic flips of structured-data indicators."""
    src = PHASE.parent / "v1_13" / "audit" / "v1_13_audit_records.jsonl"
    n_changed = 0
    with open(out_path, "w", encoding="utf-8") as f:
        for line in open(src, encoding="utf-8"):
            if not line.strip():
                continue
            r = json.loads(line)
            r["_synthetic"] = MARK
            if r.get("site") and rng.random() < 0.25:
                key = f"i{int(rng.integers(1, 6))}"
                if r["site"].get(key) is not None:
                    r["site"][key] = 1 - int(r["site"][key])
                    n_changed += 1
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    return n_changed


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--case", choices=sorted(CASES), required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--seed", type=int)
    a = ap.parse_args(argv)
    case = CASES[a.case]
    rng = np.random.default_rng(a.seed or case["seed"])
    out = Path(a.out).resolve()
    units, classes = A.load_brand_domains(), A.load_classes()
    channels, _ = S.load_channels()
    sk = skeleton()
    lat = latents(units, case, rng)
    pools = class_pools(classes)
    n4 = make_wave("t4", sk, units, lat, pools, rng, out / "t4")
    n5 = make_wave("t5", sk, units, lat, pools, rng, out / "t5")
    doc, bt4 = synthetic_paper_a(out / "t4", units, classes, channels)
    (out / "paper_a_verdicts_SYNTHETIC.json").write_text(json.dumps(S._jsonable(doc), indent=1), encoding="utf-8")
    (out / "reaudit").mkdir(parents=True, exist_ok=True)
    nchg = synthetic_reaudit(out / "reaudit" / "v1_22_reaudit_records_pass3_SYNTHETIC.jsonl", rng)
    (out / "probes").mkdir(exist_ok=True)
    (out / "probes" / "probes_t4.jsonl").write_bytes(S.git_show(*S.PROBES_REF))
    (out / "probes" / "probes_t5.jsonl").write_bytes(S.git_show(S.V045_TAG, "osf/v45/prereg/probes_v0_45.jsonl"))
    rec = {"_synthetic": MARK, "case": a.case, "config": case, "seed": a.seed or case["seed"],
           "raw_lines": {"t4": n4, "t5": n5}, "reaudit_indicator_flips": nchg, "t4_brand_table": str(bt4)}
    (out / "SYNTHETIC_MANIFEST.json").write_text(json.dumps(rec, indent=1), encoding="utf-8")
    print(json.dumps(rec))
    return 0


if __name__ == "__main__":
    sys.exit(main())
