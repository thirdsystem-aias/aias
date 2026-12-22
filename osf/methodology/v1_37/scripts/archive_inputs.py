"""archive_inputs.py -- v1.37 (rival sets): pinned inputs and the corrected coding.

Every input is read with `git show COMMIT:PATH` and checked against its SHA-256. A mismatch halts.
No network, no model call. This module forms no pair of brands and computes no outcome: it returns
naming flags (which answer names which brand) and registries.
"""
import collections
import csv
import hashlib
import importlib.util
import io
import json
import re
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
C129 = "add3dac2beab3bf92dd0797f393263f1d040f502"   # five product categories, situation sets P0 and P1
C128 = "b92f1fec1b68f0d6639c443486a782a40ae236b0"   # eight service industries, situation halves A and B
C044 = "01058b6bd807970d225361cd19d62b6b2aec593b"   # coder and registries of the eight industries
C121 = "f79704615ae661bbf36871d9783eb4c7cc9b149a"   # registries of the five categories

PRODUCT = ("v0.19", "v0.20", "v0.21", "v0.22", "v0.23")
SERVICE = ("INS", "HOT", "GRO", "QSR", "APR", "PHA", "CVF", "FAS")
LABEL = {"v0.19": "audiophile headphones", "v0.20": "skincare", "v0.21": "cosmetics", "v0.22": "cars",
         "v0.23": "premium spirits", "INS": "car insurance", "HOT": "hotels", "GRO": "grocery", "QSR": "fast food",
         "APR": "clothing and department stores", "PHA": "pharmacies", "CVF": "convenience and fuel",
         "FAS": "luxury fashion"}
N_ANSWERS = {**{c: 252 for c in PRODUCT}, **{c: 126 for c in SERVICE}}

M129 = "osf/methodology/v1_29/data/coded_SQ/v112_mentions.csv"
M129_RAWQ = "osf/methodology/v1_29/data/coded/v112_mentions.csv"      # coding before the apostrophe fix (sensitivity)
R129 = "osf/methodology/v1_29/data/v129_raw_SQ.jsonl"
R128 = "osf/methodology/v1_28/data/v128_raw.jsonl"
R23 = "osf/methodology/v1_10/registries/v0_23_registry_v1_10.json"
CELLS = (("v0.20", "prereg/v0_20_registry.json"), ("v0.21", "prereg/v0_21_registry.json"),
         ("v0.22", "prereg/v0_22_registry.json"))
# The list of other spellings and short names of the matching check v1.36 (commit 04843738), copied unchanged. Only its
# clear classes are used: class 1, the registry name in another typography, and class 2, forms that point to one brand.
# Class 3 (ambiguous forms such as "MAC") and class 4 (near misses) are never used.
FORMS_FILE = Path(__file__).resolve().parents[1] / "prereg" / "forms_v1_36.csv"
FORMS_SHA = "a7258c5f48d7d7fd2544810efa6ec6f196c8885d773794f795d1bc1da633ea23"
CODINGS = ("corrected", "published", "before_apostrophe_fix")
PINS = json.loads((Path(__file__).resolve().parent / "pins.json").read_text())


class Halt(RuntimeError):
    pass


def blob(commit, path):
    r = subprocess.run(["git", "-C", str(REPO), "show", f"{commit}:{path}"], capture_output=True, timeout=90)
    if r.returncode:
        raise Halt(f"cannot read {path} at {commit[:8]}")
    got, want = hashlib.sha256(r.stdout).hexdigest(), PINS.get(f"{commit}:{path}")
    if got != want:
        raise Halt(f"SHA-256 mismatch for {path} at {commit[:8]}: {got} (pinned {want})")
    return r.stdout


def rows(commit, path):
    return list(csv.DictReader(io.StringIO(blob(commit, path).decode("utf-8-sig"))))


def jsonl(commit, path):
    return [json.loads(x) for x in blob(commit, path).decode("utf-8").split("\n") if x.strip()]


def _module(name, files, main):
    """Stage pinned source files in a new folder and import `main` from it."""
    tmp = Path(tempfile.mkdtemp(prefix="archive_"))
    for rel, data in files.items():
        dst = tmp / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(data)
    sys.dont_write_bytecode = True
    sys.path.insert(0, str((tmp / main).parent))
    try:
        spec = importlib.util.spec_from_file_location(name, tmp / main)
        mod = importlib.util.module_from_spec(spec)
        sys.modules[name] = mod
        spec.loader.exec_module(mod)
    finally:
        sys.path.pop(0)
    return mod, tmp


def service_coder():
    paths = [k.split(":", 1)[1] for k in PINS if k.startswith(C044)]
    mod, tmp = _module("code_v0_44_pinned", {p: blob(C044, p) for p in paths}, "osf/v44/scripts/code_v0_44.py")
    inds = mod.load_industries(tmp / "osf/v44/registries/industries_v0_44.csv")
    return mod, mod.load_registry(inds, base=tmp / "osf/v44")


def product_registry():
    """-> {category: {unit: {"name", "aliases", "tier"}}}. Premium spirits has no price-tier cell (tier None)."""
    out = {c: {} for c in PRODUCT}
    for r in rows(C121, "osf/v19/panel_registry_v0_19.csv"):
        out["v0.19"][r["brand"]] = {"name": r["brand"], "aliases": [r["brand"]], "tier": r["cell"][:1]}
    for cat, p in CELLS:
        for cell, d in json.loads(blob(C121, p))["cells"].items():
            for b in d["brands"]:
                out[cat][b["name"]] = {"name": b["name"], "aliases": [b["name"]], "tier": cell}
    for b in json.loads(blob(C121, R23))["brands"]:
        out["v0.23"][b["id"]] = {"name": b["brand"], "aliases": sorted({b["brand"], *b["aliases"]}), "tier": None}
    return out


# Brands with a declared tie to the author's employer's group (ownership or agency work); see the Declarations.
COI_NAMES = {"v0.19": ("Denon",), "v0.20": ("Eucerin",), "v0.22": ("Chevrolet", "BMW", "Bentley"),
             "v0.23": ("Jack Daniel's",)}
COI_IDS = {"GRO": ("GRO01",), "HOT": ("HOT03", "HOT05"), "INS": ("INS13",), "PHA": ("PHA06",),
           "QSR": ("QSR02", "QSR06", "QSR08", "QSR09", "QSR10", "QSR13", "QSR14")}


def coi_units(reg):
    out = {(c, u) for c, us in COI_IDS.items() for u in us}
    for c, names in COI_NAMES.items():
        hit = {(c, u) for u, d in reg[c].items() if d["name"] in names}
        if len(hit) != len(names):
            raise Halt(f"conflict-of-interest units not all found in {c}")
        out |= hit
    return out


# ---- the matching rules of v1.36, copied without change (the test compares them with the source commit)
DASH = dict.fromkeys(map(ord, "\u2010\u2011\u2012\u2013\u2014\u2015\u2212\ufe63\uff0d"), "-")
SPACE = dict.fromkeys(map(ord, "\u00a0\u2007\u2009\u200a\u202f\u3000"), " ")
APOS = dict.fromkeys(map(ord, "\u2018\u2019\u201b\u02bc\u2032\uff07\u0060\u00b4"), "'")
DROP = dict.fromkeys(map(ord, "\u00ad\u200b\u200c\u200d\u2060\ufeff"), None)
FOLD = {**DASH, **SPACE, **APOS, **DROP}


def fold(s, lower=True):
    """Plain dashes, spaces and apostrophes; no accents, no invisible characters; lower case. One character in gives at most
    one base character out, so positions stay close to the original."""
    s = unicodedata.normalize("NFKD", (s or "").translate(FOLD))
    s = "".join(c for c in s if not unicodedata.combining(c)).translate(FOLD)
    return s.lower() if lower else s


def name_regex(name):
    """Class 1: the registry name with any mix of dashes, spaces, dots, apostrophes and Markdown marks between its parts."""
    parts, out = re.findall(r"[a-z0-9]+", fold(name)), ""
    for x in parts[:-1]:      # never across a line break; across a full stop and a space only after a short part ("St. George")
        out += re.escape(x) + (r"[ \-'.*_/]*" if len(x) <= 2 else r"(?:[ \-'*_/]|\.(?! ))*")
    return re.compile(r"(?<![a-z0-9])" + out + re.escape(parts[-1]) + r"(?:'?s)?(?![a-z0-9])")


def form_regex(form):
    """Classes 2 and 3: the listed form as written after folding; spaces may be any run of spaces or a dash."""
    return re.compile(r"(?<![a-z0-9])" + r"[\s\-]+".join(re.escape(x) for x in re.split(r"[\s\-]+", fold(form))) + r"(?:'?s)?(?![a-z0-9])")


def clear_forms(reg):
    """{category: [(unit, [patterns])]}: class 1 for every brand and the class 2 forms on the locked list."""
    data = FORMS_FILE.read_bytes()
    if hashlib.sha256(data).hexdigest() != FORMS_SHA:
        raise Halt("the list of forms is not v1.36's")
    two = collections.defaultdict(list)
    for r in csv.DictReader(io.StringIO(data.decode("utf-8"))):
        if r["class"] == "2":
            two["v0." + r["substrate"][1:], r["brand"]].append(form_regex(r["form"]))
    known = {(c, d["name"]) for c, us in reg.items() for d in us.values()}
    if set(two) - known:
        raise Halt(f"forms for brands outside the registries: {sorted(set(two) - known)}")
    return {c: [(u, [name_regex(d["name"]), *two[c, d["name"]]]) for u, d in us.items()] for c, us in reg.items()}


def add_clear_forms(text, named, patterns):
    """Units of the answer after the rule: those the published coding found, and those a clear form names."""
    t = fold(text)
    return named | {u for u, ps in patterns if u not in named and any(p.search(t) for p in ps)}


def naming(coding="corrected"):
    """-> {category: [{cat, half, model, probe, run, named}]}, buying-situation questions only.
    corrected: the published coding, plus clear forms in the five product categories. published: as v1.29 scored it.
    before_apostrophe_fix: v1.29's first coding. The services are coded the same way in all three."""
    if coding not in CODINGS:
        raise Halt(f"unknown coding {coding}")
    out, ans = {}, {}
    for r in rows(C129, M129_RAWQ if coding == "before_apostrophe_fix" else M129):
        arm = r["probe_id"][:2]
        if arm not in ("P0", "P1"):
            continue
        a = ans.setdefault(r["call_id"], {"cat": r["substrate"], "half": "A" if arm == "P0" else "B",
                                          "model": r["model"], "probe": r["probe_id"], "run": int(r["run"]), "named": set()})
        if r["mentioned"] == "1":
            a["named"].add(r["brand"])
    coder, reg = service_coder()
    if coding == "corrected":
        text = {r["call_id"]: r["text"] for r in jsonl(C129, R129) if r["status"] == "ok"}
        pats = clear_forms(product_registry())
        for cid, a in ans.items():
            a["named"] = add_clear_forms(coder.strip_urls(text[cid]), a["named"], pats[a["cat"]])
    for a in ans.values():
        out.setdefault(a["cat"], []).append(a)
    recs = coder.dedupe_calls([dict(r, phase="B", frame_id=r["probe_id"]) for r in jsonl(C128, R128)
                               if r["role"] == "CEP"])
    named = {r["call_id"]: set() for r in recs}
    for r in coder.code_calls(recs, reg, strip=True)[1]:
        if r["mentioned"]:
            named[r["call_id"]].add(r["brand"])
    for r in recs:
        out.setdefault(r["substrate"], []).append(
            {"cat": r["substrate"], "half": r["half"], "model": r["model_requested"], "probe": r["probe_id"],
             "run": int(r["run"]), "named": named[r["call_id"]]})
    for c, n in N_ANSWERS.items():
        if len(out.get(c, [])) != n:
            raise Halt(f"{c}: {len(out.get(c, []))} answers, expected {n}")
    return out
