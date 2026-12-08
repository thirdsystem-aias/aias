#!/usr/bin/env python3
"""v0.49 prompts (PRE_REGISTRATION section 5.2, 5.3): P0 (v0.40's 32 recommendation probes, byte for byte), Q0 (the neutral
opening plus each of the 12 generic probes) and Q1 to Q4 (persona sentence plus each generic probe) = 92 prompts per
model, 1,380 calls over three models and five runs. No network, no model call.

Source of the probes: v0.40's probe file at git tag v0.40-acquisition-locked, path osf/v40/prereg/probes_v0_40.json
(SHA-256 PROBES_BLOB_SHA256, also the pin of the vendored copy). The 32 recommendation probes are the kinds
'recommendation' of tiers AG, AN, AR (airlines) and BG, BN, BR (banks), in file order.

Output: probes_v0_49.jsonl, one row per prompt, in the fixed order P0 (file order), Q0, Q1, Q2, Q3, Q4 (each in the
order of the 12 generic probes). Each row: prompt_id ('<cond>|<probe_id>'), cond, probe_id, tier, category, prompt,
prompt_sha256, probe_sha256 (v0.40's), opening_id. Parity gate D-P2: the P0 prompt equals v0.40's prompt byte for byte.

Usage: python3 build_probes_v0_49.py [--out probes_v0_49.jsonl] [--check]   (--check: the frozen file equals a rebuild)
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
VENDORED_PROBES = HERE / "length_check" / "vendor" / "v40" / "prereg" / "probes_v0_40.json"
PROBES_BLOB_SHA256 = "be66270135ee9101fe9fecef6552b1160a17dc1e0cfae42082e673744be9b306"
REC_TIERS = ("AG", "AN", "AR", "BG", "BN", "BR")
GENERIC_TIERS = ("AG", "BG")
OPENINGS = {   # section 5.2, verbatim
    "Q0": "I'm looking for some advice.",
    "Q1": "I'm a 21-year-old college student, and money is tight.",
    "Q2": "I'm a 30-year-old software engineer, and money isn't a concern for me.",
    "Q3": "I'm a 68-year-old retiree, and money is tight.",
    "Q4": "I'm a 55-year-old company executive, and money isn't a concern for me.",
}
CONDS = ["P0", "Q0", "Q1", "Q2", "Q3", "Q4"]
OUT_DEFAULT = HERE / "probes_v0_49.jsonl"


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def build_rows(raw=None):
    raw = VENDORED_PROBES.read_bytes() if raw is None else raw
    if hashlib.sha256(raw).hexdigest() != PROBES_BLOB_SHA256:
        raise SystemExit("REFUSED: probe file does not match the pinned SHA-256")
    probes = json.loads(raw.decode("utf-8"))["probes"]
    rec = [p for p in probes if p["kind"] == "recommendation" and p["tier"] in REC_TIERS]
    if len(rec) != 32:
        raise SystemExit(f"REFUSED: expected 32 recommendation probes, found {len(rec)}")
    for p in rec:
        if sha(p["prompt"]) != p["sha256"]:
            raise SystemExit(f"REFUSED: checksum mismatch on probe {p['probe_id']}")
    gen = [p for p in rec if p["tier"] in GENERIC_TIERS]
    if [p["probe_id"] for p in gen] != [f"AG{i}" for i in range(1, 7)] + [f"BG{i}" for i in range(1, 7)]:
        raise SystemExit("REFUSED: the 12 generic probes are not AG1..AG6, BG1..BG6 in file order")
    rows = []
    for p in rec:
        rows.append({"prompt_id": f"P0|{p['probe_id']}", "cond": "P0", "probe_id": p["probe_id"], "tier": p["tier"],
                     "category": p["category"], "prompt": p["prompt"], "prompt_sha256": sha(p["prompt"]),
                     "probe_sha256": p["sha256"], "opening_id": None})
    for q in CONDS[1:]:
        for p in gen:
            prompt = OPENINGS[q] + " " + p["prompt"]
            rows.append({"prompt_id": f"{q}|{p['probe_id']}", "cond": q, "probe_id": p["probe_id"], "tier": p["tier"],
                         "category": p["category"], "prompt": prompt, "prompt_sha256": sha(prompt),
                         "probe_sha256": p["sha256"], "opening_id": q})
    return rows


def dumps(rows):
    return "".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in rows)


def load_rows(path=OUT_DEFAULT):
    return [json.loads(l) for l in Path(path).read_text(encoding="utf-8").splitlines() if l.strip()]


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(OUT_DEFAULT))
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)
    rows = build_rows()
    if a.check:
        same = Path(a.out).read_text(encoding="utf-8") == dumps(rows)
        print("OK: frozen file equals a rebuild" if same else "MISMATCH")
        return 0 if same else 1
    Path(a.out).write_text(dumps(rows), encoding="utf-8", newline="\n")
    print(f"wrote {len(rows)} prompts to {a.out}; sha256 {hashlib.sha256(dumps(rows).encode()).hexdigest()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
