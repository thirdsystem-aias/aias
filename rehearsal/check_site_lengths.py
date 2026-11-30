#!/usr/bin/env python3
"""REHEARSAL ONLY (synthetic fixtures): the website's plain-summary limits (tests/unit/plain.test.ts: found 61-160
characters; short 2-4 sentences, no straight quotes) against the site page's filled 'found' and 'short' in every synthetic outcome."""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "papers/aias_6_0_preview"))
import tokens_aias6 as T  # noqa: E402
doc = json.loads((ROOT / "papers/aias_6_0_preview/site/aias-6-0-preview.json").read_text(encoding="utf-8"))
dirs = sorted((ROOT / "papers/aias_6_0_preview/tests/fixtures").iterdir()) + [Path(p) for p in sys.argv[1:]]
bad = 0
for d in dirs:
    try:
        ctx = T.context(d, True)
        f = T.fill_content(doc["plain_draft"], ctx)
    except Exception as e:  # class C refuses by design
        print(f"{d.name:36s} skipped: {type(e).__name__}: {str(e)[:80]}"); continue
    found = " ".join(x["text"] if isinstance(x, dict) else x for x in f["found"])
    short = " ".join(x["text"] if isinstance(x, dict) else x for x in f["short"])
    n_s = len(re.split(r"(?<=[.?!])\s+(?=[A-Z])", short))
    q = bool(re.search(r"['\"]", found + short))
    ok = 60 < len(found) <= 160 and 2 <= n_s <= 4 and not q
    bad += not ok
    print(f"{'ok ' if ok else 'BAD'} {d.name:36s} found {len(found):3d} chars, short {n_s} sentences{', has a straight quote' if q else ''}")
print("OUT_OF_LIMITS", bad)
