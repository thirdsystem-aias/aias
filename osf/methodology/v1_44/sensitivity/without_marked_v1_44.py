#!/usr/bin/env python3
"""The three figures without the eleven brands that the drafts of the registration marked for a tie (DEVIATIONS, Entry 1e).
Worked out after the result of v1.44, on December 25, 2026. No verdict. The locked registration took the marks and this run out, before any call.

The eleven come from the public history of the registration (its last draft with marks, commit 67b1b66a), so no list is kept here.
The estimates and intervals are those of the locked scorer (scripts/stats_v1_44.py). Writes without_marked_v1_44.json. No random number, no model.

  python3 without_marked_v1_44.py"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent / "scripts"))
import config_v1_44 as K  # noqa: E402
import score_v1_44 as S  # noqa: E402
import stats_v1_44 as T  # noqa: E402

DRAFT = "67b1b66a:osf/methodology/v1_44/prereg/PRE_REGISTRATION_v1_44.md"
text = subprocess.run(["git", "show", DRAFT], cwd=K.ROOT, capture_output=True, check=True).stdout.decode("utf-8")
said = text[text.index("The table marks "):]
said = said[:said.index(".")]
units, name = S.registry(), S.brand_names()
short = lambda b: b.replace(" Professional Makeup", "")      # noqa: E731
marked = {(c, u) for c in K.TESTED for u in units[c] if short(name[(c, u)]) in said}
assert len(marked) == 11, len(marked)

rows = [r for r in S.read(K.DATA / "v144_coded.csv") if "-bank-" in r["question"]]
old, new = [s[0] for s in K.OLD_SEATS], [s[0] for s in K.NEW_SEATS]
X, Y = S.six_set()[0], S.pairs(rows, old, new, units, K.TESTED)[0]
ix = [np.array([bool(j) and (c, u) not in marked for u, j in zip(units[c], k)]) for c, k in zip(K.TESTED, T.keep(X, Y))]
got = T.with_intervals(T.cut(X, ix), T.cut(Y, ix))
out = {"brands": int(sum(i.sum() for i in ix)), "left_out": len(marked), **{k: {q: v[q] for q in ("value", "lo", "hi")} for k, v in got.items()}}
(HERE / "without_marked_v1_44.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
print(json.dumps(out, indent=1))
