#!/usr/bin/env python3
"""POST-LOCK AUDIT COMPUTATION for v1.29 sensitivity S7 (Entry PL-6). Run once, outside the scoring run; changes no verdict.

Registered (prereg section 3.1 and section 7): S7 removes the S_B situations flagged by MC_Overlap, MC_Leak or
MC_SameSituation (floor = 1 x the remaining CEPs of the category, Paper A's floor rule; rho_S only).

The locked scorer read the flags only from postlock/parallel_set_v1_29.json (mc_overlap_flagged and mc_leak_flagged,
both empty) and never read postlock/same_situation_v1_29.json, so S7 reported "no S_B CEP flagged". This script imports
the locked scorer unchanged (scripts/score_v1_29.py), reads only locked inputs, first reproduces the main H32b_Parallel
rho_S, n and p from outputs/v129_verdicts.json, then runs the S7 block of the scorer's sensitivities() with the union
of all three flag lists.

Run from osf/methodology/v1_29/:  python3 -B postlock/s7_audit/s7_postlock_audit_v1_29.py
No network, no model call. Writes only postlock/s7_audit/s7_postlock_audit_v1_29.json.
"""
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
V129_DIR = HERE.parents[0].parent
sys.path.insert(0, str(V129_DIR / "scripts"))
import score_v1_29 as S  # noqa: E402  (the locked scorer, imported unchanged)

A = S.A
V129 = S.V129
OUT = HERE / "s7_postlock_audit_v1_29.json"
SAME_PATH = V129 / "postlock/same_situation_v1_29.json"
VERDICTS_PATH = V129 / "outputs/v129_verdicts.json"
SCORER_PATH = V129 / "scripts/score_v1_29.py"

t0 = time.time()
verd = json.loads(VERDICTS_PATH.read_text(encoding="utf-8"))
set_doc = json.loads(S.SET_PATH.read_text(encoding="utf-8"))
same_doc = json.loads(SAME_PATH.read_text(encoding="utf-8"))

raw = A.read_jsonl(S.RAW_PATH)
assert S.sha256_file(S.RAW_PATH) == verd["inputs"]["raw_sha256"], "raw file differs from the scored one"
assert S.sha256_file(S.PROBES_PATH) == verd["inputs"]["probes_sha256"], "probe file differs from the scored one"
w4 = S.parity_w_p4(raw, S.PROBES_PATH, set_doc.get("probes_sha256"))
probes = S.load_probes(S.PROBES_PATH)
designs = S.designs_from_probes(probes)
rows, registry = A.read_coded(S.CODED_DIR)
pa_ans, brands, _ = S.paper_a_inputs()
arms = S.build_arms(raw, rows, probes, drop_ids=w4["drop_call_ids"])
panel = verd["panels_used"]["H32b_Parallel"]
n_perm = verd["inputs"]["n_perm"]
gap_fals = verd["gap_edges"]["falsified"]
rel0 = verd["tests"]["H32b_SameUniverse"]["P0"]["rel"]
rel1 = verd["tests"]["H32b_SameUniverse"]["P1"]["rel"]

base0 = S.cov_maps(arms["cep"]["P0"], brands, designs["P0"]["ceps"], panel)[0]
base1 = S.cov_maps(arms["cep"]["P1"], brands, designs["P1"]["ceps"], panel)[0]

# Step 1: reproduce the main H32b_Parallel result through the scorer's own code path, and assert it matches.
main = S._prim(base0, base1, rel0, rel1, None, n_perm, gap_fals=gap_fals)
repro = {"rho_S": main["rho_S"], "n": main["n"], "p": main["p"], "label": main["H32b_Parallel"],
         "verdict_file_rho_S": verd["headline"]["rho_S"], "verdict_file_n": verd["headline"]["n"],
         "verdict_file_p": verd["tests"]["H32b_Parallel"]["p_perm"],
         "verdict_file_label": verd["verdicts"]["H32b_Parallel"]}
repro["equal"] = (repro["rho_S"] == repro["verdict_file_rho_S"] and repro["n"] == repro["verdict_file_n"]
                  and repro["p"] == repro["verdict_file_p"] and repro["label"] == repro["verdict_file_label"])
assert repro["equal"], "main H32b_Parallel not reproduced; stop"

# Step 2: the flag union, each situation with the check(s) that flagged it.
sources = {"MC_Overlap": set_doc.get("mc_overlap_flagged", []),
           "MC_Leak": set_doc.get("mc_leak_flagged", []),
           "MC_SameSituation": same_doc.get("same_situation_flagged", [])}
flagged = sorted(set().union(*[set(v) for v in sources.values()]))
removed = [{"id": i, "flagged_by": [k for k, v in sources.items() if i in v]} for i in flagged]

# Step 3: the S7 block of the scorer's sensitivities(), with the full flag union.
ceps1 = {s: [c for c in designs["P1"]["ceps"][s] if c not in set(flagged)] for s in designs["P1"]["ceps"]}
tab = A.coverage_table(arms["cep"]["P1"], brands, ceps1, panel, "rasch")
cs1 = {u: A.cov_star(tab, u[0], u[1], panel, len(ceps1[u[0]]))["cov_star"]
       for u in sorted({(s, b) for (s, b, _m) in tab})}
s7 = S._prim(base0, cs1, rel0, rel1, None, n_perm, gap_fals=gap_fals)
detail = S.rho_t(base0, cs1, S.SEEDS["H32b_Parallel"], "one", 0, 0)

out = {
    "label": "POST-LOCK AUDIT COMPUTATION (Entry PL-6). Run once, outside the scoring run. Changes no verdict "
             "(sensitivities never change one, prereg section 7). The verdict file stays as the scoring run wrote it.",
    "scorer": {"path": "scripts/score_v1_29.py", "sha256": S.sha256_file(SCORER_PATH), "imported_unchanged": True},
    "inputs_sha256": {
        "data/v129_raw.jsonl": S.sha256_file(S.RAW_PATH),
        "postlock/probes_v1_29.jsonl": S.sha256_file(S.PROBES_PATH),
        "postlock/parallel_set_v1_29.json": S.sha256_file(S.SET_PATH),
        "postlock/same_situation_v1_29.json": S.sha256_file(SAME_PATH),
        "outputs/v129_verdicts.json": S.sha256_file(VERDICTS_PATH)},
    "flag_sources": {k: sorted(v) for k, v in sources.items()},
    "same_situation_key_in_parallel_set_file": "same_situation_flagged" in set_doc,
    "reproduction_of_main_rho_S": repro,
    "removed_situations": removed,
    "n_removed": len(removed),
    "S7_as_registered": {"rho_S": s7["rho_S"], "n": s7["n"], "p_one_sided": s7["p"], "label": s7["H32b_Parallel"],
                         "interval": None, "interval_note": "the scorer's S7 path runs with no bootstrap (n_boot 0)",
                         "floors_remaining_ceps_per_category": {s: len(v) for s, v in ceps1.items()}},
    "S7_per_category_n": detail.get("per_category"),
    "main_label": verd["verdicts"]["H32b_Parallel"],
    "label_equals_main": s7["H32b_Parallel"] == verd["verdicts"]["H32b_Parallel"],
    "environment": S.environment(),
    "seconds": round(time.time() - t0, 1)}
OUT.write_text(json.dumps(S._clean(out), indent=1) + "\n", encoding="utf-8")
print(json.dumps(S._clean({k: out[k] for k in ("reproduction_of_main_rho_S", "S7_as_registered", "n_removed",
                                               "label_equals_main", "seconds")}), indent=1))
