"""inputs_v1_09.py: the list of input files: public branch, commit, path and SHA-256. It prints no line of any file.

--write   pins every file at the commit its branch has on origin now, and writes prereg/inputs_v1_09.json (before the lock only)
--check   every pinned file is there and has its SHA-256; prints the number of files, bytes and lines
"""
import hashlib
import json
import subprocess
import sys

import config_v1_09 as K

WHERE = {
    "v40_airlines": ("v0.40", "osf/v40/registries/out/airlines_current.csv"), "v40_banks": ("v0.40", "osf/v40/registries/out/banks_current.csv"),
    "v40_probes": ("v0.40", "osf/v40/prereg/probes_v0_40.json"), "v40_answers": ("v0.40-paper-r2", "osf/v40/data/v40_coded_answers.csv"),
    "v40_mentions": ("v0.40-paper-r2", "osf/v40/data/v40_mentions.csv"), "v40_raw": ("v0.40-paper-r2", "osf/v40/data/v40_raw.jsonl"),
    "v71_coded": ("v0.71", "osf/v71/data/v71_coded.csv"), "v71_pairs": ("v0.71", "osf/v71/prereg/pairs_v0_71.csv"), "v71_cities": ("v0.71", "osf/v71/prereg/cities_v0_71.csv"),
    "v71_probes": ("v0.71", "osf/v71/prereg/probes_v0_71.jsonl"),
    "v72_coded": ("v0.72", "osf/v72/data/v72_coded.csv"), "v72_brands": ("v0.72", "osf/v72/prereg/brands_v0_72.csv"), "v72_probes": ("v0.72", "osf/v72/prereg/probes_v0_72.jsonl"),
    "v73_coded": ("v0.73", "osf/v73/data/v73_coded.csv"), "v73_brands": ("v0.73", "osf/v73/prereg/brands_v0_73.csv"), "v73_probes": ("v0.73", "osf/v73/prereg/probes_v0_73.jsonl"),
    "v44_phase_b": ("v0.44", "osf/v44/data/coded/v44_phase_b.csv"), "v44_probes": ("v0.44", "osf/v44/prereg/probes_v0_44.jsonl"),
    "v44_INS": ("v0.44", "osf/v44/registries/ins_car_insurance.csv"), "v44_GRO": ("v0.44", "osf/v44/registries/gro_grocery_chains.csv"), "v44_PHA": ("v0.44", "osf/v44/registries/pha_pharmacies.csv"),
    # two published figures that stand beside every figure of this study (score_v1_09.context)
    "v93_counts": ("v0.93", "osf/v93/data/v93_counts.json"), "v95_result": ("v0.95", "osf/v95/data/v95_verdicts.json"),
}
ANSWERS = ("v40_answers", "v40_mentions", "v40_raw", "v71_coded", "v72_coded", "v73_coded", "v44_phase_b")     # the files that hold AI answers or their coding


def git(*a):
    r = subprocess.run(["git", *a], cwd=K.ROOT, capture_output=True)
    if r.returncode:
        sys.exit("git " + " ".join(a) + " failed")
    return r.stdout


def public(key):
    """The text of a pinned input that holds no answer: a list of brands, a size figure, the questions, or a published result. Refuses an answer file."""
    if key in ANSWERS:
        sys.exit(f"REFUSED: {key} holds answers")
    p = json.loads(K.INPUTS.read_text())["files"][key]
    blob = git("show", f"{p['commit']}:{p['path']}")
    if hashlib.sha256(blob).hexdigest() != p["sha256"]:
        sys.exit(f"REFUSED: {key} is not the pinned file")
    return blob.decode("utf-8")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--write"]:
        files = {}
        for key, (branch, path) in sorted(WHERE.items()):
            commit = git("rev-parse", "origin/" + branch).decode().strip()
            blob = git("show", f"{commit}:{path}")
            files[key] = {"branch": branch, "commit": commit, "path": path, "sha256": hashlib.sha256(blob).hexdigest(), "bytes": len(blob)}
        K.INPUTS.write_text(json.dumps({"note": "Public branches of github.com/thirdsystem-aias/aias. The same files are in the OSF project ec6wh, in the folder of each study.", "files": files}, indent=1) + "\n")
        print(len(files), "files pinned")
    elif a == ["--check"]:
        n = b = lines = 0
        for key, p in sorted(json.loads(K.INPUTS.read_text())["files"].items()):
            blob = git("show", f"{p['commit']}:{p['path']}")
            if hashlib.sha256(blob).hexdigest() != p["sha256"]:
                sys.exit(f"DIFFERENT: {key}")
            n, b, lines = n + 1, b + len(blob), lines + blob.count(b"\n")
        print(f"inputs OK: {n} files, {b} bytes, {lines} lines")
    else:
        sys.exit(__doc__)
