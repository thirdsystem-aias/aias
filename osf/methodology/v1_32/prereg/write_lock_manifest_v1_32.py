"""v1.32: write the lock manifest (SHA-256 of every file the lock covers), `shasum -a 256 -c` format.

Covers every file under osf/methodology/v1_32/ that exists when it runs (caches, logs and the manifests
themselves excluded) and the imported files the kit reads: v1.21's locked scorer and v1.10, v1.11 and
v1.20's scorers and v1.20's config (osf/methodology/v1_20/prereg/config_v1_20.json) on this branch. v1.16's scorer is read by v1.21's scorer from tag
v1.16-prereg-r1 and checked there against its git blob, so it isn't listed as a file.
  --draft  writes prereg/LOCK_MANIFEST_v1_32_DRAFT.sha256 (before the lock; the precision file may still
           be running and is left out while dryrun/precision_v1_32.json says "complete": false)
  default  writes prereg/LOCK_MANIFEST_v1_32.sha256 (at the lock; refuses unless the precision file is complete)
Run from the repository root.
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
BASE = ROOT / "osf/methodology/v1_32"
IMPORTS = ["osf/methodology/v1_21/scripts/score_v1_21.py", "scripts/score_v1_10.py", "scripts/score_v1_11.py",
           "scripts/score_v1_20.py", "osf/methodology/v1_20/prereg/config_v1_20.json"]
SKIP_NAMES = {"LOCK_MANIFEST_v1_32.sha256", "LOCK_MANIFEST_v1_32_DRAFT.sha256", ".DS_Store"}


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main(draft: bool) -> int:
    prec = BASE / "dryrun/precision_v1_32.json"
    complete = prec.exists() and json.loads(prec.read_text(encoding="utf-8")).get("complete") is True
    if not draft and not complete:
        print("REFUSED: dryrun/precision_v1_32.json is missing or not complete")
        return 2
    files = []
    for p in sorted(BASE.rglob("*")):
        if not p.is_file() or "__pycache__" in p.parts or p.name in SKIP_NAMES or p.suffix == ".log":
            continue
        if p == prec and not complete:
            continue
        files.append(p)
    files += [ROOT / f for f in IMPORTS]
    out = BASE / "prereg" / ("LOCK_MANIFEST_v1_32_DRAFT.sha256" if draft else "LOCK_MANIFEST_v1_32.sha256")
    lines = [f"{sha(p)}  {p.relative_to(ROOT).as_posix()}" for p in files]
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{out.relative_to(ROOT)}: {len(lines)} files; precision file {'included' if complete else 'not yet complete, left out'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main("--draft" in sys.argv[1:]))
