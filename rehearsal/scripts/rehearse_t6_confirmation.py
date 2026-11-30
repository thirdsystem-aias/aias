"""Final confirmation wave (t6), rehearsal scaffolding: SYNTHETIC t4 and t6 waves in the real formats, scored by v0.45's
locked t4 -> t5 scorer used as a t4 -> t6 scorer, as the t6 pre-registration DRAFT r0 says ("As v0.45 ... with t6 in
place of t5"). Read-only use of the v0.45 worktree (its generator and scorer, unchanged); every output goes to OUT.

What this shows and what it can't: the t6 pre-registration is DRAFT r0 (not locked) and no t6 scorer exists. v0.45's
scorer runs on a t6 wave only if the wave is written as t5_raw.jsonl, and it prints v0.45's hypothesis names and seeds,
not t6's (H_Stab3m_*, seeds 460041-460046). Its "t5" verdicts are mapped to the AIAS 5.0 T6_* tokens at the end.

  ~/aias/venv/bin/python rehearse_t6_confirmation.py OUT_DIR [--sd 1.2] [--draws 2000]
"""
import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

V45 = Path(__file__).resolve().parents[3] / "v0.45/osf/v45/scripts"   # ~/aias/_worktrees/v0.45 (not Path.home():
# a v0.42 test helper can leave HOME pointing at a temporary folder)
sys.path.insert(0, str(V45))
sys.path.insert(0, str(V45 / "tests"))
import make_synthetic_t5 as G  # noqa: E402

TOKEN_MAP = {"T6_PRES_RHO": ("H_Stab_Presence", "rho"), "T6_PRES_N": ("H_Stab_Presence", "n"),
             "T6_PRES_V": ("H_Stab_Presence", "verdict"), "T6_CONS_RHO": ("H_Stab_Consistency", "rho"),
             "T6_CONS_V": ("H_Stab_Consistency", "verdict"), "T6_DRIFT_V": ("H_Stab_Drift", "verdict")}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out", type=Path)
    ap.add_argument("--sd", type=float, default=1.2, help="run-to-run noise at t6 (t5's generator uses 0.8)")
    ap.add_argument("--draws", type=int, default=2000)
    a = ap.parse_args()
    out = a.out.resolve()
    t0 = time.time()
    import score_v0_42 as S42
    base = G.base_maps(S42.load_t3_table())
    G.wave(lambda m, c, r: G.noisy(base[m], m, c, r, 4), out / "t4", "t4", "2026-11-12T00:00:00+00:00")
    # t6 target 2027-02-12 (v0.42 s6, as cited in the t6 DRAFT r0); written as t5_raw.jsonl because v0.45's scorer
    # reads only that name
    G.wave(lambda m, c, r: G.noisy(base[m], m, c, r, 6, sd=a.sd), out / "t6", "t5", "2027-02-12T07:00:00+00:00")
    gen_s = round(time.time() - t0, 1)
    t1 = time.time()
    r = subprocess.run([sys.executable, str(V45 / "score_v0_45.py"), "--synthetic", str(out / "t4"), str(out / "t6"),
                        "--draws", str(a.draws)], capture_output=True, text=True)
    score_s = round(time.time() - t1, 1)
    (out / "score_stdout.txt").write_text(r.stdout + "\n--- stderr\n" + r.stderr)
    rec = {"SYNTHETIC": True, "sd_t6": a.sd, "draws": a.draws, "generate_s": gen_s, "score_s": score_s,
           "scorer_exit": r.returncode, "stdout_tail": r.stdout.strip().splitlines()[-12:]}
    vf = out / "t6" / "_score" / "v45_verdicts.json"
    if vf.exists():
        v = json.loads(vf.read_text())["verdicts"]
        rec["aias5_tokens"] = {k: v.get(h, {}).get(f) for k, (h, f) in TOKEN_MAP.items()}
    (out / "t6_rehearsal.json").write_text(json.dumps(rec, indent=1, default=str))
    print(json.dumps(rec, indent=1, default=str))


if __name__ == "__main__":
    main()
