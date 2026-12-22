#!/usr/bin/env python3
"""SHA-256 of every file to lock. Default: a draft the scorer does not accept. --final writes the real one."""
import hashlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from score_brand_size import HERE, LOCKED as FILES  # noqa: E402

name = "LOCK_MANIFEST.sha256" if "--final" in sys.argv else "LOCK_MANIFEST_DRAFT.sha256"
(HERE / "prereg" / name).write_text("".join(
    f"{hashlib.sha256((HERE / f).read_bytes()).hexdigest()}  {f}\n" for f in FILES))
print(name, len(FILES), "files")
