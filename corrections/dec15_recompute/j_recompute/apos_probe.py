"""Where do typographic apostrophes meet the two names? Counts per wave file (read-only)."""
import re
import sys
import os as _os
sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import recio as IO

FILES = {
    "t1 v0.20": "osf/v20/phase_b_results.csv", "t1 v0.21": "osf/v21/phase_b_results.csv",
    "t2 v0.20": "osf/v34/data/v20/phase_b_results.csv", "t2 v0.21": "osf/v34/data/v21/phase_b_results.csv",
    "t3 v0.20": "osf/v41/data/v20/phase_b_results.csv", "t3 v0.21": "osf/v41/data/v21/phase_b_results.csv",
}
NAMES = {"v0.20": "Paula's Choice", "v0.21": "L'Oréal Paris"}
for label, path in FILES.items():
    sub = label.split()[1]
    name = NAMES[sub]
    m0 = IO.make_matcher([name], False)
    m1 = IO.make_matcher([name], True)
    rows = IO.read_csv(IO.BASE, path)
    n_curly = sum(1 for r in rows if re.search("[‘’]", r["response_text"] or ""))
    gained = [(r["model"], r["frame_id"]) for r in rows
              if r["model"] in IO.PANEL and m1(r["response_text"]) and not m0(r["response_text"])]
    print(f"{label}: rows {len(rows)}; rows with U+2018/2019 anywhere {n_curly}; "
          f"responses newly naming {name!r} after re-code: {len(gained)} {gained}")
