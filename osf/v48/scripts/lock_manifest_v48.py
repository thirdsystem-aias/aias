#!/usr/bin/env python3
"""AIAS v0.48 (Option B panel overlap, B1): write the lock manifest, the SHA-256 of every file the
pre-registration locks. No model is called and nothing is sent.

  python3 osf/v48/scripts/lock_manifest_v48.py            -> osf/v48/prereg/LOCK_MANIFEST_v0_48.sha256
  python3 osf/v48/scripts/lock_manifest_v48.py --check    -> exit 1 if the manifest on disk differs from a rebuild
Format: `<sha256>  <path relative to the repository root>` (checkable with `shasum -a 256 -c` from the root), as
v0.45 (osf/v45/scripts/lock_manifest_v0_45.py). Listed: DEVIATIONS.md; every file in osf/v48/prereg/ except the
manifest itself; every .py under osf/v48/scripts/, tests included; and the files of earlier phases that the kit
and its tests import, execute or read (DEPENDENCIES; the kit does not change them). Not listed: L5 data
(osf/v48/data/, written after the lock), the coder wrapper and scorer (written after the acquisition-locked tag,
pre-registration section 10), __pycache__.
"""
import hashlib
import os
import sys
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT", str(Path(__file__).resolve().parents[3])))
V48 = ROOT / "osf/v48"
MANIFEST = V48 / "prereg/LOCK_MANIFEST_v0_48.sha256"
DEPENDENCIES = [   # imported, executed or read by the v0.48 kit and its tests (files of earlier phases)
    # the five verbatim t1 runners and v0.19's call path, executed by run_acquisition_v48 (and by t3's dispatcher in the tests)
    "osf/v19/run_v0_19.py",                        # v0.19 runner: run_phase, on a copy of its query files without M2
    "protocol/__init__.py",                        # package init, executed by run_v0_19's `from protocol.providers import` (constants only)
    "protocol/providers.py",                       # v0.19 call path: call_anthropic, call_openai, call_google
    "scripts/run_acquisition_v20.py",              # v0.20 runner: run_phase_a, run_phase_b
    "scripts/run_acquisition_v21.py",              # v0.21 runner: run_phase_a, run_phase_b
    "scripts/run_acquisition_v22.py",              # v0.22 runner: main per phase (also a gated probe artifact)
    "scripts/acquire_v0_23.py",                    # v0.23 runner, probes inline: main per phase (also a gated probe artifact)
    # t3 (v0.41) records the kit is forked from or reads
    "osf/v41/scripts/run_acquisition_v41.py",      # t3 dispatcher: fork source of run_acquisition_v48; the tests' call-parity reference (852 calls)
    "osf/v41/scripts/v41_provenance.py",           # t3 sidecar: fork source of v48_provenance; imported by run_acquisition_v41 in the tests
    "osf/v41/prereg/acquisition_manifest_v41.md",  # source of the eight probe-artifact hashes the gate checks and of t3's served IDs (MC_Served)
    "osf/v41/data/v41_provenance.csv",             # read by cost_v48.py (token basis of section 7, prereg/cost_v48.json); t3's served IDs
    # probe artifacts the gate hashes (acquisition_manifest_v41.md), read by the runners or the dispatcher
    "osf/v19/phase_a_queries.jsonl",               # v0.19 Phase A queries (the fork drops the M2 rows in a copy)
    "osf/v19/phase_b_queries.jsonl",               # v0.19 Phase B queries (same)
    "osf/v19/thresholds_v0_19.json",               # v0.19 thresholds (hash gate only)
    "prereg/v0_20_registry.json",                  # v0.20 registry (M2 taken out of reference_panel in memory)
    "prereg/v0_21_registry.json",                  # v0.21 registry (same)
    "prereg/v0_22_automotive_content.py",          # v0.22 pre-registration module, passed explicitly (--prereg), executed by the runner's loader
]


def kit_scripts():
    out = []
    for sub in ("scripts", "scripts/tests"):
        out += sorted(p for p in (V48 / sub).glob("*.py") if p.is_file())
    every = {p for p in (V48 / "scripts").rglob("*.py") if p.is_file() and "__pycache__" not in p.parts}
    if set(out) != every:   # every .py under scripts/ must be listed
        sys.exit("lock_manifest_v48: .py files outside scripts/ and scripts/tests/: "
                 + ", ".join(sorted(p.relative_to(ROOT).as_posix() for p in every - set(out))))
    return out


def files():
    out = [V48 / "anchor/DEVIATIONS.md"]
    out += sorted(p for p in (V48 / "prereg").glob("*") if p.is_file() and p != MANIFEST and not p.name.startswith("."))
    out += kit_scripts()
    paths = [p.relative_to(ROOT).as_posix() for p in out] + DEPENDENCIES
    if len(set(paths)) != len(paths):
        sys.exit("lock_manifest_v48: a path is listed twice")
    return paths


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build():
    return "".join(f"{sha(p)}  {p}\n" for p in files())


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    text = build()
    if "--check" in argv:
        same = MANIFEST.exists() and MANIFEST.read_text(encoding="utf-8") == text
        print(("manifest up to date: " if same else "manifest DIFFERS from a rebuild: ") + str(MANIFEST.relative_to(ROOT)))
        return 0 if same else 1
    MANIFEST.write_text(text, encoding="utf-8")
    print(f"{text.count(chr(10))} files -> {MANIFEST.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
