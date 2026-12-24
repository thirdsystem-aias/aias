#!/usr/bin/env python3
"""_fork_v0_81.py -- writes lock_v0_81.py from v0.80's lock script by replacing the study's number, and nothing else. A test makes it again and compares."""
from pathlib import Path

HERE = Path(__file__).resolve().parent


def generate():
    t = (HERE.parents[2] / "osf/v80/scripts/lock_v0_80.py").read_text(encoding="utf-8")
    for a, b in (("v0_80", "v0_81"), ("v0.80", "v0.81"), ("v80", "v81")):
        t = t.replace(a, b)
    return t


if __name__ == "__main__":
    (HERE / "lock_v0_81.py").write_text(generate(), encoding="utf-8")
