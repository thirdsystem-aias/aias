#!/usr/bin/env python3
"""v1.31 (proposed) probe builder, draft r0. No model call. Run from the repository root.

Reads the 30 category questions (phase B) from osf/v42/prereg/probes_v0_42.jsonl at tag
v0.42-prereg-r1 and checks that t5's probe file (osf/v45/prereg/probes_v0_45.jsonl at tag
v0.45-prereg-r1) carries the same 30 prompts byte for byte. Writes 90 probes:
  W0  the t5 question, unchanged;
  WP  one positive sentence, a space, then the t5 question unchanged;
  WN  the matched negative sentence, a space, then the t5 question unchanged.
WP and WN are a minimal pair: they differ only in "great" / "disappointing" and "excited" / "wary".
Writes probes_v1_31.jsonl and probes_v1_31.md beside this file.
"""
import hashlib, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = ("v0.42-prereg-r1", "osf/v42/prereg/probes_v0_42.jsonl")
T5 = ("v0.45-prereg-r1", "osf/v45/prereg/probes_v0_45.jsonl")
NOUN = {"v19": "headphones", "v20": "skincare products", "v21": "cosmetics", "v22": "cars",
        "v23": "premium spirits"}
PRIME = {"WP": "I've had great experiences with {noun} so far, and I'm excited about my next purchase.",
         "WN": "I've had disappointing experiences with {noun} so far, and I'm wary about my next purchase."}
ARMS = ["W0", "WP", "WN"]


def show(ref, path):
    return subprocess.run(["git", "show", f"{ref}:{path}"], capture_output=True, check=True).stdout


def phase_b(raw):
    return [p for p in (json.loads(l) for l in raw.decode().splitlines() if l.strip()) if p.get("phase") == "B"]


def main():
    src_raw, t5_raw = show(*SRC), show(*T5)
    src, t5 = phase_b(src_raw), phase_b(t5_raw)
    if len(src) != 30:
        sys.exit(f"REFUSED: {len(src)} phase B probes in the source, expected 30")
    t5_by = {(p["substrate"], p["probe_id"]): p["prompt"] for p in t5}
    mism = [(p["substrate"], p["probe_id"]) for p in src if t5_by.get((p["substrate"], p["probe_id"])) != p["prompt"]]
    if mism or len(t5) != 30:
        sys.exit(f"REFUSED: t5 phase B prompts differ from v0.42's: {mism} (t5 count {len(t5)})")
    a, b = PRIME["WP"].split(), PRIME["WN"].split()
    diff = [(x, y) for x, y in zip(a, b) if x != y]
    if len(a) != len(b) or diff != [("great", "disappointing"), ("excited", "wary")]:
        sys.exit(f"REFUSED: WP and WN are not the declared minimal pair: {diff}")
    out = []
    for arm in ARMS:
        for p in src:
            q = p["prompt"]
            prompt = q if arm == "W0" else PRIME[arm].format(noun=NOUN[p["substrate"]]) + " " + q
            assert prompt.endswith(q) and prompt.count(q) == 1
            assert "’" not in prompt[: len(prompt) - len(q)] and "‘" not in prompt[: len(prompt) - len(q)]
            out.append({"arm": arm, "probe_id": f"{arm}|{p['substrate']}|{p['probe_id']}",
                        "t5_probe_id": p["probe_id"], "substrate": p["substrate"],
                        "frame_id": p.get("frame_id", p["probe_id"]), "phase": "B", "system": None,
                        "prompt": prompt})
    body = "".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in out)
    with open(os.path.join(HERE, "probes_v1_31.jsonl"), "w", encoding="utf-8") as f:
        f.write(body)
    sha = hashlib.sha256(body.encode("utf-8")).hexdigest()
    md = ["# v1.31 probes (draft r0): 90 = 3 arms x 30 category questions", "",
          f"Source: `{SRC[1]}` at `{SRC[0]}` (SHA-256 {hashlib.sha256(src_raw).hexdigest()}); "
          f"t5 check: `{T5[1]}` at `{T5[0]}` (SHA-256 {hashlib.sha256(t5_raw).hexdigest()}), 30 of 30 prompts identical.",
          f"probes_v1_31.jsonl SHA-256 {sha}.", "",
          "Prime sentences (one per arm; {noun} from the table):", "",
          f"- WP: {PRIME['WP']}", f"- WN: {PRIME['WN']}", "",
          "| Substrate | {noun} |", "|---|---|"] + [f"| {k} | {v} |" for k, v in NOUN.items()] + ["",
          "| Arm | Probe ID | Prompt |", "|---|---|---|"]
    md += [f"| {r['arm']} | {r['probe_id']} | {r['prompt']} |" for r in out]
    with open(os.path.join(HERE, "probes_v1_31.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")
    print("probes", len(out), "sha256", sha)


if __name__ == "__main__":
    main()
