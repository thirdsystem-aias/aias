"""v1.33 DRAFT r0: build the channel map of pre-registration section 2 from v0.42's probe file.

Reads `osf/v42/prereg/probes_v0_42.jsonl` at tag v0.42-prereg-r1 with `git show`, keeps the Phase B
records' substrate and probe_id only (the prompt field is not used), strips the legacy prefix
"phase_b__" (v0.19's ids appear in the unit tables' `frame` column without it), and assigns each
question to channel Q (positions 1 to 3: q1-q3, EA-1 to EA-3) or C (positions 4 to 6: q4-q6, CC-1 to
CC-3), as v1.11's dry-run builder lists them (FRAMES, V19_FRAMES, V23_PROBES). Refuses unless every
substrate has exactly 3 questions per channel and no id is left unmapped.

Run from the repository root: python3 osf/methodology/v1_33/prereg/build_channel_map_v1_33.py
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
OUT = HERE / "channel_map_v1_33.json"
TAG, PATH = "v0.42-prereg-r1", "osf/v42/prereg/probes_v0_42.jsonl"
SET_OF = {"v19": "v0.19", "v20": "v0.20", "v21": "v0.21", "v22": "v0.22", "v23": "v0.23"}
Q_PREFIX = ("q1", "q2", "q3", "ea-")
C_PREFIX = ("q4", "q5", "q6", "cc-")


def channel_of(frame: str) -> str:
    f = frame.lower()
    if f.startswith(Q_PREFIX):
        return "Q"
    if f.startswith(C_PREFIX):
        return "C"
    return "?"


def main() -> int:
    data = subprocess.run(["git", "-C", str(ROOT), "show", f"{TAG}:{PATH}"],
                          capture_output=True, check=True).stdout
    by_set = {}
    for line in data.decode("utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        if r.get("phase") != "B":
            continue
        frame = r["probe_id"]
        if frame.startswith("phase_b__"):
            frame = frame[len("phase_b__"):]
        by_set.setdefault(SET_OF[r["substrate"]], {})[frame] = channel_of(frame)
    for s, m in sorted(by_set.items()):
        if "?" in m.values():
            sys.exit(f"REFUSED: unmapped frame in {s}: {m}")
        n_q = sum(v == "Q" for v in m.values())
        n_c = sum(v == "C" for v in m.values())
        if (n_q, n_c) != (3, 3):
            sys.exit(f"REFUSED: {s} has {n_q} Q and {n_c} C questions")
    rec = {
        "source": f"{TAG}:{PATH}",
        "source_sha256": hashlib.sha256(data).hexdigest(),
        "rule": "positions 1-3 (q1-q3, EA-1..EA-3) -> Q (R_cat); positions 4-6 (q4-q6, CC-1..CC-3) -> C (R_cult)",
        "fold_order": {"Q": ["position 1", "position 2", "position 3"], "C": ["position 4", "position 5", "position 6"]},
        "map": {s: dict(sorted(m.items())) for s, m in sorted(by_set.items())},
        "n_frames": sum(len(m) for m in by_set.values()),
    }
    OUT.write_text(json.dumps(rec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(rec, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
