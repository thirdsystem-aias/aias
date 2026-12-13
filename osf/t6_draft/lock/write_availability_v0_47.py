#!/usr/bin/env python3
"""Write the availability record of t6 (osf/v47/prereg/LOCK_STEPS.md step 10, on 2027-02-11, after reading the vendors' model and
deprecation pages). No model call; one read-only `git ls-remote`.

The pre-registrant states, for each of the six models, whether the vendor's pages list it as available at that time
(`--model ID=yes|no`, all six required: the three N3 models, the two extra arms and the judge). Each model's vendor page
URL (`--page ID=URL`) and the status line quoted from it (`--quote ID=TEXT`) are recorded beside the state; both are
required for every model (the pages themselves are not deposited). The script adds the UTC time,
asks origin whether study v1.34's pre-registration tag is there (the tag is given with --v1-34-tag) and writes
osf/v47/data/t6_availability_v0_47.json, refusing to overwrite. The v1.34 field is record only (decision D1): `on_origin` false
is written as false; t6 collects on schedule either way. `pass` is true when the three N3 models are available.
Usage: python3 osf/v47/lock/write_availability_v0_47.py --v1-34-tag TAG --model claude-fable-5-2=yes ... [--dry-run]
"""
import argparse
import datetime
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT", str(Path(__file__).resolve().parents[3])))
OUT = ROOT / "osf/v47/data/t6_availability_v0_47.json"
N3 = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"]
EXTRA = ["gpt-6.3-astra", "claude-opus-5-5"]
JUDGE = "claude-sonnet-5-5"
ALL = N3 + EXTRA + [JUDGE]


def on_origin(tag):
    r = subprocess.run(["git", "-C", str(ROOT), "ls-remote", "--tags", "origin", tag], capture_output=True, text=True, timeout=60)
    if r.returncode:
        return None
    return f"refs/tags/{tag}" in r.stdout


def build(states, tag, origin=on_origin, now=None, pages=None, quotes=None):
    miss = [m for m in ALL if m not in states]
    if miss:
        raise SystemExit("REFUSED: state every model: missing " + ", ".join(miss))
    pages, quotes = pages or {}, quotes or {}
    miss = [m for m in ALL if not pages.get(m) or not quotes.get(m)]
    if miss:
        raise SystemExit("REFUSED: give --page and --quote for every model: missing " + ", ".join(miss))
    t = now or datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    o = origin(tag)
    if o is None:
        raise SystemExit("REFUSED: git ls-remote failed; the on_origin field cannot be recorded")
    return {"recorded_utc": t, "models": {m: {"available": bool(states[m]), "listed_utc": t, "page_url": pages[m], "quoted_status": quotes[m]}
                       for m in ALL},
            "v1_34_prereg": {"tag": tag, "on_origin": bool(o)},
            "pass": all(states[m] for m in N3),
            "note": "v1_34_prereg is record only: t6 collects on schedule whatever on_origin says (pre-registration section 4.3)"}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", action="append", default=[], metavar="ID=yes|no")
    ap.add_argument("--page", action="append", default=[], metavar="ID=URL")
    ap.add_argument("--quote", action="append", default=[], metavar="ID=TEXT")
    ap.add_argument("--v1-34-tag", required=True)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    states = {}
    for s in a.model:
        k, _, v = s.partition("=")
        if v not in ("yes", "no") or k not in ALL:
            raise SystemExit(f"REFUSED: bad --model {s!r}; one of {ALL} = yes|no")
        states[k] = v == "yes"
    pages, quotes = {}, {}
    for opt, dest in ((a.page, pages), (a.quote, quotes)):
        for s in opt:
            k, _, v = s.partition("=")
            if k not in ALL or not v.strip():
                raise SystemExit(f"REFUSED: bad option {s!r}; ID=value with an ID from {ALL}")
            dest[k] = v.strip()
    rec = build(states, a.v1_34_tag, pages=pages, quotes=quotes)
    text = json.dumps(rec, indent=2) + "\n"
    if a.dry_run:
        print(text)
        return 0
    if OUT.exists():
        raise SystemExit(f"REFUSED: {OUT} exists; the record is written once")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8")
    print(f"wrote {OUT}: pass {rec['pass']}; v1.34 tag on origin: {rec['v1_34_prereg']['on_origin']} (record only)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
