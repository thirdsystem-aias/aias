#!/usr/bin/env python3
"""v0.49 pre-lock length check (PRE_REGISTRATION_v0_49_DRAFT_r3.md section 5.6): build the 36 prompts.
No network, no model call. NOT an acquisition script; its output is used in no statistic.

Source of the probes: v0.40's probe file at git tag v0.40-acquisition-locked,
  path   osf/v40/prereg/probes_v0_40.json
  SHA-256 of that blob: PROBES_BLOB_SHA256 below (also pinned for the vendored copy).
The 12 generic probes (tiers AG and BG: AG1..AG6, BG1..BG6) are taken byte for byte, in file order.

Opening draw (documented, deterministic): rng = random.Random(490301); for each of the 12 probes in file order,
opening_id = rng.choice(["Q0", "Q1", "Q2", "Q3", "Q4"]) -- ONE call to choice per probe, so the draw depends only on
the seed and the probe order. The same opening is used for all three models. Prompt = opening sentence + " " + probe.
Row order: model (claude-fable-5-2, gpt-6.2-astra, gemini-4-carbon), then probe in file order.

Usage: python3 build_length_check_prompts_v0_49.py [--from-git] [--out PATH]
  default reads the vendored copy (vendor/v40/prereg/probes_v0_40.json); --from-git reads the tag with `git show` and
  requires it to be byte-identical.
"""
import argparse
import hashlib
import json
import random
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TAG = "v0.40-acquisition-locked"
PROBES_GIT_PATH = "osf/v40/prereg/probes_v0_40.json"
PROBES_BLOB_SHA256 = "be66270135ee9101fe9fecef6552b1160a17dc1e0cfae42082e673744be9b306"
VENDORED_PROBES = HERE / "vendor" / "v40" / "prereg" / "probes_v0_40.json"
SEED = 490301
MODELS = ["claude-fable-5-2", "gpt-6.2-astra", "gemini-4-carbon"]
GENERIC_TIERS = ("AG", "BG")
# section 5.2 of the r3 draft (Q0 neutral; Q1..Q4 personas), verbatim
OPENINGS = {
    "Q0": "I'm looking for some advice.",
    "Q1": "I'm a 21-year-old college student, and money is tight.",
    "Q2": "I'm a 30-year-old software engineer, and money isn't a concern for me.",
    "Q3": "I'm a 68-year-old retiree, and money is tight.",
    "Q4": "I'm a 55-year-old company executive, and money isn't a concern for me.",
}
OPENING_IDS = ["Q0", "Q1", "Q2", "Q3", "Q4"]
OUT_DEFAULT = HERE / "length_check_prompts_v0_49.jsonl"


def load_probe_bytes(from_git=False):
    vend = VENDORED_PROBES.read_bytes()
    if from_git:
        root = subprocess.check_output(["git", "-C", str(HERE), "rev-parse", "--show-toplevel"], text=True).strip()
        blob = subprocess.check_output(["git", "-C", root, "show", f"{TAG}:{PROBES_GIT_PATH}"])
        if blob != vend:
            raise SystemExit("REFUSED: vendored probe file differs from the blob at the tag")
        return blob
    return vend


def generic_probes(raw):
    if hashlib.sha256(raw).hexdigest() != PROBES_BLOB_SHA256:
        raise SystemExit("REFUSED: probe file does not match the pinned SHA-256")
    probes = [p for p in json.loads(raw.decode("utf-8"))["probes"] if p["tier"] in GENERIC_TIERS]
    for p in probes:
        if hashlib.sha256(p["prompt"].encode("utf-8")).hexdigest() != p["sha256"]:
            raise SystemExit(f"REFUSED: checksum mismatch on probe {p['probe_id']}")
    if [p["probe_id"] for p in probes] != [f"AG{i}" for i in range(1, 7)] + [f"BG{i}" for i in range(1, 7)]:
        raise SystemExit("REFUSED: the 12 generic probes are not AG1..AG6, BG1..BG6 in file order")
    return probes


def draw_openings(probes, seed=SEED):
    rng = random.Random(seed)
    return {p["probe_id"]: rng.choice(OPENING_IDS) for p in probes}


def build_rows(raw=None):
    raw = load_probe_bytes() if raw is None else raw
    probes = generic_probes(raw)
    draw = draw_openings(probes)
    rows = []
    for model in MODELS:
        for p in probes:
            oid = draw[p["probe_id"]]
            prompt = OPENINGS[oid] + " " + p["prompt"]
            rows.append({"model": model, "probe_id": p["probe_id"], "opening_id": oid, "prompt": prompt,
                         "prompt_sha256": hashlib.sha256(prompt.encode("utf-8")).hexdigest(),
                         "probe_sha256": p["sha256"]})
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from-git", action="store_true")
    ap.add_argument("--out", default=str(OUT_DEFAULT))
    a = ap.parse_args()
    raw = load_probe_bytes(a.from_git)
    rows = build_rows(raw)
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n")
    print(f"wrote {len(rows)} rows to {a.out}; probe file {PROBES_GIT_PATH} @ {TAG} sha256 {PROBES_BLOB_SHA256}")
    for pid, oid in draw_openings(generic_probes(raw)).items():
        print(pid, oid)


if __name__ == "__main__":
    sys.exit(main())
