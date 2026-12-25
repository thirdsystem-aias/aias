"""Paths and the tag of v0.96."""
from pathlib import Path
STUDY = Path(__file__).resolve().parents[1]
ROOT = STUDY.parents[1]
PREREG, ANCHOR = STUDY / "prereg", STUDY / "anchor"
PREREG_TAG = "v0.96-prereg-r1"
