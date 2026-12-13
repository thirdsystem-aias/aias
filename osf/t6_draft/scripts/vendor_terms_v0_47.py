#!/usr/bin/env python3
"""
vendor_terms_v0_47.py -- AIAS v0.47 (t6): record the public terms pages of the three vendors (lock-day step).

Plain public GETs: no key, no cookie, no account, no model call. The raw copy of each page goes to a PRIVATE folder
(default: a folder named v47_vendor_pages in the user's home folder, outside the repository); the vendors' pages are not redistributed. The
repository record osf/v47/prereg/vendor_terms_v0_47.txt keeps the URL, the UTC time of the request, the HTTP status, the
byte count and the SHA-256 of each page, with the file column reading "private copy, not deposited".

The clauses relied on are written by hand under the table. A re-run of this script (needs --refresh when the record
exists) rewrites the table and keeps everything from the first blank line on (the clause list) exactly as it is.

Usage: python3 osf/v47/scripts/vendor_terms_v0_47.py [--private-dir DIR] [--out-dir DIR] [--refresh]
"""
import argparse
import hashlib
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_PRIVATE_DIR = Path.home() / "ThirdSystem_private" / "v47_vendor_pages"
PRIVATE_NOTE = "private copy, not deposited"
PAGES = [("anthropic_commercial_terms", "https://www.anthropic.com/legal/commercial-terms"),
         ("anthropic_usage_policy", "https://www.anthropic.com/legal/aup"),
         ("openai_terms_of_use", "https://openai.com/policies/terms-of-use"),
         ("openai_usage_policies", "https://openai.com/policies/usage-policies"),
         ("openai_service_terms", "https://openai.com/policies/service-terms"),
         ("google_gemini_api_terms", "https://ai.google.dev/gemini-api/terms")]
# Read at the lock: Anthropic Commercial Terms and Usage Policy; OpenAI terms, usage policies and service terms (web search,
# data use); Google Gemini API Additional Terms (Grounding with Google Search is not used at t6; paid-tier data use).
# The URLs are checked at the lock: a page that moved is recorded with its status and its replacement added by hand.
HEADER = ["AIAS v0.47: vendor terms pages recorded (public GET, no key). Provenance only. Raw copies are kept in a private folder and are not deposited.",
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
    listing = out / "vendor_terms_v0_47.txt"
    kept = ""
    if listing.exists():
        if not a.refresh:
            print(f"[v47] REFUSED: {listing} exists (use --refresh to rewrite the table and keep the clause list)", file=sys.stderr)
            return 2
        kept = split_kept(listing.read_text(encoding="utf-8"))
    try:
        priv.resolve().relative_to(HERE.parents[2].resolve())
        print(f"[v47] REFUSED: the private folder {priv} is inside the repository", file=sys.stderr)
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
        kept = "\n\nClauses relied on (output use, benchmarking, publication, acceptable use): TO BE WRITTEN BY THE PRE-REGISTRANT after reading the pages above [VERIFY AT LOCK].\n"
    listing.write_text("\n".join(lines) + kept, encoding="utf-8")
    print("\n".join(lines[2:]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
