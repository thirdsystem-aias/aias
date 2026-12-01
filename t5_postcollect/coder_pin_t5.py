#!/usr/bin/env python3
"""Checks the v0.42 coder blob pin through the locked code_t5_v0_45.coder_blob_ok (read-only). A script file, not
python -c: v0.42's coder re-executes sys.argv[0] with a HOME shim when the worktree is not ~/aias.
  python3 coder_pin_t5.py WORKTREE   -> prints the blob; exit 0 iff it equals the pin"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(sys.argv[1]).resolve() / "osf/v45/scripts"))
import code_t5_v0_45 as K  # noqa: E402

ok, blob = K.coder_blob_ok()
print(blob, "= pin" if ok else f"!= pin {K.CODER_BLOB_PIN}")
sys.exit(0 if ok else 1)
