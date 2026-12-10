"""probe_rows_v0_64.py -- expand v0.45's 142 probe lines into v0.64's 202 Part 1 call rows (no dependencies).
The probe FILE holds v0.45's 142 lines verbatim and in order, then the 252 Part 2 rows; the 202 Part 1 calls are
derived: M1, M2, M3 = the 30 Phase B lines at runs 1, 2, 3; M4 = the 112 Phase A lines at run 1 (all S0)."""
SLOT = "M1_muse"


def expand_part1(src_rows, slot=SLOT):
    phase_b = [r for r in src_rows if r["phase"] == "B"]
    phase_a = [r for r in src_rows if r["phase"] == "A"]
    if (len(phase_b), len(phase_a)) != (30, 112):
        raise SystemExit(f"[v64] source has {len(phase_b)} Phase B / {len(phase_a)} Phase A rows, expected 30 / 112")
    rows = []
    for block, run in (("M1", 1), ("M2", 2), ("M3", 3)):
        for r in phase_b:
            rows.append(dict(r, part="predictor", block=block, run=run, condition="S0", model_slot=slot,
                             call_key=f"{r['substrate']}|{r['phase']}|{r['probe_id']}|{run}"))
    for r in phase_a:
        rows.append(dict(r, part="predictor", block="M4", run=1, condition="S0", model_slot=slot,
                         call_key=f"{r['substrate']}|{r['phase']}|{r['probe_id']}|1"))
    for i, r in enumerate(rows, start=1):
        r["seq"] = i
    return rows
