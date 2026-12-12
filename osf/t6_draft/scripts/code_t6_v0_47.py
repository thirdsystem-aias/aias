#!/usr/bin/env python3
"""
code_t6_v0_47.py -- AIAS v0.47 (t6): codes the t6 answers with v0.42's certified coder, unchanged, through the code of
v0.45 (osf/v45/scripts/code_t5_v0_45.py, imported as is). Only paths, the lock tag and the judge check change.

Coder: osf/v42/scripts/code_t4_v0_42.py, git blob 2d36735d512cf9e13b74010ba5a7f655fc7de0bc (checked before any coding).
v0.23 Phase A recognition (72 answers per wave in the panel's slot models): the judge that passed J1 in v0.45 (Claude
Sonnet 5.5; record osf/v45/data/judge_parity_J1_v0_45.json, PASS 216 of 216) codes the t6 answers; no new parity test is
run (the J1 record is carried; the judge model is available at the time of coding, which the availability record checks).
Modes: --code RAW OUTDIR [--judge claude-sonnet-5-5]. The real t6 file is coded only after the lock tag is on origin and the
anchor names it; --judge needs the J1 record to name that judge. Tests use fakes only. No other model call.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "osf/v45/scripts"))
import code_t5_v0_45 as K5      # noqa: E402  (imports v0.42's coder unchanged)

C = K5.C
PREREG_TAG = "v0.47-prereg-r4"          # = acquire_v0_47.PREREG_TAG (a test checks it)
REAL_RAW = ROOT / "osf/v47/data/t6_raw.jsonl"
PROBES_PATH = ROOT / "osf/v47/prereg/probes_v0_47.jsonl"
DEFAULT_OUT = ROOT / "osf/v47/data/coded"
J1_PATH = ROOT / "osf/v45/data/judge_parity_J1_v0_45.json"
ANCHOR = ROOT / "osf/v47/anchor/osf_anchor_v0_47.json"
JUDGE = "claude-sonnet-5-5"


def tag_on_origin(tag=PREREG_TAG):
    r = subprocess.run(["git", "-C", str(ROOT), "ls-remote", "--tags", "origin", tag], capture_output=True, text=True, timeout=60)
    return r.returncode == 0 and f"refs/tags/{tag}" in r.stdout


def code_t6(calls, judge_model=None, inner=None, probes=None):
    probes = probes if probes is not None else C.load_probe_map(PROBES_PATH)
    client = K5.SuccessorJudgeClient(inner, judge_model) if judge_model else None
    return C.code_calls(calls, probes, strip=True, judge_client=client)


def j1_names(judge, path=J1_PATH):
    j1 = json.loads(Path(path).read_text(encoding="utf-8")) if Path(path).exists() else {}
    return j1.get("judge") == judge and bool(j1.get("verdict", {}).get("pass"))


def main(argv=None):
    ap = argparse.ArgumentParser(description="AIAS v0.47 t6 coder (v0.42's coder; v0.45's J1 judge)")
    ap.add_argument("--code", nargs=2, metavar=("RAW", "OUTDIR"), required=True)
    ap.add_argument("--judge", choices=[JUDGE], default=None)
    a = ap.parse_args(argv)
    ok, blob = K5.coder_blob_ok()
    if not ok:
        print(f"[v47] HALT: v0.42 coder blob {blob} != pin {K5.CODER_BLOB_PIN}", file=sys.stderr)
        return 4
    raw, out = Path(a.code[0]), Path(a.code[1])
    real = raw.resolve() == REAL_RAW.resolve()
    if real and not (tag_on_origin() and ANCHOR.exists()):
        print(f"[v47] REFUSED: tag {PREREG_TAG} is not on origin or the anchor file is missing", file=sys.stderr)
        return 3
    inner = None
    if a.judge:
        if not real:
            ap.error("--judge only on the real t6 file (tests use fakes)")
        if not j1_names(a.judge):
            print(f"[v47] REFUSED: the J1 record ({J1_PATH}) does not show {a.judge} as the passing judge", file=sys.stderr)
            return 3
        import anthropic
        inner = anthropic.Anthropic()
    A, B = code_t6(C.dedupe_calls(C.read_raw(raw)), a.judge, inner)
    C.write_tables(A, B, out)
    print(f"coded -> {out}: {len(A)} Phase A rows, {len(B)} Phase B rows" + ("" if a.judge else " (v0.23 judge OFF)"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
