from pathlib import Path
R = Path("/Users/pablou/aias/_worktrees/_runner_tmp/r1129_laneC")
p = R / "wire_site.py"
t = p.read_text()
old = 'entry = {k: se[k] for k in ("id", "date", "type", "title", "topic", "report", "reportPages", "paper", "paperPages")}\n'
new = ('entry = {k: se[k] for k in ("id", "date", "type", "title", "topic", "report", "reportPages", "paper", "paperPages",\n'
       '                           "found", "short", "ind")}   # DATA carries found/short/ind (studies_plain.py is a stale one-off)\n')
assert t.count(old) == 1
p.write_text(t.replace(old, new))
s = R / "site_steps.sh"
t = s.read_text()
t = t.replace("t=$(date +%s); python3 scripts/studies_plain.py > $R/logs/site_2_studies_plain.log 2>&1; lg site_2_studies_plain $? $(( $(date +%s)-t ))\n", "")
t = t.replace("~/aias/venv/bin/python scripts/abstracts.py", "python3 scripts/abstracts.py")
s.write_text(t)
print("ok")
