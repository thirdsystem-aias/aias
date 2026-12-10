#!/usr/bin/env python3
"""
lock_manifest_v0_64.py -- AIAS(TM) v0.64: write / check the lock manifest. No model is called.

  python3 osf/v64/scripts/lock_manifest_v0_64.py            -> osf/v64/prereg/LOCK_MANIFEST_v0_64.sha256
  python3 osf/v64/scripts/lock_manifest_v0_64.py --check    -> exit 1 if the manifest on disk differs from a rebuild

Format (as v0.45, plus a header the collection script reads):
    # pinned_model_id: <id of the interface-check record>
    <sha256>  <path relative to the repository root>      (checkable with `shasum -a 256 -c`)
Listed (draft section 10): every file in osf/v64/prereg/ except the manifest itself (so the pre-registration text, the
probe file and its SHA-256, the interface-check record, the dry run, the power note, the cost estimate, the G2 record);
the v0.64 scripts and tests (NOT osf/v64/DEVIATIONS.md: entries are appended after the lock, and its lock-time text is fixed by the tag); and the files of earlier phases the scripts
import or read (scripts/dependencies_v0_64.txt, one path per line, itself listed; unchanged files at their scored
or locked versions). Also recorded, as `# frozen_input <sha256>  git:<ref>:<path>` comment lines, the SHA-256 of the frozen
panel files that are read from git objects and not from the tree: the panel's S-Q t5 tables (tag v0.45-scored), the
primary t5 tables and raw file (tag v0.45-scoring-locked), v0.46's predictors and results (commit 33e3fbb0). Not listed:
osf/v64/data (written after the lock), __pycache__. osf/v64/DESIGN_NOTES.md is internal and must NEVER be in any upload
folder: `--check-upload DIR` exits 1 if a file of that name is anywhere under DIR.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("AIAS_ROOT", str(HERE.parents[2])))
V64 = ROOT / "osf/v64"
MANIFEST = V64 / "prereg/LOCK_MANIFEST_v0_64.sha256"
INTERFACE = V64 / "prereg/interface_check_v0_64.json"
DEPS_FILE = V64 / "scripts/dependencies_v0_64.txt"


def dependencies():
    if not DEPS_FILE.exists():
        return []
    return [l.strip() for l in DEPS_FILE.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]


FROZEN = [("v0.45-scored", f"osf/v45/sensitivity/out/coded_t5/v{n}_phase_{ph}.csv") for n in (19, 20, 21, 22, 23) for ph in ("a", "b")] + \
         [("v0.45-scoring-locked", f"osf/v45/data/coded/v{n}_phase_{ph}.csv") for n in (19, 20, 21, 22, 23) for ph in ("a", "b")] + \
         [("v0.45-scoring-locked", "osf/v45/data/t5_raw.jsonl"), ("v0.45-scoring-locked", "osf/v45/data/judge_parity_J1_v0_45.json"),
          ("33e3fbb0", "osf/v46/data/coded/v46_predictors.csv"), ("33e3fbb0", "osf/v46/data/v46_results.json"),
          ("33e3fbb0", "osf/v46/prereg/d7_fisker_v0_46.json")]


def frozen_lines():
    out = []
    for ref, path in FROZEN:
        b = subprocess.run(["git", "-C", str(HERE.parents[2]), "show", f"{ref}:{path}"], capture_output=True, check=True).stdout
        out.append(f"# frozen_input {hashlib.sha256(b).hexdigest()}  git:{ref}:{path}\n")
    return out


def files():
    out = []   # osf/v64/DEVIATIONS.md is NOT listed: entries are appended after the lock (sections 4.7, 5.3); Entry 0 is fixed by the tag
    out += sorted(p for p in (V64 / "prereg").rglob("*") if p.is_file() and p != MANIFEST and not p.name.startswith(".")
                  and p.name != "DESIGN_NOTES.md" and "vendor_pages" not in p.parts)
    for sub in ("scripts", "scripts/tests"):
        out += sorted(p for p in (V64 / sub).iterdir() if p.is_file() and p.suffix in (".py", ".txt", ".sh"))
    return [p.relative_to(ROOT).as_posix() for p in out] + dependencies()


_FORBIDDEN_TEXT = ("v0." + "38", "v0." + "39", "/" + "Users" + "/")   # built from parts so that this file does not contain them
_KEY_LIKE = re.compile(r"\b(?:sk|pk|rk)-[A-Za-z0-9_\-]{16,}|\bAKIA[0-9A-Z]{16}\b|\bgh[pousr]_[A-Za-z0-9]{30,}|\bAIza[0-9A-Za-z_\-]{30,}"
                       r"|Bearer\s+[A-Za-z0-9._\-]{20,}|META_API_KEY\s*[=:]\s*[\"']?[A-Za-z0-9_\-]{12,}")


def upload_problems(d):
    """Content checks on a folder bound for OSF (the pre-registration, scripts or anchor): no DESIGN_NOTES.md, no vendor pages
    (a vendor_pages folder or a saved copy of Meta's pages), none of the held-study names, no local user-folder path, no key-like
    string (SHA-256 records are not key-like). Names the file and the rule, never the matched text."""
    d = Path(d)
    out = []
    for p in sorted(d.rglob("*")):
        rel = p.relative_to(d).as_posix()
        if p.is_dir():
            if p.name == "vendor_pages":
                out.append(f"{rel}: vendor pages folder")
            continue
        if p.name == "DESIGN_NOTES.md":
            out.append(f"{rel}: DESIGN_NOTES.md")
        if p.parent.name == "vendor_pages" or p.name in ("terms_of_service.html", "acceptable_use_policy.html", "pricing_rate_limits.html", "models.html"):
            out.append(f"{rel}: saved copy of a vendor page")
        if p.suffix in (".pyc", ".png", ".pdf") or "__pycache__" in p.parts:
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for tok in _FORBIDDEN_TEXT:
            if tok in text:
                out.append(f"{rel}: contains {tok!r}")
        for m in _KEY_LIKE.finditer(text):
            out.append(f"{rel}: key-like string ({m.group(0)[:3]}...)")
            break
    return out


def pinned_model_id():
    if not INTERFACE.exists():
        raise SystemExit("[v64] the interface-check record is missing: no pinned model id to write (section 4.3)")
    pid = json.loads(INTERFACE.read_text(encoding="utf-8")).get("pinned_model_id")
    if not pid:
        raise SystemExit("[v64] the interface-check record names no pinned_model_id")
    return pid


def build():
    body = "".join(f"{hashlib.sha256((ROOT / p).read_bytes()).hexdigest()}  {p}\n" for p in files())
    return f"# pinned_model_id: {pinned_model_id()}\n" + "".join(frozen_lines()) + body


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if "--check-upload" in argv:
        d = Path(argv[argv.index("--check-upload") + 1])
        hits = upload_problems(d)
        print("REFUSED: " + "; ".join(hits) if hits else f"upload folder clean: {d.name} (no DESIGN_NOTES, vendor pages, held-study names, local paths or key-like strings)")
        return 1 if hits else 0
    text = build()
    if "--check" in argv:
        same = MANIFEST.exists() and MANIFEST.read_text(encoding="utf-8") == text
        print(("manifest up to date: " if same else "manifest DIFFERS from a rebuild: ") + str(MANIFEST.relative_to(ROOT)))
        return 0 if same else 1
    MANIFEST.write_text(text, encoding="utf-8")
    print(f"{sum(1 for l in text.splitlines() if l and not l.startswith('#'))} files -> {MANIFEST.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
