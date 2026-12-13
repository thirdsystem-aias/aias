#!/usr/bin/env python3
"""
vendor_terms_v0_47.py -- AIAS v0.47 (t6): record the public terms pages of the three vendors and the model, pricing and
deprecation pages behind sections 4.3 and 4.5 (lock-day step).

Plain public GETs: no key, no cookie, no account, no model call. The raw copy of each page goes to a PRIVATE folder
(default: a folder named v47_vendor_pages in the user's home folder, outside the repository); the vendors' pages are not redistributed. The
repository record osf/v47/prereg/vendor_terms_v0_47.txt keeps the URL, the UTC time of the request, the HTTP status, the
byte count and the SHA-256 of each page, with the file column reading "private copy, not deposited". It holds 20 pages:
the six terms pages; Google's six pages of section 4.3; Anthropic's models, deprecations and pricing pages; and OpenAI's
GPT-6.3 Astra, GPT-6 Astra, models, pricing and deprecations pages (sections 4.3 and 4.5).

The clauses relied on are written by hand under the table. A re-run of this script (needs --refresh when the record
exists) rewrites the table and keeps everything from the first blank line on (the clause list) exactly as it is. Run it again on 2027-02-11 with --refresh for the availability record if the pages changed.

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
# Pages behind sections 4.3 (panel and availability) and 4.5 (prices): the same plain public GETs.
MODEL_PAGES = [("google_deprecations", "https://aistudio.google.com/docs/deprecations"),
               ("google_changelog", "https://aistudio.google.com/docs/changelog"),
               ("google_model_gemini_4_carbon", "https://aistudio.google.com/docs/models/gemini-4-carbon"),
               ("google_model_gemini_4_argon", "https://aistudio.google.com/docs/models/gemini-4-argon"),
               ("google_pricing", "https://aistudio.google.com/docs/pricing"),
               ("google_whats_new_gemini_4_carbon", "https://aistudio.google.com/docs/whats-new-gemini-4-carbon"),
               ("anthropic_models_fable_5_2", "https://platform.claude.com/docs/en/models/fable-5-2/overview"),
               ("anthropic_deprecations", "https://platform.claude.com/docs/en/about-claude/model-deprecations"),
               ("anthropic_pricing", "https://platform.claude.com/docs/about-claude/pricing"),
               ("openai_model_gpt_6_3_astra", "https://developers.openai.com/api/docs/models/gpt-6.3-astra.md"),
               ("openai_model_gpt_6_astra", "https://developers.openai.com/docs/models/gpt-6-astra"),
               ("openai_models", "https://developers.openai.com/api/docs/models"),
               ("openai_pricing", "https://developers.openai.com/api/docs/pricing"),
               ("openai_deprecations", "https://developers.openai.com/api/docs/deprecations")]
ALL_PAGES = PAGES + MODEL_PAGES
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
    for name, url in ALL_PAGES:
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
