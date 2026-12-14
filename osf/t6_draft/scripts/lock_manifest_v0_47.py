#!/usr/bin/env python3
"""
lock_manifest_v0_47.py -- AIAS(TM) v0.47 (provisional number; t6 wave): write / check the lock manifest, and scan a folder
bound for OSF. No model is called. Adapted from v0.45's lock_manifest_v0_45.py and v0.64's lock_manifest_v0_64.py.

  python3 osf/v47/scripts/lock_manifest_v0_47.py                       -> osf/v47/prereg/LOCK_MANIFEST_v0_47.sha256
  python3 osf/v47/scripts/lock_manifest_v0_47.py --check               -> exit 1 if the manifest on disk differs from a rebuild
  python3 osf/v47/scripts/lock_manifest_v0_47.py --check-upload DIR    -> exit 1 if DIR holds a file that must not be deposited
  python3 osf/v47/scripts/lock_manifest_v0_47.py --check-upload DIR --data-mode   -> the same, with data mode for raw answer files

Format (checkable with `shasum -a 256 -c`):
    # lock_tag: <the lock tag>
    # frozen_input <sha256>  git:<ref>:<path>         (files of earlier phases read from git objects, not from the tree)
    <sha256>  <path relative to the repository root>
Listed: every file in osf/v47/prereg/ except the manifest itself (the locking text, the probe file and its parity record, the
cost estimate, the dry run, the availability template, the vendor-terms record, the GPT-6.3 Astra interface record, the
CHANGES files); the v0.47 scripts, fork parts and tests; the lock helpers (osf/v47/lock, so the anchor and the lock guard hash
them); the sensitivity script; the dependency list (scripts/dependencies_v0_47.txt, itself listed) and the files it names.
NOT listed: osf/v47/anchor/DEVIATIONS.md (entries are appended after the lock; its lock-time text is fixed by the tag),
osf/v47/data (written after the lock), __pycache__. acquire_v0_47.py --collect checks every listed file against its recorded
SHA-256 on disk (lock_guard).
`--check-upload` is the pre-deposit scan: no DESIGN_NOTES.md, no vendor-pages folder or saved vendor page, none of the held-study
names, no local user-folder path, no internal process name, no key-like string,
and the employer's name only in the locking text's declaration (it must not appear in any other deposited file). It names the file
and the rule, never the matched text.
Data mode (`--data-mode`) is for the data deposit after collection and applies only to raw model-answer files (a .jsonl file with
"raw" in its name). Verbatim answers can name the employer or hold a local-folder path, and they cannot be edited, so for those
files the employer-name rule and the generic local-path rules are skipped. Every other rule stays: key-like strings, held-study
names, internal process names and the author's own home path. Every other file in the folder is scanned as usual.
"""
import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("AIAS_ROOT", str(HERE.parents[2])))
V47 = ROOT / "osf/v47"
MANIFEST = V47 / "prereg/LOCK_MANIFEST_v0_47.sha256"
DEPS_FILE = V47 / "scripts/dependencies_v0_47.txt"
LOCK_TAG = "v0.47-prereg-r5"
PING = "prereg/gpt63_interface_ping_v0_47.json"
LOCKING_TEXT = "PRE_REGISTRATION_v0_47.md"
FROZEN = [("v0.42-acquisition-locked", "osf/v42/data/t4_raw.jsonl")] + \
         [("v0.45-scoring-locked", p) for p in ("osf/v45/data/t5_raw.jsonl", "osf/v45/v45_verdicts.json", "osf/v45/v45_unit_table.csv",
                                               "osf/v45/data/judge_parity_J1_v0_45.json")] + \
         [("v0.45-scoring-locked", f"osf/v45/data/coded/v{n}_phase_{ph}.csv") for n in (19, 20, 21, 22, 23) for ph in ("a", "b")]


def dependencies():
    if not DEPS_FILE.exists():
        return []
    return [l.strip() for l in DEPS_FILE.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]


def frozen_lines():
    out = []
    for ref, path in FROZEN:
        b = subprocess.run(["git", "-C", str(ROOT), "show", f"{ref}:{path}"], capture_output=True, check=True).stdout
        out.append(f"# frozen_input {hashlib.sha256(b).hexdigest()}  git:{ref}:{path}\n")
    return out


def files():
    out = sorted(p for p in (V47 / "prereg").rglob("*") if p.is_file() and p != MANIFEST and not p.name.startswith(".")
                 and p.name != "DESIGN_NOTES.md" and "vendor_pages" not in p.parts)
    for sub in ("scripts", "scripts/fork_parts", "scripts/tests", "lock", "sensitivity", "sensitivity/tests"):
        d = V47 / sub
        if d.exists():
            out += sorted(p for p in d.iterdir() if p.is_file() and p.suffix in (".py", ".txt", ".sh"))
    return [p.relative_to(ROOT).as_posix() for p in out] + dependencies()


# built from parts so that this file does not contain them
_FORBIDDEN_ANY = ("v0." + "38", "v0." + "39", "/" + "Users" + "/", "/" + "home" + "/", "control" + " chat")
_FORBIDDEN_RE = [re.compile(r"\blane\s+W?\d+\b", re.I), re.compile(r"\bW5\d\b")]
_FORBIDDEN_PROSE = [re.compile(r"\brunner\b", re.I)]          # only in .md and .txt files (code has legitimate runners)
_EMPLOYER = "Sam" + "sung"
_OWN_HOME = "/" + "Users" + "/" + "pab" + "lou"                    # the author's own home path: refused in every mode
_GENERIC_PATHS = ("/" + "Users" + "/", "/" + "home" + "/")          # skipped in data mode (model output)
_KEY_LIKE = re.compile(r"\b(?:sk|pk|rk)-[A-Za-z0-9_\-]{16,}|\bAKIA[0-9A-Z]{16}\b|\bgh[pousr]_[A-Za-z0-9]{30,}|\bAIza[0-9A-Za-z_\-]{30,}"
                       r"|Bearer\s+[A-Za-z0-9._\-]{20,}|[A-Z_]*API_KEY\s*[=:]\s*[\"']?[A-Za-z0-9_\-]{12,}")


def is_raw_answer_file(p):
    return p.suffix == ".jsonl" and "raw" in p.name


def upload_problems(d, data_mode=False):
    """Content checks on a folder bound for OSF. Names the file and the rule, never the matched text.
    data_mode relaxes the employer-name and generic local-path rules for raw model-answer files only (see the docstring)."""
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
        if p.parent.name == "vendor_pages" or p.suffix == ".html":
            out.append(f"{rel}: saved copy of a vendor page")
        if p.suffix in (".pyc", ".png", ".pdf") or "__pycache__" in p.parts:
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        relaxed = data_mode and is_raw_answer_file(p)
        if _OWN_HOME in text:
            out.append(f"{rel}: contains the author's own home path")
        for tok in _FORBIDDEN_ANY:
            if relaxed and tok in _GENERIC_PATHS:
                continue
            if tok in text:
                out.append(f"{rel}: contains a forbidden token ({tok[:4]}...)")
        for rx in _FORBIDDEN_RE:
            if rx.search(text):
                out.append(f"{rel}: contains an internal process name")
        if p.suffix in (".md", ".txt"):
            for rx in _FORBIDDEN_PROSE:
                if rx.search(text):
                    out.append(f"{rel}: contains an internal process name")
        if _EMPLOYER in text and p.name != LOCKING_TEXT and not relaxed:
            out.append(f"{rel}: names the employer outside the locking text's declaration")
        for m in _KEY_LIKE.finditer(text):
            out.append(f"{rel}: key-like string ({m.group(0)[:3]}...)")
            break
    return out


def build():
    if not (V47 / PING).exists():
        raise SystemExit(f"[v47] the GPT-6.3 Astra interface record is missing: {V47 / PING} (run the ping first, section 4.3)")
    if not (V47 / "prereg/vendor_terms_v0_47.txt").exists():
        raise SystemExit(f"[v47] the vendor-terms record is missing: {V47 / 'prereg/vendor_terms_v0_47.txt'} "
                         "(run scripts/vendor_terms_v0_47.py on lock day, step 0 item 2)")
    body = "".join(f"{hashlib.sha256((ROOT / p).read_bytes()).hexdigest()}  {p}\n" for p in files())
    return f"# lock_tag: {LOCK_TAG}\n" + "".join(frozen_lines()) + body


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if "--check-upload" in argv:
        d = Path(argv[argv.index("--check-upload") + 1])
        data_mode = "--data-mode" in argv
        hits = upload_problems(d, data_mode=data_mode)
        print("REFUSED: " + "; ".join(hits) if hits else
              f"upload folder clean: {d.name} (no DESIGN_NOTES, vendor pages, held-study names, local paths, internal names, "
              f"employer name outside the locking text, or key-like strings)")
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
