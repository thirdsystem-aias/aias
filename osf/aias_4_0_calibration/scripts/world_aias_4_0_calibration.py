"""world_aias_4_0_calibration.py

Synthetic worlds for the dry run and the tests. A world is a folder holding a v1.34 Stage 1 file and a per-unit file for t6,
written in the schema of config_aias_4_0_calibration (V134_UNIT_COLUMNS). Unit keys come from AIAS 3.0's released profile
(read from git, hash-checked); every Grounding, t6 and Stage 1 value is synthetic. The world draws use a fixed local generator
that belongs to the synthetic data only; the scorer itself draws nothing.
"""
import csv
import json
import random
from pathlib import Path

import score_aias_4_0_calibration as S
import config_aias_4_0_calibration as CFG

# what each world is meant to produce, written before any run
WORLDS = {
    "pass":               {"gr": "PASS", "coupling": 0.0, "world_seed": 4101},
    "pass_pcc_falsified": {"gr": "PASS", "coupling": 1.0, "world_seed": 4102},
    "marginal":           {"gr": "MARGINAL", "coupling": 0.0, "world_seed": 4103},
    "fail":               {"gr": "FAIL", "coupling": 0.0, "world_seed": 4104},
    "undetermined":       {"gr": "UNDETERMINED", "coupling": 0.0, "world_seed": 4105},
    "stage1_missing":     {"gr": None, "coupling": 0.0, "world_seed": 4106},          # Stage 1 file absent: refused (D2)
    "units_sha_missing":  {"gr": "PASS", "coupling": 0.0, "world_seed": 4111},        # PASS without units_sha256: refused (D4)
    "units_sha_differs":  {"gr": "PASS", "coupling": 0.0, "world_seed": 4112},        # units_sha256 not the table's: refused (D4)
    "unreadable_stage1":  {"gr": "GARBAGE", "coupling": 0.0, "world_seed": 4107},     # not JSON: refused
    "parity_fail":        {"gr": "PASS", "coupling": 0.0, "world_seed": 4108},        # rated count off by one: refused
    "not_run_file":       {"gr": "NOT RUN", "coupling": 0.0, "world_seed": 4109},     # v1.34's own NOT RUN record
    "one_provider_pass":  {"gr": "PASS", "coupling": 0.0, "world_seed": 4110},        # PASS with 'one provider': refused
}


def build(root, name, folder):
    spec = WORLDS[name]
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    if spec["gr"] is None:
        return folder / "stage1.json", folder / "stage1_units_v1_34.csv"
    if spec["gr"] == "NOT RUN":
        (folder / "stage1.json").write_text(json.dumps({"GR": "NOT RUN", "status": "NOT RUN"}), encoding="utf-8")
        return folder / "stage1.json", folder / "stage1_units_v1_34.csv"
    if spec["gr"] == "GARBAGE":
        (folder / "stage1.json").write_text("{not json", encoding="utf-8")
        return folder / "stage1.json", folder / "stage1_units_v1_34.csv"
    A = S.load_v113(root)
    prof = S.read_profile(root)
    inv = {(CFG.SUBSTRATE_NAMES[s], ck): (s, b) for (s, b), ck in S.read_coder_keys(root).items()}
    rng = random.Random(spec["world_seed"])
    k = spec["coupling"]
    rows, G, p0, p1, c0, c1 = [], {}, {}, {}, {}, {}
    for key in prof["units"]:
        substrate, brand = key
        p = prof["P"].get(key)
        has_domain = rng.random() > 0.05
        c_b = rng.choice([0, 3, 5]) if rng.random() < 0.25 else rng.randint(6, 30)
        rated = has_domain and c_b >= CFG.MIN_C_B
        target = (1 - k) * rng.uniform(0, 30) + k * (0.3 * (p if p is not None else 50.0))
        o_b = int(round(c_b * target / 100.0))
        g = 100.0 * o_b / c_b if rated else None
        if rated:
            G[key] = g
        pv0 = None if p is None else min(100.0, max(0.0, p + rng.uniform(-8, 8)))
        pv1 = None if p is None else min(100.0, max(0.0, p + rng.uniform(-8, 8)))
        cs = prof["C"].get(key)
        cv0 = None if cs is None else min(100.0, max(0.0, cs + rng.uniform(-5, 5)))
        cv1 = None if cs is None else min(100.0, max(0.0, cs + rng.uniform(-5, 5)))
        if pv0 is not None:
            p0[key] = pv0
        if pv1 is not None:
            p1[key] = pv1
        if cv0 is not None:
            c0[key] = cv0
        if cv1 is not None:
            c1[key] = cv1
        s_short, bid = inv[key]
        rows.append([s_short, f"{s_short}|{bid}", "" if g is None else repr(g), c_b, "" if not has_domain else o_b, int(rated),
                     "" if pv0 is None else repr(pv0), "" if pv1 is None else repr(pv1),
                     "" if cv0 is None else repr(cv0), "" if cv1 is None else repr(cv1)])

    def leg(y):
        L = A.sep_leg(G, y, seed=0, n_perm=0, n_boot=0, centred=True, sided="two")
        return {"n": L["n"], "rho_w": round(L["rho_w"], CFG.V134_STAGE1_RHO_DP)}     # v1.34 writes rho_w to 4 decimals
    n_rated = len(G) + (1 if name == "parity_fail" else 0)
    stage1 = {"GR": spec["gr"], "labels": (["one provider", "reduced panel"] if name == "one_provider_pass" else ["model changed", "reduced panel"]) if spec["gr"] == "PASS" else ["reduced panel"],
              "results": {"rated_t6": n_rated,
                          "HG1": {"verdict": "CONFIRMED", "legs": [leg(p1), leg(p0)]},
                          "HG2": {"verdict": "CONFIRMED", "legs": [leg(c1), leg(c0)]},
                          "HG4": {"verdict": "MARGINAL", "legs": [leg(prof["Cov"])]}}}
    with open(folder / "stage1_units_v1_34.csv", "w", newline="", encoding="utf-8") as f:       # the table first (D4)
        w = csv.writer(f, lineterminator="\n")
        w.writerow(CFG.V134_UNIT_COLUMNS)
        w.writerows(rows)
    if name != "units_sha_missing":
        stage1["units_sha256"] = ("0" * 64 if name == "units_sha_differs"
                                  else S.sha256((folder / "stage1_units_v1_34.csv").read_bytes()))
    (folder / "stage1.json").write_text(json.dumps(stage1, indent=1, sort_keys=True), encoding="utf-8")
    return folder / "stage1.json", folder / "stage1_units_v1_34.csv"


def stage1_doc_from_units(A, g6, profile, gr="PASS", labels=("model changed", "reduced panel"), units_sha256=None):
    """A Stage 1 JSON document in the shape v1.34 r3 writes (GR and labels at top level; results.rated_t6, HG1, HG2 legs in the
    order S1 then S0, HG4), with every leg computed from a per-unit table by the scorer's own functions. Used to run the
    calibration end to end on a real per-unit table (the t5 rehearsal copy) as if it were t6's."""
    G = {k: v["G"] for k, v in g6.items() if v["G"] is not None}

    def leg(y, cond):
        L = A.sep_leg(G, y, seed=0, n_perm=0, n_boot=0, centred=True, sided="two")
        return {"condition": cond, "n": L["n"], "rho_w": round(L["rho_w"], CFG.V134_STAGE1_RHO_DP)}

    def col(c):
        return {k: v[c] for k, v in g6.items() if v[c] is not None}
    doc = {"GR": gr, "labels": list(labels), "status": "RUN",
            "results": {"rated_t6": len(G),
                        "HG1": {"verdict": "CONFIRMED", "legs": [leg(col("P_S1"), "S1"), leg(col("P_S0"), "S0")]},
                        "HG2": {"verdict": "CONFIRMED", "legs": [leg(col("C_S1"), "S1"), leg(col("C_S0"), "S0")]},
                        "HG4": {"verdict": "MARGINAL", "legs": [leg(profile["Cov"], "Cov*")]}}}
    if units_sha256 is not None:
        doc["units_sha256"] = units_sha256
    return doc
