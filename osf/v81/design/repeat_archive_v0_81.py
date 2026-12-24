#!/usr/bin/env python3
"""repeat_archive_v0_81.py -- how many of the same brands do the three US models give when the same question is asked again? Published five-name and
short-list answers of v0.73 (branch v0.73), pairs of runs of one question and one model. Share = brands in both / the larger of the two counts, first five names."""
import csv
import io
import subprocess
from collections import defaultdict
from itertools import combinations

import numpy as np

t = subprocess.run(["git", "show", "v0.73:osf/v73/data/v73_coded.csv"], capture_output=True, text=True, check=True).stdout
D = defaultdict(dict)
for r in csv.DictReader(io.StringIO(t)):
    D[(r["category"], r["model"], r["question"])][r["run"]] = [x for x in r["codes"].split("|") if x][:5]
out = defaultdict(list)
for (c, m, q), runs in D.items():
    for a, b in combinations(sorted(runs), 2):
        if runs[a] and runs[b]:
            out[(m, c)].append(len(set(runs[a]) & set(runs[b])) / max(len(set(runs[a])), len(set(runs[b]))))
for m in sorted({k[0] for k in out}):
    print(m, {c: (round(float(np.mean(v)), 3), len(v)) for (n, c), v in sorted(out.items()) if n == m}, "mean over categories", round(float(np.mean([np.mean(v) for (n, _), v in out.items() if n == m])), 3))
