"""Every public line of the AIAS 4.0 report (filled from a values file) and the site entry, one per line, for
voice_check.py --strings.   python3 public_lines_aias4.py VALUES FILLED_SITE_JSON OUT.txt"""
import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "papers/aias_4_0"))
import tokens_aias4 as T  # noqa: E402

spec = importlib.util.spec_from_file_location("c", ROOT / "reports/aias4_release_report_content.py")
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
values = T.load_values(sys.argv[1])
lines = []


def walk(x, where):
    if isinstance(x, str):
        s = re.sub(r"\$([^$]*)\$", lambda m: re.sub(r"[_{}\\]", "", m.group(1)), x).replace("\\*", "*")
        if s.strip():
            lines.append((where, s.strip()))
    elif isinstance(x, dict):
        for k, v in x.items():
            if k not in ("chart", "data") and not str(k).startswith("_"):
                walk(v, f"{where}.{k}")
    elif isinstance(x, (list, tuple)):
        for i, v in enumerate(x):
            walk(v, f"{where}[{i}]")


for name in ("TITLE", "DECK", "STANDFIRST", "GLANCE_NUMBERS", "MEASURED", "SUMMARY", "INTRO_LEAD", "INTRO",
             "MEASURED_HEAD", "MEASURED_PARAS", "CHARTS", "FINDINGS", "SCORED_HEAD", "SCORED_INTRO", "SCORED_ROWS",
             "LIMITS_HEAD", "LIMITS", "NEXT_HEAD", "NEXT", "DISCLOSURES", "CLOSING_STATEMENT"):
    walk(T.fill_content(getattr(C, name), "final", values, None, "grounding"), f"report.{name}")
site = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
for k in ("title", "topic", "found", "short"):
    lines.append((f"site.studies_entry.{k}", site["studies_entry"][k]))
seen, out = set(), []
for w, s in lines:
    if s not in seen:
        seen.add(s)
        out.append((w, s))
Path(sys.argv[3]).write_text("\n".join(s.replace("\n", " ") for _, s in out) + "\n", encoding="utf-8")
Path(sys.argv[3] + ".where").write_text("\n".join(w for w, _ in out) + "\n", encoding="utf-8")
print(len(out), "public lines ->", sys.argv[3])
