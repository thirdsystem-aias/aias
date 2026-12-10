#!/usr/bin/env python3
"""
vendor_terms_v0_64.py -- AIAS(TM) v0.64: record Meta's public developer pages (review W36 items 3, 14).

Plain public GETs: no key, no cookie, no account, no model call. The raw copy of each page goes to a PRIVATE folder
(default: ~/ThirdSystem_private/v64_vendor_pages, outside the repository); Meta's pages are not redistributed. The
repository record osf/v64/prereg/vendor_terms_v0_64.txt keeps the URL, the UTC time of the request, the HTTP status, the
byte count and the SHA-256 of each page, with the file column reading "private copy, not deposited".

The clauses relied on are written by hand under the table. A re-run of this script (needs --refresh when the record
exists) rewrites the table and keeps everything from the first blank line on (the clause list) exactly as it is.

Usage: python3 vendor_terms_v0_64.py [--private-dir DIR] [--out-dir DIR] [--refresh]
"""
import argparse
import hashlib
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_PRIVATE_DIR = Path.home() / "ThirdSystem_private" / "v64_vendor_pages"
PRIVATE_NOTE = "private copy, not deposited"
PAGES = [("pricing_rate_limits", "https://dev.meta.ai/docs/pricing-rate-limits"),
         ("models", "https://dev.meta.ai/docs/models"),
         ("terms_of_service", "https://dev.meta.ai/legal/terms-of-service"),
         ("acceptable_use_policy", "https://dev.meta.ai/legal/acceptable-use-policy")]
HEADER = ["AIAS v0.64: Meta developer pages recorded (public GET, no key). Provenance only. Raw copies are kept in a private folder and are not deposited.",
          "name | URL | UTC time of request | HTTP status | bytes | SHA-256 | file"]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "research-archive/1.0 (public page copy)"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()


def split_kept(text):
    """Return the text from the first blank line on (the clause list), or '' when there is none."""
    i = text.find("\n\n")
    return text[i:] if i >= 0 else ""


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--out-dir", default=str(HERE.parent / "prereg"))
    ap.add_argument("--private-dir", default=str(DEFAULT_PRIVATE_DIR))
    ap.add_argument("--refresh", action="store_true", help="rewrite the table of an existing record; the clause list is kept")
    a = ap.parse_args()
    out, priv = Path(a.out_dir), Path(a.private_dir)
    listing = out / "vendor_terms_v0_64.txt"
    kept = ""
    if listing.exists():
        if not a.refresh:
            print(f"[v64] REFUSED: {listing} exists (use --refresh to rewrite the table and keep the clause list)", file=sys.stderr)
            return 2
        kept = split_kept(listing.read_text(encoding="utf-8"))
    try:
        priv.resolve().relative_to(HERE.parents[2].resolve())
        print(f"[v64] REFUSED: the private folder {priv} is inside the repository", file=sys.stderr)
        return 2
    except ValueError:
        pass
    priv.mkdir(parents=True, exist_ok=True)
    lines = list(HEADER)
    for name, url in PAGES:
        t = datetime.now(timezone.utc).isoformat(timespec="seconds")
        status, body = fetch(url)
        (priv / f"{name}.html").write_bytes(body)
        lines.append(f"{name} | {url} | {t} | {status} | {len(body)} | {hashlib.sha256(body).hexdigest()} | {PRIVATE_NOTE}")
    if not kept:
        kept = "\n\nClauses relied on (output use, benchmarking, publication, acceptable use): TO BE WRITTEN BY THE PRE-REGISTRANT after reading the pages above.\n"
    listing.write_text("\n".join(lines) + kept, encoding="utf-8")
    print("\n".join(lines[2:]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
