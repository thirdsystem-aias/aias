#!/usr/bin/env python3
"""check_raw.py DATA_DIR [--mask]: before the raw files become public. Looks for keys and for account details (project numbers, project ids, e-mail addresses). It prints counts, never the text found.
--mask replaces account details by [masked] in the `error` field of v144_raw.jsonl only. Answers, times, ids and every other field stay as they are, and that is checked. The untouched file is kept outside git."""
import json, re, shutil, sys
from pathlib import Path
KEY = re.compile(r"(?:^|[^a-z])sk-[a-z0-9*_-]{6}|AIza[a-z0-9_-]{6}|api[ _-]?key", re.I)
ACCOUNT = re.compile(r"projects?/\d{6,}|project[_ ]?(?:number|id)?[\"':= ]{1,4}\d{6,}|gen-lang-client-\d+|\borg-[A-Za-z0-9]{12,}|proj_[A-Za-z0-9]{8,}|[\w.+-]+@[\w-]+\.\w+", re.I)
d, bad = Path(sys.argv[1]), 0
def where(line):
    try: r = json.loads(line)
    except ValueError: return {"line"}
    return {k for k, v in r.items() if KEY.search(json.dumps(v)) or ACCOUNT.search(json.dumps(v))} if isinstance(r, dict) else {"line"}
raw = d / "v144_raw.jsonl"
if "--mask" in sys.argv:
    keep = Path(sys.argv[sys.argv.index("--mask") + 1]); assert not keep.exists(), "the untouched copy exists already"
    shutil.copy2(raw, keep); out, n = [], 0
    for ln in keep.read_text(encoding="utf-8").split("\n"):
        r = json.loads(ln) if ln.strip() else None
        if r and r.get("error") and ACCOUNT.search(str(r["error"])):
            new = {**r, "error": ACCOUNT.sub("[masked]", str(r["error"]))}; assert {k: v for k, v in new.items() if k != "error"} == {k: v for k, v in r.items() if k != "error"}
            ln, n = json.dumps(new, ensure_ascii=False), n + 1
        out.append(ln)
    raw.write_text("\n".join(out), encoding="utf-8"); print(n, "error texts masked; untouched copy:", keep)
for p in sorted(x for x in d.rglob("*") if x.is_file()):
    t = p.read_text(encoding="utf-8", errors="replace").splitlines(); k, a = sum(bool(KEY.search(x)) for x in t), sum(bool(ACCOUNT.search(x)) for x in t); bad += k + a
    f = sorted(set().union(*(where(x) for x in t if KEY.search(x) or ACCOUNT.search(x)))) if k + a else []
    print(f"{p.relative_to(d)}: {k} lines with a key, {a} with account details" + (f" (fields: {', '.join(f)})" if f else ""))
print("CLEAN" if not bad else "STOP: look before anything is committed"); sys.exit(bool(bad))
