#!/usr/bin/env python3
"""extract_v41_waves_v1_30.py: run by score_v1_30.py inside a HOME shim whose 'aias' entry is a tree
materialized from pinned git objects (AIAS_ROOT). Imports the locked v0.41 loader from that tree, so
`score_v41.load_wave` and the certified matchers it imports run unchanged.

  waves OUT.json              t1, t2 and t3 through load_wave: counts, recognition, frames, cells
  g8 OUT.json A.csv B.csv     gate G8: re-code v0.32's Phase B answers with the v0.22 matcher
                              (score_v22.detect_mention) against the v0.22 registry names, per slot
"""
import csv
import json
import os
import sys
import unicodedata
from pathlib import Path

ROOT = Path(os.environ["AIAS_ROOT"])
sys.path.insert(0, str(ROOT / "osf/v41/scripts"))
import score_v41 as S  # noqa: E402  (no re-execution: ~/aias resolves to AIAS_ROOT)

SLOTS = ("claude_opus", "claude_sonnet", "gpt_4o", "gpt_4o_mini", "gemini_flash", "gemini_flash_lite")


def nkey(s):
    return unicodedata.normalize("NFC", s).translate(str.maketrans({"’": "'", "‘": "'"}))


def main():
    mode, out = sys.argv[1], Path(sys.argv[2])
    if mode == "waves":
        lay = {"t1": S._layout(S.OSF, S.OSF / "v23/data"), "t2": S.LAYOUT["t2"],
               "t3": S._layout(S.DATA3, S.DATA3 / "v23")}
        res = {}
        for w, l in lay.items():
            wave = S.load_wave(l)
            res[w] = {sub: {"counts": {b: [int(x) for x in v] for b, v in d["counts"].items()},
                            "recog": {b: [int(x) for x in v] for b, v in d["recog"].items()},
                            "frames": {b: {m: sorted(fs) for m, fs in fm.items()} for b, fm in d["frames"].items()},
                            "cells": d["cells"]} for sub, d in wave.items()}
        out.write_text(json.dumps(res))
    elif mode == "g8":
        import score_v22
        reg = score_v22.load_prereg_module(ROOT / "prereg/v0_22_automotive_content.py")
        names = [(b.get("name") if isinstance(b, dict) else b) for ck, cv in reg["cells"].items()
                 for b in (cv.get("brands", []) if isinstance(cv, dict) else cv)]
        res = {}
        for arm, path in zip("AB", sys.argv[3:5]):
            with open(path, newline="", encoding="utf-8") as f:
                rows = list(csv.DictReader(f))
            res[arm] = {nkey(n): [sum(1 for r in rows if r["slot"] == sl and score_v22.detect_mention(r["response_text"], n))
                                  for sl in SLOTS] for n in names}
        out.write_text(json.dumps(res))
    else:
        sys.exit(f"unknown mode {mode}")


if __name__ == "__main__":
    main()
