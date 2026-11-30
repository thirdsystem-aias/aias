#!/usr/bin/env python3
"""Real-day readiness of the report cover (no build): the Preview's cover id resolves to a print file in the photo
library and no other report uses it. Run with ~/aias/venv/bin/python, AIAS_ROOT=<worktree>."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "reports")); sys.path.insert(0, str(ROOT))
import ts_layout as L  # noqa: E402
import aias6_preview_report_content as C  # noqa: E402
import build_report_aias6_preview as B  # noqa: E402
t = L.Tokens(ROOT)
used = L.photo_in_use(t, C.COVER, exclude_report=B.REPORT_ID)
print("cover id", C.COVER, "| used by another report:", used or "no")
p = L.pool_photo(t, C.COVER, cover="C2")
print("resolves:", p if isinstance(p, (str, Path)) else type(p).__name__)
