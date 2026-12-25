"""named_v1_46.py -- made after the score. Section 4 of the registration prints the figure "with every brand named at least once". The scorer's row "brands from 0%" keeps
every brand of the lists, also those that no answer named, because its floor of 0 lets a share of 0 in. This works out the row as the text describes it, by the scorer's own
functions. It carries no word and changes none. Writes named_v1_46.json beside itself."""
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
import measures_v1_46 as M  # noqa: E402
import score_v1_46 as S  # noqa: E402
from inputs_v1_46 import load  # noqa: E402

data = load()[0]
rows = {c: S.category(*d, floor=1e-6) for c, d in data.items()}      # the smallest share that a brand named once can have is over 0.003
r = S.result(rows)
r.pop("word")
listed = sum(len(b) for b, _ in data.values())
out = {**r, "listed": listed, "named": sum(x["brands"] for x in rows.values()), "never_named": listed - sum(x["brands"] for x in rows.values()), "brands": {c: x["brands"] for c, x in rows.items()}}
(HERE / "named_v1_46.json").write_text(json.dumps(out, indent=1) + "\n")
print(out)
