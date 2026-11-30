#!/usr/bin/env python3
"""mutate_case.py -- SYNTHETIC: copies a scored rehearsal case and overwrites test labels in its verdicts file, to
build the paper and brief for a class no synthetic generator produced end to end (e.g. HOLD_NODRIFT). The numbers stay
the source case's; only the labels (and the reason fields) change. Output is SYNTHETIC like its source.
  python3 rehearsal/scripts/mutate_case.py SRC DST TEST=LABEL[:REASON] [TEST.field=NUMBER] ...
HOLD_NODRIFT (case A_nodrift): H_Stab_Drift=UNDETERMINED H_Stab_Drift.within=0.25 (the fill refuses an UNDETERMINED
drift with no reason unless within < 0.30, Fable review r1 item 10)."""
import json
import shutil
import sys
from pathlib import Path

src, dst = Path(sys.argv[1]), Path(sys.argv[2])
if dst.exists():
    shutil.rmtree(dst)
shutil.copytree(src, dst, ignore=shutil.ignore_patterns("paper", "brief", "figs", "sheets", "pages"))
p = dst / "_score/v45_verdicts.json"
d = json.loads(p.read_text())
for spec in sys.argv[3:]:
    test, rest = spec.split("=", 1)
    if "." in test:     # TEST.field=number: a statistic the fill's case rules read (e.g. H_Stab_Drift.within=0.25)
        test, field = test.split(".", 1)
        d["verdicts"][test][field] = float(rest)
        continue
    label, _, reason = rest.partition(":")
    d["verdicts"][test]["verdict"] = label
    if reason:
        d["verdicts"][test]["reason"] = reason
d["rehearsal_case"]["case"] = d["rehearsal_case"]["case"] + "*"
d["rehearsal_case"]["description"] += " | labels overwritten: " + ", ".join(sys.argv[3:])
p.write_text(json.dumps(d, indent=1))
print("wrote", dst)
