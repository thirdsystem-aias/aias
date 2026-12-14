#!/usr/bin/env python3
"""
lock_manifest_aias_4_0_calibration.py: AIAS(TM) 4.0 calibration pre-registration: write / check the lock manifest.
No model is called.

  python3 lock_manifest_aias_4_0_calibration.py                    -> writes prereg/LOCK_MANIFEST_aias_4_0_calibration.sha256
  python3 lock_manifest_aias_4_0_calibration.py --check            -> exit 1 if the manifest on disk differs from a rebuild
  python3 lock_manifest_aias_4_0_calibration.py --check-upload DIR -> exit 1 if DIR holds a design-notes file, a vendor page, a
                                                                      held-study name, a local user-folder path or a key-like string

Modelled on v1.34's lock_manifest_v1_34.py. Format:
    # pinned_blob <git blob>  git:<label>              (config.PINNED_BLOBS, existence and type read from git)
    # frozen_input <sha256>  git:<ref>:<path>          (archived inputs read from git objects, config.FROZEN_INPUTS)
    <sha256>  <path relative to the repository root>   (checkable with `shasum -a 256 -c`)
Listed: every file in osf/aias_4_0_calibration/prereg/ except the manifest, the scripts and tests, the decision record, and the
files named in scripts/dependencies_aias_4_0_calibration.txt. Not listed (upload set): earlier revisions of the pre-registration (config UPLOAD_EXCLUDE; recorded as `# upload_excluded` header lines), the anchor file (written after the deposit), the
outputs folder (written after the lock), __pycache__.
"""
import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import config_aias_4_0_calibration as CFG  # noqa: E402

ROOT = Path(os.environ.get("AIAS_ROOT", str(HERE.parents[2])))
MANIFEST = ROOT / CFG.MANIFEST
DEPS_FILE = ROOT / CFG.DEPENDENCIES_FILE


def dependencies():
    if not DEPS_FILE.exists():
        return []
    return [ln.strip() for ln in DEPS_FILE.read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]


def _git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True)


def header_lines():
    out = []
    for label, blob in sorted(CFG.PINNED_BLOBS.items()):
        r = _git("cat-file", "-t", blob)
        if r.stdout.decode().strip() != "blob":
            raise SystemExit(f"[aias-4-0-cal] pinned blob for {label} is missing")
        out.append(f"# pinned_blob {blob}  git:{label}\n")
    for ref, path in CFG.FROZEN_INPUTS:
        r = _git("show", f"{ref}:{path}")
        if r.returncode:
            raise SystemExit(f"[aias-4-0-cal] cannot read {path} at {ref}")
        out.append(f"# frozen_input {hashlib.sha256(r.stdout).hexdigest()}  git:{ref}:{path}\n")
    for name in CFG.UPLOAD_EXCLUDE:
        out.append(f"# upload_excluded  {name}  (earlier revision, kept in git history, not in the upload set)\n")
    return out


def files():
    pre = ROOT / CFG.PREREG_DIR
    out = sorted(p for p in pre.rglob("*") if p.is_file() and p != MANIFEST and not p.name.startswith(".")
                 and p.name != CFG.FORBIDDEN_NAME and "__pycache__" not in p.parts
                 and p.name not in CFG.UPLOAD_EXCLUDE)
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
# internal process names, built from parts so that this file does not contain them; the wording rules W1 to W11 of the locked
# AIAS 4.0 text are not matched
_INTERNAL = re.compile(r"\b" + "la" + r"nes?\b|\b" + "run" + r"ners?\b|\bco" + r"ordinators?\b|con" + r"trol chat|"
                       r"\bW(?:1[2-9]|[2-9][0-9]|[0-9]{3})\b", re.I)
_KEY_LIKE = re.compile(r"\b(?:sk|pk|rk)-[A-Za-z0-9_\-]{16,}|\bAKIA[0-9A-Z]{16}\b|\bgh[pousr]_[A-Za-z0-9]{30,}|\bAIza[0-9A-Za-z_\-]{30,}"
                       r"|Bearer\s+[A-Za-z0-9._\-]{20,}|API_KEY\s*[=:]\s*[\"']?[A-Za-z0-9_\-]{12,}")


def upload_problems(d):
    """Content checks on a folder bound for OSF. Names the file and the rule, never the matched text."""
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
        if p.name in CFG.UPLOAD_EXCLUDE:
            out.append(f"{rel}: earlier revision, left out of the upload set")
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
        if _INTERNAL.search(text):
            out.append(f"{rel}: internal process name")
    return out


def current_prereg():
    pre = ROOT / CFG.PREREG_DIR
    cur = [q for q in sorted(pre.glob("PRE_REGISTRATION_aias_4_0_calibration_r*.md")) if q.name not in CFG.UPLOAD_EXCLUDE]
    return cur[0] if len(cur) == 1 else None


def lock_day_problems(cfg=None, text=None, decision=None):
    """Checked before the manifest is written on the lock day: v1.34's tag and lock commit and t6's lock tag are pinned in the
    config, the pinned tag names the pinned commit, the text reads as locked (no DRAFT, no "cannot lock", no [VERIFY AT LOCK]
    left), and the decision record holds the lock-day go. Returns a list of problems; empty when the lock may proceed."""
    cfg = cfg or CFG
    out = []
    if cfg.V134_PREREG_TAG.endswith("rN"):
        out.append("V134_PREREG_TAG is still the placeholder")
    if not cfg.V134_LOCK_COMMIT:
        out.append("V134_LOCK_COMMIT is not set")
    else:
        r = _git("rev-parse", "--verify", f"{cfg.V134_PREREG_TAG}^{{commit}}")
        if r.stdout.decode().strip() != cfg.V134_LOCK_COMMIT:
            out.append("V134_PREREG_TAG does not name V134_LOCK_COMMIT")
    if not cfg.T6_LOCK_TAG:
        out.append("T6_LOCK_TAG is not set")
    if text is None:
        cur = current_prereg()
        text = cur.read_text(encoding="utf-8") if cur else ""
    head = text.split("\n## §16", 1)[0]          # the whole text before the change log, which keeps the old revisions' words
    if not text:
        out.append("no single current pre-registration file")
    if re.search(r"\bDRAFT\b", head) or "cannot lock" in head:
        out.append("the text before the change log does not read as locked (DRAFT or cannot lock)")
    if "[VERIFY AT LOCK]" in text:
        out.append(f"{text.count('[VERIFY AT LOCK]')} [VERIFY AT LOCK] mark(s) left in the text")
    if decision is None:
        dp = ROOT / cfg.DECISION_FILE
        decision = __import__("json").loads(dp.read_text(encoding="utf-8")) if dp.exists() else {}
    if not decision.get("lock_go"):
        out.append("the decision record holds no lock-day go")
    return out


def build():
    body = "".join(f"{hashlib.sha256((ROOT / p).read_bytes()).hexdigest()}  {p}\n" for p in files())
    return "".join(header_lines()) + body


def main(argv):
    if "--check-upload" in argv:
        i = argv.index("--check-upload")
        if i + 1 >= len(argv):
            print("usage: --check-upload DIR")
            return 2
        probs = upload_problems(argv[i + 1])
        for p in probs:
            print(f"[aias-4-0-cal] UPLOAD PROBLEM: {p}")
        print("[aias-4-0-cal] upload folder clean" if not probs else f"[aias-4-0-cal] {len(probs)} problem(s)")
        return 1 if probs else 0
    built = build()
    if "--check" in argv:
        if not MANIFEST.exists():
            print("[aias-4-0-cal] manifest missing")
            return 1
        if MANIFEST.read_text(encoding="utf-8") != built:
            print("[aias-4-0-cal] manifest differs from a rebuild")
            return 1
        print(f"[aias-4-0-cal] manifest matches ({built.count(chr(10))} lines)")
        return 0
    probs = lock_day_problems()
    if probs:
        for q in probs:
            print(f"[aias-4-0-cal] LOCK-DAY PROBLEM: {q}")
        print("[aias-4-0-cal] manifest not written")
        return 1
    MANIFEST.write_text(built, encoding="utf-8")
    print(f"[aias-4-0-cal] wrote {MANIFEST.relative_to(ROOT)} ({built.count(chr(10))} lines)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
