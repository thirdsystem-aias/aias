# v1.32: changes from DRAFT r1 to DRAFT r1b

Lane C10, Sat 2026-12-05 from 09:20 CST (clock read). Source: review R45's recheck of r1 (`_runner_tmp/r1205_ctl_R45/review-v1-32-prereg-r0-dec05.md`, recheck section; file SHA-256 `c445e50fb97e3ab0de65ef1109b4b221161d491c4bd5e4ad20b0d955eee800e9`): "lockable before Stage J as r1b", with three small fixes. Pablo approved the lock before Stage J at 9:08 am CT ("Ok"), conditional on that recheck (relayed by the coordinator). r0 and r1 are unchanged.

| Item | What changed | Where |
|---|---|---|
| R1 | §5 names the simulation's fixed settings (scale 1.2, answer noise 0.6, per-wave drift 0.15, register 0.5, J2 disagreement 0.15) and the scenario sizes (retest drift 0.4, judge-run offset 0.3, shift 0.5). The output reports, per scenario, the medians of ρ_L, ρ_N, ρ_G, ρ_B, Δ_G and the legs' unit counts. | §5; `simulate_precision_v1_32.py` |
| R2 | One judge-run offset vector per run id (t1 to t3, t4, t5), applied unscaled, as §5 describes. | `simulate_precision_v1_32.py` (`world`) |
| R3 | The simulation runs on the real answer structure of t1 to t4 (structural columns only; t4's standing in for t5); the synthetic-structure path is gone from the simulation (the dry run keeps it). | §5; `simulate_precision_v1_32.py` (`load_structure`) |
| PG3 | Run: PASS (`prereg/pg3_v1_32.py`, `anchor/pg3_v1_32.json`). | §8, §14.1, Entry 0 Part E |
| PG2 | Moved after the lock as an ex ante entry, as R45 allows (mention codes only). | §8, §14.1, Entry 0 Parts E and F6 |
| Choice 3 | Recorded as approved (Sat Dec 5, 9:08 am CT, "Ok", conditional on the recheck); lock to be tagged and pushed before Sun Dec 6, 11:00 pm CT. | header, For Pablo, §3.4, §6, §14.2 Q3, Entry 0 Part D |
| Pre-lock records | Origin number check (none), vendor pages (`prereg/model_verification_v1_32.json`, no change), lock-manifest writer with a draft manifest, the full simulation started (PID 31927, Sat Dec 5 09:21:43 CST). | §5, §12, §14.1, §15 |
| Ex ante after the lock | Loaders, re-coding with PG2 and the t1 and t3 cell check, S-CAP5's rule, U0-add, the judge fork and the re-judge check, each as an ex ante DEVIATIONS entry written before it runs. | §14.1 |

No hypothesis, band, floor, seed, cap or verdict rule changed from r1 to r1b.
