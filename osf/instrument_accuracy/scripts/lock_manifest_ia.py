#!/usr/bin/env python3
"""lock_manifest_ia.py -- SHA-256 of every locked file, and the anchor file. No model is called.

(no option)  writes prereg/LOCK_MANIFEST_ia.sha256
--check      exit 1 if a file differs from the manifest
--anchor     after the tag is on origin: writes anchor/osf_anchor_ia.json naming the tag's commit
Not listed: DEVIATIONS.md (it grows by entries; the tag fixes its text at the lock), data/, __pycache__.
"""
import hashlib
import json
import sys
from datetime import datetime, timezone

import config_ia as K

MANIFEST = K.PREREG / "LOCK_MANIFEST_ia.sha256"
DEPS = ("osf/v19/acquire_v0_19.py osf/v19/panel_registry_v0_19.csv osf/v42/scripts/code_t4_v0_42.py osf/v45/scripts/code_t5_v0_45.py "
        "osf/v45/scripts/budget_v0_45.py osf/v45/prereg/probes_v0_45.jsonl prereg/v0_20_registry.json prereg/v0_21_registry.json "
        "prereg/v0_22_automotive_content.py prereg/v0_31_cpc_baseline_content.py prereg/v0_33_provider_asymmetry_content.py "
        "scripts/run_acquisition_v20.py scripts/run_acquisition_v21.py scripts/run_acquisition_v22.py scripts/score_v0_23.py "
        "scripts/score_v0_31.py scripts/score_v20.py scripts/score_v21.py scripts/score_v22.py scripts/score_v33.py").split()


def build():
    fs = [p for p in K.PREREG.iterdir() if p.is_file() and p != MANIFEST and "DRYRUN" not in p.name and not p.name.startswith(".")]
    fs += list((K.IA / "scripts").glob("*.py")) + list((K.IA / "scripts/tests").glob("*.py"))
    names = sorted(p.relative_to(K.ROOT).as_posix() for p in fs) + DEPS
    return "".join(f"{hashlib.sha256((K.ROOT / n).read_bytes()).hexdigest()}  {n}\n" for n in names)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--check"]:
        same = MANIFEST.exists() and MANIFEST.read_text(encoding="utf-8") == build()
        print("manifest up to date" if same else "manifest DIFFERS")
        sys.exit(0 if same else 1)
    if a == ["--anchor"]:
        from lock_ia import lock_commit
        commit = lock_commit()
        if MANIFEST.read_text(encoding="utf-8") != build():
            sys.exit("REFUSED: manifest differs from the files")
        K.ANCHOR.mkdir(exist_ok=True)
        (K.ANCHOR / "osf_anchor_ia.json").write_text(json.dumps(
            {"tag": K.PREREG_TAG, "commit": commit, "written_utc": datetime.now(timezone.utc).isoformat(),
             "manifest_sha256": hashlib.sha256(MANIFEST.read_bytes()).hexdigest()}, indent=1) + "\n", encoding="utf-8")
        print("anchor written for", commit)
    elif not a:
        MANIFEST.write_text(build(), encoding="utf-8")
        print(build().count("\n"), "files in the manifest")
    else:
        sys.exit(__doc__)
