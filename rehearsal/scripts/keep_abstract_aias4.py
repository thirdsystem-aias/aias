"""After scripts/abstracts.py: keep only its AIAS 4.0 entry and restore every other abstract from HEAD byte for byte
(abstracts.py rewrites all of them and damages several: curly apostrophes, a page number; seen in the AIAS 3.0
rehearsal). The entry is inserted as text at the top of "abstracts", so no other line changes."""
import json
import subprocess
import sys
from pathlib import Path

site = Path(sys.argv[1])
p = site / "content" / "abstracts.json"
new = json.loads(p.read_text(encoding="utf-8"))["abstracts"]
key = "AIAS 4.0"
if key not in new:
    raise SystemExit(f"abstracts.py wrote no {key} entry")
head = subprocess.run(["git", "-C", str(site), "show", "HEAD:content/abstracts.json"], capture_output=True,
                      text=True, check=True).stdout
anchor = ' "abstracts": {\n'
if head.count(anchor) != 1 or f'"{key}"' in head:
    raise SystemExit("unexpected abstracts.json layout or entry already there")
block = f'  "{key}": ' + json.dumps(new[key], ensure_ascii=False, indent=1).replace("\n", "\n  ") + ",\n"
out = head.replace(anchor, anchor + block, 1)
json.loads(out)
p.write_text(out, encoding="utf-8")
print("kept the AIAS 4.0 abstract only;", subprocess.run(["git", "-C", str(site), "diff", "--shortstat",
                                                          "content/abstracts.json"], capture_output=True,
                                                         text=True).stdout.strip())
