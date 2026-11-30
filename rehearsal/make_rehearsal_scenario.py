#!/usr/bin/env python3
"""
REHEARSAL ONLY -- SYNTHETIC DATA, NOT RESULTS (lane B, Sun 2026-11-29 night).

Builds the scorer outputs of the AIAS 6.0 Preview for the component states expected at the real data lock
(Fri 12/4 - Sat 12/5, after t5 = v0.45 of Thu 12/3 and v1.14 Stage 2):
  v1.14 Stage 1 MARGINAL (as on origin/v1.14 3129674) and a Stage 2 output whose GATE is MARGINAL (score_v1_14.final_gate
  cannot return PASS when a Stage 1 leg is MARGINAL); v1.12 paper_A_verdict PASS; v1.13 gate MARGINAL; v1.11 issued no
  verdict file (ref dropped, SG pending); no S_t4 (Sentiment NOT RUN).
The states are the rehearsal's assumption; every score and statistic is invented by the locked scorer's own test
fixture (Synth: brand names B01..., random values). Runs the locked scorer's run() with require_lock=False (the mode of
its own tests) and, by default, the real draw counts (10,000 permutations, 2,000 bootstrap, 1,000 parallel analysis)
so that the scoring step is timed at its real size.

  python3 rehearsal/make_rehearsal_scenario.py OUT [--fast] [--h3=MARGINAL] [--gate=FAIL]
  (--h3: Stage 2 retest leg, default CONFIRMED; --gate: v1.14's final GATE, default MARGINAL, FAIL with --h3=FALSIFIED)
OUT must be outside the repository.
Nov 29 review (lane F): Stage 1 also has H4_Sep_Presence_S1 MARGINAL (as v1.14's real Stage 1), and v1.13 names its
H1_Sep_Presence leg MARGINAL in gate.legs with a search-on statistic (as v1.13's real file), so the legs are named.
"""
import json, shutil, sys, tempfile, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "papers/aias_6_0_preview/tests"))
import make_scenarios_aias6 as M  # noqa: E402  (read-only: overlay, mark, scorer and fixture imports)
S, T = M.S, M.T
NAME = "SYNTHETIC_rehearsal_dec04"
OV = {"stage1": {"STAGE1_VERDICT": "MARGINAL", "H1_Sep_Presence": {"verdict": "MARGINAL", "rho": 0.41, "n": 70},
                 "H4_Sep_Presence_S1": {"verdict": "MARGINAL", "rho": 0.46, "n": 65}},
      "v113_gate": "MARGINAL", "v113_legs": {"H1_Sep_Presence": ("MARGINAL", 0.34, 42)}, "drop_refs": ["v1.11"]}
H3_RHO = {"CONFIRMED": 0.71, "MARGINAL": 0.42, "FALSIFIED": 0.21}
S2 = "osf/methodology/v1_14/outputs/stage2/stage2_v1_14.json"


def main(out, fast=False, h3="CONFIRMED", gate="MARGINAL"):
    out = Path(out).resolve()
    if str(out).startswith(str(ROOT)):
        raise SystemExit(f"REFUSED: {out} is inside the repository")
    name = NAME if h3 == "CONFIRMED" else f"{NAME}_h3_{h3.lower()}"
    name += "" if gate == "MARGINAL" else f"_gate_{gate.lower()}"
    dest = out / name
    if dest.exists():
        shutil.rmtree(dest)
    with tempfile.TemporaryDirectory(prefix="aias6_reh_") as tmp:
        syn = T.Synth(tmp, h5_gates=False, stage2=True)
        refs, s_t4 = M.overlay(syn, OV)
        s1_text = M.git_bytes(syn.d, refs["v1.14"], M.COMPONENT_FILES["v1.14"]).decode("utf-8")
        s2 = json.loads(M.git_bytes(syn.d, "v114-scored", S2))
        s2.update(GATE=gate, stage1_sha256=M.sha(s1_text),
                  H3_Retest_Reliability={"verdict": h3, "rho": H3_RHO[h3], "n": 50})
        T.write(syn.d, S2, json.dumps(s2))
        T.commit(syn.d, "rehearsal: v1.14 Stage 2 (synthetic)", "2026-12-04T12:00:00-06:00", "rehearsal-stage2")
        refs["v1.14"] = "rehearsal-stage2"
        kw = dict(n_perm=200, n_boot=200, n_pa=100) if fast else dict(n_perm=10000, n_boot=2000, n_pa=1000)
        t0 = time.time()
        S.run(syn.d, refs, dest, syn.inputs(), s_t4=s_t4, require_lock=False, log=print, **kw)
        print(f"SCORER_RUN_SECONDS {time.time() - t0:.1f}  draws {kw}")
        comp = dest / "components"
        comp.mkdir()
        for cname, rel in M.COMPONENT_FILES.items():
            if cname in refs:
                (comp / Path(rel).name).write_bytes(M.git_bytes(syn.d, refs[cname], rel))
        (comp / Path(S2).name).write_bytes(M.git_bytes(syn.d, refs["v1.14"], S2))   # PIPELINE step 0 (Stage 2)
    M.mark(dest, name)
    r = json.loads((dest / S.OUT_NAMES["results"]).read_text(encoding="utf-8"))
    print(name, r["gate_states"], r["K"], r["structure"]["H_Structure"]["verdict"], r["structure"].get("H_PC_N3"),
          r["structure"]["wording_class"])


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if not a:
        sys.exit(__doc__)
    h3 = next((x.split("=", 1)[1] for x in sys.argv if x.startswith("--h3=")), "CONFIRMED")
    gate = next((x.split("=", 1)[1] for x in sys.argv if x.startswith("--gate=")), "MARGINAL")
    main(a[0], fast="--fast" in sys.argv, h3=h3, gate=gate)
