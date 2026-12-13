#!/usr/bin/env python3
"""Write the availability record of t6 (osf/v47/prereg/LOCK_STEPS.md step 10, on 2027-02-11, after reading the vendors' model and
deprecation pages). No model call; one read-only `git ls-remote`.

The pre-registrant states, for each of the six models, whether the vendor's pages list it as available at that time
(`--model ID=yes|no`, all six required: the three N3 models, the two extra arms and the judge). Each model's vendor page
URL (`--page ID=URL`) and the status line quoted from it (`--quote ID=TEXT`) are recorded beside the state; both are
required for every model (the pages themselves are not deposited). The script adds the UTC time,
asks origin (`git ls-remote --tags origin 'refs/tags/v1.34-prereg-r*'`) for EVERY pre-registration tag of study v1.34
and writes osf/v47/data/t6_availability_v0_47.json, refusing to overwrite. The matching rule is the acquisition script's
own function (`match_v1_34_tags`), so the writer and the start-of-collection check cannot differ. The v1.34 field is
record only (decision D1): it lists every tag found (`tags_found`), `tag` is the last in sort order (null if none) and
`on_origin` is true if any tag is found; false is written as false; t6 collects on schedule either way. `pass` is true when
the three N3 models are available. Run it after study v1.34's lock deadline (2027-02-11, 6 pm US Central) where possible.
The free models-list request of each account (section 4.3) is recorded in this file by the pre-registrant: the exact
`--models-list ACCOUNT=yes|no` flags (anthropic, openai, google: whether the six model IDs appear in the account's own
models list) are required and stored under `models_list_checked`.
Usage: python3 osf/v47/lock/write_availability_v0_47.py --model claude-fable-5-2=yes ... --models-list anthropic=yes ... [--dry-run]
"""
import argparse
import datetime
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT", str(Path(__file__).resolve().parents[3])))
sys.path.insert(0, str(ROOT / "osf/v47/scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import acquire_v0_47 as AQ  # noqa: E402  (the one matching function for study v1.34's tags)
OUT = ROOT / "osf/v47/data/t6_availability_v0_47.json"
N3 = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"]
EXTRA = ["gpt-6.3-astra", "claude-opus-5-5"]
JUDGE = "claude-sonnet-5-5"
ALL = N3 + EXTRA + [JUDGE]


ACCOUNTS = ["anthropic", "openai", "google"]


def tags_on_origin():
    """Every study v1.34 pre-registration tag on origin (the acquisition script's matching rule); None if git failed."""
    r = subprocess.run(["git", "-C", str(ROOT), "ls-remote", "--tags", "origin", AQ.V1_34_PATTERN],
                       capture_output=True, text=True, timeout=60)
    if r.returncode:
        return None
    return AQ.match_v1_34_tags(r.stdout)


def build(states, origin=tags_on_origin, now=None, pages=None, quotes=None, models_list=None):
    miss = [m for m in ALL if m not in states]
    if miss:
        raise SystemExit("REFUSED: state every model: missing " + ", ".join(miss))
    pages, quotes = pages or {}, quotes or {}
    miss = [m for m in ALL if not pages.get(m) or not quotes.get(m)]
    if miss:
        raise SystemExit("REFUSED: give --page and --quote for every model: missing " + ", ".join(miss))
    models_list = models_list or {}
    miss = [a for a in ACCOUNTS if a not in models_list]
    if miss:
        raise SystemExit("REFUSED: give --models-list ACCOUNT=yes|no for every account: missing " + ", ".join(miss))
    t = now or datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    tags = origin()
    if tags is None:
        raise SystemExit("REFUSED: git ls-remote failed; the on_origin field cannot be recorded")
    return {"recorded_utc": t, "models": {m: {"available": bool(states[m]), "listed_utc": t, "page_url": pages[m], "quoted_status": quotes[m]}
                       for m in ALL},
            "v1_34_prereg": AQ.v1_34_field(tags),
            "models_list_checked": {a: bool(models_list[a]) for a in ACCOUNTS},
            "pass": all(states[m] for m in N3),
            "note": "v1_34_prereg is record only: t6 collects on schedule whatever on_origin says (pre-registration section 4.3)"}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", action="append", default=[], metavar="ID=yes|no")
    ap.add_argument("--page", action="append", default=[], metavar="ID=URL")
    ap.add_argument("--quote", action="append", default=[], metavar="ID=TEXT")
    ap.add_argument("--models-list", action="append", default=[], metavar="ACCOUNT=yes|no",
                    help="the free models-list request of each account (anthropic, openai, google): yes if the account's list shows the IDs")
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
    ml = {}
    for s in a.models_list:
        k, _, v = s.partition("=")
        if k not in ACCOUNTS or v not in ("yes", "no"):
            raise SystemExit(f"REFUSED: bad --models-list {s!r}; one of {ACCOUNTS} = yes|no")
        ml[k] = v == "yes"
    rec = build(states, pages=pages, quotes=quotes, models_list=ml)
    text = json.dumps(rec, indent=2) + "\n"
    if a.dry_run:
        print(text)
        return 0
    if OUT.exists():
        raise SystemExit(f"REFUSED: {OUT} exists; the record is written once")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8")
    print(f"wrote {OUT}: pass {rec['pass']}; v1.34 tags on origin: {rec['v1_34_prereg']['tags_found'] or 'none'} (record only)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
