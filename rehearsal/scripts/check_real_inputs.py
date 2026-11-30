"""Read-only interface check of score_aias_4_0.py's CONFIG against the REAL repository.

For every input: does the ref resolve, does the path exist at it, does the header carry the columns the readers
need, does a pinned SHA-256 match. Reads headers, key lists and hashes only: no score column is read for its
values and no statistic is computed. Writes one JSON report to the path given (outside the repository)."""
import csv
import hashlib
import io
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "osf/aias_4_0/scripts"))
import score_aias_4_0 as S  # noqa: E402

C = S.CONFIG


def git(*a):
    r = subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True)
    return r.stdout if r.returncode == 0 else None


def ref_ok(ref):
    return git("rev-parse", "-q", "--verify", f"{ref}^{{commit}}") is not None


def blob(ref, path):
    return git("show", f"{ref}:{path}")


def header(b):
    return next(csv.reader(io.StringIO(b.decode("utf-8")))) if b else None


rows = []


def check(name, ref, path, cols=None, sha=None, note=""):
    r = {"input": name, "ref": ref, "path": path, "ref_exists": ref_ok(ref) if ref else None}
    b = blob(ref, path) if (ref and r["ref_exists"] and path) else None
    r["path_exists"] = b is not None
    if b is not None and cols:
        h = header(b)
        r["missing_columns"] = [c for c in cols if c not in h]
    if b is not None and sha:
        r["sha256_ok"] = hashlib.sha256(b).hexdigest() == sha
    if note:
        r["note"] = note
    rows.append(r)


s = C["v1.22"]
check("v1.22 stage1", s["ref"], s["stage1"], note="[pre-run] ref made at GB")
check("v1.22 G*_t5", s["ref"], s["g_star_t5"], ["substrate", "brand", "value"])
check("v1.22 g_stats_t5", s["ref"], s["g_stats_t5"], note="None in CONFIG: SHRINK at t5 not computable (Q4)")
s = C["v1.13"]
for k in ("verdicts", "unit_map", "classes", "scorer"):
    check(f"v1.13 {k}", s["ref"], s[k])
s = C["v0.42"]
check("v0.42 t4 raw", s["raw_ref"], s["raw"])
for sub in S.SUBSTRATES_V13:
    check(f"v0.42 coded {sub}", s["scored_ref"], f"{s['coded_dir']}/{sub}_phase_b.csv",
          ["call_id", "substrate", "brand", "model", "condition", "run", "mentioned"])
s = C["v1.12"]
check("v1.12 unit table", s["ref"], s["unit_table"], list(s["columns"].values()) + ["substrate", "brand"])
s = C["aias_3_0"]
for k in ("profile", "calibration", "dissociation"):
    check(f"AIAS 3.0 {k} @ results_commit", s["results_commit"], s[k], sha=s["sha256"][k])
    check(f"AIAS 3.0 {k} @ data-lock tag", s["ref"], s[k], sha=s["sha256"][k], note="[pre-run] tag")
check("AIAS 3.0 profile columns", s["results_commit"], s["profile"],
      list(s["columns"].values()) + list(s["flags"].values()))
s = C["v0.45"]
check("v0.45 unit table", s["ref"], s["unit_table"], list(s["columns"].values()), note="[pre-run] scored ref")
check("v0.45 t5 raw", s["ref"], s["t5_raw"], note="[pre-run]")
for sub in S.SUBSTRATES_V13:
    check(f"v0.45 coded t5 {sub}", s["ref"], f"{s['coded_dir']}/{sub}_phase_b.csv", note="[pre-run] N27")
s = C["preview"]
check("Preview results", s["ref"], s["results"], note="[pre-run] data-lock ref")
s = C["sq"]
for sub in S.SUBSTRATES_V13:
    check(f"S-Q t4 coded {sub}", s["ref"], f"{s['coded_dir']}/{sub}_phase_b.csv", ["condition", "mentioned"])
check("S-Q v1.12 table", s["v112_ref"], s["v112_unit_table"],
      list(C["v1.12"]["columns"].values()) + ["substrate", "brand"])
for name, spec in S.LOCKED_CODE.items():
    b = blob(spec["ref"], spec["path"])
    rows.append({"input": f"locked code {name}", "ref": spec["ref"], "path_exists": b is not None,
                 "blob_ok": (S._blob_sha1(b) == spec["blob"]) if b is not None else None})

# v0.45's own scorer: does the unit table it would write carry the columns 4.0 reads? (static, from its source)
src = blob("v0.45", "osf/v45/scripts/score_v0_45.py") or b""
rows.append({"input": "v0.45 scorer writes (static read of score_v0_45.py on branch v0.45)",
             "writes_t5_mentions_N3_S0": b"t5_mentions_N3_S0" in src,
             "writes_pi_t5_S0": b'f"pi_{w.name}_{c}"' in src, "writes_P_t5_S0": b'"P_t5_S0"' in src,
             "coded_dir_in_code_t5": b'osf/v45/data/coded' in (blob("v0.45", "osf/v45/scripts/code_t5_v0_45.py") or b"")})
out = {"root": str(ROOT), "rows": rows,
       "blocking_now": [r["input"] for r in rows if (r.get("ref_exists") is not False and r.get("path_exists") is False
                                                   and "[pre-run]" not in r.get("note", "") and "None" not in r.get("note", ""))
                        or r.get("missing_columns") or r.get("sha256_ok") is False or r.get("blob_ok") is False]}
Path(sys.argv[1]).write_text(json.dumps(out, indent=1))
for r in rows:
    print({k: v for k, v in r.items() if k not in ("path",)})
print("BLOCKING NOW:", out["blocking_now"])
