"""Shared helpers for the J recompute. Read-only access to the program repository via `git show`.

No working tree is touched; every input is read at a fixed commit. No network, no model calls.
"""
import ast
import csv
import io
import json
import re
import subprocess
import os
import unicodedata

# The repository is the one that holds this script (any checkout or worktree of it).
REPO = subprocess.run(["git", "-C", os.path.dirname(os.path.abspath(__file__)), "rev-parse", "--show-toplevel"],
                      check=True, capture_output=True, text=True).stdout.strip()
BASE = "94f6618"          # aias-2-0-data-locked
V18_RESULTS = "85d2202"   # v1.8-results-r1
V18_PREREG = "16ae2ae"    # v1.8-prereg-r4

PANEL = ["claude-opus-4-5", "claude-sonnet-4-5", "gpt-4o",
         "gpt-4o-mini", "gemini-2.5-flash", "gemini-2.5-flash-lite"]
M = 6
F = 6


def show(commit, path, binary=False):
    out = subprocess.run(["git", "-C", REPO, "show", f"{commit}:{path}"],
                         check=True, capture_output=True)
    return out.stdout if binary else out.stdout.decode("utf-8")


def blob(commit, path):
    out = subprocess.run(["git", "-C", REPO, "rev-parse", f"{commit}:{path}"],
                         check=True, capture_output=True)
    return out.stdout.decode().strip()


def read_csv(commit, path):
    return list(csv.DictReader(io.StringIO(show(commit, path))))


def read_json(commit, path):
    return json.loads(show(commit, path))


# --- brand-name matching: my own implementation of the v1.4 rule -------------
# (NFKD, drop combining marks, lowercase, \b + escaped name + \b). The re-code
# reads U+2019 and U+2018 as a straight apostrophe before matching.
def norm(s, recode):
    if recode:
        s = s.replace("’", "'").replace("‘", "'")
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return s.lower()


def make_matcher(brands, recode):
    pats = {b: re.compile(r"\b" + re.escape(norm(b, recode)) + r"\b") for b in brands}

    def found(text):
        if not text:
            return set()
        t = norm(text, recode)
        return {b for b, p in pats.items() if p.search(t)}
    return found


def registry_brands(sub, commit=BASE):
    """Brand names for the raw-text substrates, in registry order."""
    if sub in ("v0.20", "v0.21"):
        reg = read_json(commit, f"prereg/v0_{sub[-2:]}_registry.json")
        out = []
        for ck, cv in reg["cells"].items():
            for b in cv.get("brands", []):
                out.append(b["name"] if isinstance(b, dict) else b)
        return out
    if sub == "v0.22":
        src = show(commit, "prereg/v0_22_automotive_content.py")
        tree = ast.parse(src)
        for node in tree.body:
            if isinstance(node, ast.Assign) and any(
                    isinstance(t, ast.Name) and t.id == "REGISTRY" for t in node.targets):
                reg = ast.literal_eval(node.value)
                return [b for names in reg.values() for b in names]
        raise RuntimeError("REGISTRY not found")
    raise ValueError(sub)


# --- per-wave frame-level surfacing for the five omnibus substrates ----------
def frames_raw_text(sub, path, recode, commit=BASE, with_order=False):
    """{brand: {model: set(frame_id)}} for v0.20/21/22 phase_b CSV (any channel).
    order[b]: models in the order the v1.8 scorer's dict would hold them (first detection)."""
    brands = registry_brands(sub)
    match = make_matcher(brands, recode)
    out = {b: {m: set() for m in PANEL} for b in brands}
    order = {b: [] for b in brands}
    for r in read_csv(commit, path):
        m = r["model"]
        if m not in PANEL:
            continue
        for b in match(r["response_text"]):
            out[b][m].add(r["frame_id"])
            if m not in order[b]:
                order[b].append(m)
    return (out, order) if with_order else out


def counts_raw_text(sub, path, recode, commit=BASE):
    """Per (brand, model) number of RESPONSES that name the brand (the v0.31 count path)."""
    brands = registry_brands(sub)
    match = make_matcher(brands, recode)
    out = {b: {m: 0 for m in PANEL} for b in brands}
    for r in read_csv(commit, path):
        m = r["model"]
        if m not in PANEL:
            continue
        for b in match(r["response_text"]):
            out[b][m] += 1
    return out


def frames_v19(path, commit=BASE, with_order=False):
    rows = read_csv(commit, path)
    out, order = {}, {}
    for r in rows:
        b, m = r["brand"], r["panel_model"]
        if m not in PANEL:
            continue
        out.setdefault(b, {mm: set() for mm in PANEL})
        order.setdefault(b, [])
        hit = str(r["mentioned"]).strip() == "1"
        if m not in order[b] and (hit or not FIRST_MENTION_ORDER[0]):
            order[b].append(m)
        if hit:
            out[b][m].add(r["frame"])
    return (out, order) if with_order else out


# v1.8's scorer keys a brand's model dict on the first row of (brand, model) for v0.19 and on the
# first record for v0.23; v0.41's load_wave keys it on the first MENTION. Only the float summation
# order of J depends on it. Set FIRST_MENTION_ORDER[0] = True for the v0.41/v1.9 order.
FIRST_MENTION_ORDER = [False]


def frames_v23(path, commit=BASE, with_order=False):
    data = read_json(commit, path)
    out, order = {}, {}
    for rec in data:
        m = rec.get("model_id")
        if m not in PANEL:
            continue
        for b, v in (rec.get("brand_mentions") or {}).items():
            out.setdefault(b, {mm: set() for mm in PANEL})
            order.setdefault(b, [])
            if m not in order[b] and (v or not FIRST_MENTION_ORDER[0]):
                order[b].append(m)
            if v:
                out[b][m].add(rec.get("probe_id"))
    return (out, order) if with_order else out


def counts_v23(path, commit=BASE):
    data = read_json(commit, path)
    out = {}
    for rec in data:
        m = rec.get("model_id")
        if m not in PANEL:
            continue
        for b, v in (rec.get("brand_mentions") or {}).items():
            out.setdefault(b, {mm: 0 for mm in PANEL})
            if v:
                out[b][m] += 1
    return out
