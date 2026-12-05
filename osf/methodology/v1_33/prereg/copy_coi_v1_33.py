"""v1.33 DRAFT r0: copy v1.26 section 10's conflict-of-interest paragraph word for word from tag
v1.26-prereg-r1 into the v1.33 draft, with the two study-specific substitutions listed in the
draft's section 10 note, and record both SHA-256 values in coi_copy_v1_33.json.

Run from the repository root: python3 osf/methodology/v1_33/prereg/copy_coi_v1_33.py
Refuses unless the source has exactly one COI paragraph, each substitution anchor occurs exactly
once, and the draft holds the placeholder exactly once (so a second run changes nothing).
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
DRAFT = HERE / "PRE_REGISTRATION_v1_33_DRAFT_r0.md"
OUT = HERE / "coi_copy_v1_33.json"
SRC_TAG = "v1.26-prereg-r1"
SRC_PATH = "osf/methodology/v1_26/prereg/PRE_REGISTRATION_v1_26.md"
PLACEHOLDER = "@@COI_PARAGRAPH@@"
SUBS = [
    ("This study re-acquires measurements", "This study re-analyses measurements"),
    ("this pre-registration is locked and deposited before any v1.26 call",
     "this pre-registration is locked and deposited before any v1.33 statistic"),
]


def sha(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def main() -> int:
    src_bytes = subprocess.run(["git", "-C", str(ROOT), "show", f"{SRC_TAG}:{SRC_PATH}"],
                               capture_output=True, check=True).stdout
    src = src_bytes.decode("utf-8")
    coi = [line for line in src.split("\n") if line.startswith("**Conflict of interest.**")]
    if len(coi) != 1:
        sys.exit(f"REFUSED: {len(coi)} COI paragraphs in the source")
    para = coi[0]
    new = para
    for old, rep in SUBS:
        if new.count(old) != 1:
            sys.exit(f"REFUSED: anchor not found exactly once: {old!r}")
        new = new.replace(old, rep)
    draft = DRAFT.read_text(encoding="utf-8")
    if draft.count(PLACEHOLDER) != 1:
        sys.exit("REFUSED: placeholder not found exactly once in the draft")
    DRAFT.write_text(draft.replace(PLACEHOLDER, new), encoding="utf-8")
    rec = {
        "source": f"{SRC_TAG}:{SRC_PATH}",
        "source_file_sha256": hashlib.sha256(src_bytes).hexdigest(),
        "source_paragraph_sha256": sha(para),
        "v1_33_paragraph_sha256": sha(new),
        "substitutions": [{"from": a, "to": b} for a, b in SUBS],
        "em_dash_in_v1_33_paragraph": "—" in new,
        "words_source": len(para.split()),
        "words_v1_33": len(new.split()),
    }
    OUT.write_text(json.dumps(rec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(rec, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
