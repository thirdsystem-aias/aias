#!/usr/bin/env python3
"""
lock_manifest_v1_34.py -- AIAS(TM) v1.34: write / check the lock manifest. No model is called.

  python3 lock_manifest_v1_34.py                    -> osf/methodology/v1_34/prereg/LOCK_MANIFEST_v1_34.sha256
  python3 lock_manifest_v1_34.py --check            -> exit 1 if the manifest on disk differs from a rebuild
  python3 lock_manifest_v1_34.py --check-upload DIR -> exit 1 if DIR holds a design-notes file, a vendor page, a held-study name,
                                                       a local user-folder path or a key-like string

Modelled on v0.64's lock_manifest_v0_64.py (git show v0.64-prereg-r3:osf/v64/scripts/lock_manifest_v0_64.py). Format:
    # pinned_blob <git blob>  git:<tag>:<path>        (the pins of config_v1_34.PINNED_TAG_BLOBS, read from git)
    # frozen_input <sha256>  git:<ref>:<path>          (archived inputs read from git objects: config_v1_34.FROZEN_INPUTS, the
                                                       t5 raw record and its coded tables, FROZEN_INPUTS_T4, the t4 ones, and
                                                       t6's locked pre-registration once T6_LOCK_TAG is pinned)
    <sha256>  <path relative to the repository root>   (checkable with `shasum -a 256 -c`)
Listed (pre-registration section 14): every file in osf/methodology/v1_34/prereg/ except the manifest itself (the text, the L3
record, the power note, the dry-run and calibration records, the Stage 0 rehearsal, the vendor-terms record), the v1.34 scripts and
tests, the decision record of the anchor folder, and the files of earlier studies the scripts import or read
(scripts/dependencies_v1_34.txt, one path per line, itself listed). The write mode refuses unless the vendor-terms record and
the model-slot record exist in prereg/ (both are written before the lock; section 14). Not listed: the anchor file written after the deposit, the
stage0 and stage1 output folders (written after the lock), the internal design-notes file (never in an upload folder), __pycache__.
"""
import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import config_v1_34 as CFG  # noqa: E402

ROOT = Path(os.environ.get("AIAS_ROOT", str(HERE.parents[3])))
MANIFEST = ROOT / CFG.MANIFEST
DEPS_FILE = ROOT / CFG.DEPENDENCIES_FILE


def dependencies():
    if not DEPS_FILE.exists():
        return []
    return [ln.strip() for ln in DEPS_FILE.read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]


def _git_blob(ref, path):
    r = subprocess.run(["git", "-C", str(ROOT), "show", f"{ref}:{path}"], capture_output=True)
    if r.returncode:
        raise SystemExit(f"[v134] cannot read {path} at {ref}")
    return r.stdout


def header_lines():
    out = []
    for (tag, path), blob in sorted(CFG.PINNED_TAG_BLOBS.items()):
        r = subprocess.run(["git", "-C", str(ROOT), "rev-parse", f"{tag}:{path}"], capture_output=True, text=True)
        if r.stdout.strip() != blob:
            raise SystemExit(f"[v134] {tag}:{path} is {r.stdout.strip() or 'missing'}, not the pinned {blob}")
        out.append(f"# pinned_blob {blob}  git:{tag}:{path}\n")
    for ref, path in CFG.frozen_inputs_all():
        out.append(f"# frozen_input {hashlib.sha256(_git_blob(ref, path)).hexdigest()}  git:{ref}:{path}\n")
    return out


def files():
    pre = ROOT / CFG.PREREG_DIR
    out = sorted(p for p in pre.rglob("*") if p.is_file() and p != MANIFEST and not p.name.startswith(".")
                 and p.name != CFG.FORBIDDEN_NAME and "vendor_pages" not in p.parts and "__pycache__" not in p.parts)
    sc = ROOT / CFG.SCRIPTS_DIR
    for sub in (sc, sc / "tests"):
        out += sorted(p for p in sub.iterdir() if p.is_file() and p.suffix in (".py", ".txt", ".sh"))
    out.append(ROOT / CFG.DECISION_FILE)
    rel = [p.relative_to(ROOT).as_posix() for p in out] + dependencies()
    seen, uniq = set(), []
    for p in rel:
        if p not in seen:
            seen.add(p)
            uniq.append(p)
    return uniq


# built from parts so that this file does not contain them
_FORBIDDEN_TEXT = ("v0." + "38", "v0." + "39", "v0_" + "38", "v0_" + "39", "/" + "Users" + "/")
_KEY_LIKE = re.compile(r"\b(?:sk|pk|rk)-[A-Za-z0-9_\-]{16,}|\bAKIA[0-9A-Z]{16}\b|\bgh[pousr]_[A-Za-z0-9]{30,}|\bAIza[0-9A-Za-z_\-]{30,}"
                       r"|Bearer\s+[A-Za-z0-9._\-]{20,}|API_KEY\s*[=:]\s*[\"']?[A-Za-z0-9_\-]{12,}")


def upload_problems(d):
    """Content checks on a folder bound for OSF: no design-notes file, no vendor pages (a vendor_pages folder or a saved copy of a
    vendor page), none of the held-study names, no local user-folder path, no key-like string (SHA-256 records are not key-like).
    Names the file and the rule, never the matched text."""
    d = Path(d)
    out = []
    for p in sorted(d.rglob("*")):
        rel = p.relative_to(d).as_posix()
        if p.is_dir():
            if p.name == "vendor_pages":
                out.append(f"{rel}: vendor pages folder")
            continue
        if p.name == CFG.FORBIDDEN_NAME:
            out.append(f"{rel}: design-notes file")
        if p.parent.name == "vendor_pages" or p.name in ("terms_of_service.html", "acceptable_use_policy.html",
                                                          "pricing_rate_limits.html", "models.html"):
            out.append(f"{rel}: saved copy of a vendor page")
        if p.suffix in (".pyc", ".png", ".pdf") or "__pycache__" in p.parts:
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for tok in _FORBIDDEN_TEXT:
            if tok in text:
                out.append(f"{rel}: contains a forbidden token ({'path' if tok.startswith('/') else 'name'} rule)")
        for m in _KEY_LIKE.finditer(text):
            out.append(f"{rel}: key-like string ({m.group(0)[:3]}...)")
            break
    return out


def missing_records(root=None):
    """The two records the lock needs before the manifest is written: the vendor-terms record and the model-slot record."""
    root = Path(root or ROOT)
    return [p for p in (CFG.VENDOR_TERMS, CFG.MODEL_SLOTS) if not (root / p).exists()]


def lock_day_problems(prereg_text=None, tag=None, cfg=None):
    """Checks made before the manifest is written (lock order, section 14): the tag name in the config, the revision named in the
    text's header and the tag about to be pushed agree (N8), t6's two tag names and its lock tag are pinned (decision 4, B3, S3).
    Returns a list of problems; empty when the lock-day settings are consistent."""
    cfg = cfg or CFG
    tag = tag or cfg.PREREG_TAG
    text = prereg_text if prereg_text is not None else (ROOT / cfg.PREREG_FILE).read_text(encoding="utf-8")
    out = []
    m = re.fullmatch(r"v1\.34-prereg-r(\d+)", tag)
    if not m:
        out.append(f"PREREG_TAG {tag!r} is not of the form v1.34-prereg-rN")
    else:
        head = text.split("\n## §20", 1)[0]          # the whole text before the change log (which holds the old r0 path with DRAFT)
        locked = re.search(r"\*\*r%s\b[^*\n]*\.\*\*" % m.group(1), head)
        hits = []                                       # where DRAFT or Not locked still stands, named once each
        in_header = True
        for i, ln in enumerate(head.splitlines(), 1):
            if ln.startswith("## "):
                in_header = False
            if "Not locked" in ln or re.search(r"\bDRAFT\b", ln):
                where = ("the header" if in_header else "the Status row of §1.1" if ln.startswith("| Status")
                         else "section 14 item 1" if ln.startswith("1. This file") else f"line {i}")
                if where not in hits:
                    hits.append(where)
        for where in hits:
            out.append(f"{where} does not read as locked revision r{m.group(1)} (it must name r{m.group(1)}, without DRAFT or Not locked)")
        if not locked and "the header" not in hits:
            out.append(f"the header does not name locked revision r{m.group(1)}")
    for name in ("T6_ACQ_TAG", "T6_SCORED_TAG", "T6_LOCK_TAG"):
        if not getattr(cfg, name, None):
            out.append(f"{name} is not pinned in the config")
    return out


def build():
    body = "".join(f"{hashlib.sha256((ROOT / p).read_bytes()).hexdigest()}  {p}\n" for p in files())
    return "".join(header_lines()) + body


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if "--check-upload" in argv:
        d = Path(argv[argv.index("--check-upload") + 1])
        hits = upload_problems(d)
        print("REFUSED: " + "; ".join(hits) if hits else
              f"upload folder clean: {d.name} (no design notes, vendor pages, held-study names, local paths or key-like strings)")
        return 1 if hits else 0
    if "--check" not in argv:
        miss = missing_records()
        if miss:
            print("REFUSED: the manifest is written after " + " and ".join(Path(m).name for m in miss) + " exist (lock order, section 14)")
            return 1
        bad = lock_day_problems()
        if bad:
            print("REFUSED: " + "; ".join(bad) + " (lock order: t6, then v1.34, then the calibration; section 14)")
            return 1
    text = build()
    if "--check" in argv:
        same = MANIFEST.exists() and MANIFEST.read_text(encoding="utf-8") == text
        print(("manifest up to date: " if same else "manifest DIFFERS from a rebuild: ") + MANIFEST.relative_to(ROOT).as_posix())
        return 0 if same else 1
    MANIFEST.write_text(text, encoding="utf-8")
    print(f"{sum(1 for ln in text.splitlines() if ln and not ln.startswith('#'))} files -> {MANIFEST.relative_to(ROOT).as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
