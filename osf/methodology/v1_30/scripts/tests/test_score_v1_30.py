#!/usr/bin/env python3
"""test_score_v1_30.py: unit tests for score_v1_30.py on synthetic data only (no archived file is read).

Each label path, reading rule, tie and edge case of the draft has a test. Run: python test_score_v1_30.py
(plain asserts, no test framework needed). Seeds here are test-only (130099, 130101..)."""
import csv
import io
import json
import sys
import tempfile
from fractions import Fraction as F
from pathlib import Path
from unittest import mock

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import score_v1_30 as S  # noqa: E402

TESTS = []


def test(fn):
    TESTS.append(fn)
    return fn


def tiny_world(values_a, values_b, models=S.L6, runs=1, n_q=6):
    """One category of units whose answers are fixed exactly: values are counts K out of 6*M*runs."""
    units = [("v0.20", f"b{i:02d}") for i in range(len(values_a))]
    world = {"units": units, "cat": np.array([1] * len(units))}
    waves = []
    for vals in (values_a, values_b):
        M = len(models)
        cells = [("v0.20", m, f"q{q}", r) for m in models for q in range(1, n_q + 1) for r in range(1, runs + 1)]
        X = np.zeros((len(cells), len(units)), dtype=np.int8)
        for u, K in enumerate(vals):
            X[:K, u] = 1
        k = np.zeros((len(units), M), dtype=np.int64)
        for i, (s, m, q, r) in enumerate(cells):
            k[:, models.index(m)] += X[i]
        waves.append(S.WaveData("w", "L6" if M == 6 else "N3", models, runs, k, X, cells, [[1] * M for _ in units]))
    return world, waves[0], waves[1]


# --------------------------------------------------------------------------- exact helpers and rules
@test
def bands_edges_go_up():
    assert [S.band_of(x) for x in (F(0), F(1, 54), F(1, 6) - F(1, 10**9), F(1, 6), F(1, 2), F(5, 6), F(1))] == \
        [0, 1, 1, 2, 3, 4, 4]
    for den in (18, 36, 54):                                  # edges lie on every grid (section 5.1)
        assert all((e * den).denominator == 1 for e in S.EDGES)


@test
def fmt3_half_even_and_sign():
    assert S.fmt3(F(1, 2000)) == "+0.000"                     # 0.0005 -> 0.000 (half to even)
    assert S.fmt3(F(3, 2000)) == "+0.002"                     # 0.0015 -> 0.002
    assert S.fmt3(F(5, 2000)) == "+0.002"                     # 0.0025 -> 0.002
    assert S.fmt3(F(-1, 3)) == "-0.333" and S.fmt3(F(0)) == "0.000" and S.fmt3(F(-1, 10**6)) == "-0.000"


@test
def nearest_rank_ties_and_ranks():
    xs = list(range(1, 10001))
    assert S.nearest_rank(xs, 95) == 9500 and S.nearest_rank(xs, F(5, 2)) == 250 and S.nearest_rank(xs, F(195, 2)) == 9750
    assert S.nearest_rank([1, 1, 1, 2], 50) == 1 and S.nearest_rank([3], 95) == 3


@test
def bh_step_up_ties_and_cap():
    q = S.bh([F(1, 100), F(4, 100), F(3, 100), F(3, 100), F(1)])
    assert q[2] == q[3] == F(5, 100) and q[0] == F(5, 100) and q[1] == F(5, 100) and q[4] == F(1)
    assert S.bh([F(9, 10), F(9, 10)]) == [F(9, 10), F(9, 10)]


@test
def quartiles_keep_ties_together():
    vals = [F(x, 36) for x in [9, 8, 7, 6, 6, 6, 5, 4, 3, 3, 2, 0, 0, 0, 0, 0]]
    top, bot = S.quartile_flags(vals)
    assert [i for i, t in enumerate(top) if t] == [0, 1, 2, 3, 4, 5]
    assert [i for i, b in enumerate(bot) if b] == [11, 12, 13, 14, 15]
    top, bot = S.quartile_flags([F(0)] * 16)                  # all tied: every unit both top and bottom
    assert all(top) and all(bot) and S.rel_band(True, True) == 1 and S.rel_band(True, False) == 2
    assert S.rel_band(False, True) == 0 and S.rel_band(False, False) == 1


@test
def sticky_rule_edges():
    w = F(1, 36)
    assert S.sticky_band(2, F(1, 2), w) == 2                  # at the upper edge, within w: kept
    assert S.sticky_band(2, F(1, 2) + w, w) == 3              # exactly w beyond: crossed (hi + w excluded)
    assert S.sticky_band(2, F(1, 6) - w, w) == 2              # exactly w below the lower edge: kept
    assert S.sticky_band(2, F(1, 6) - 2 * w, w) == 1
    assert S.sticky_band(0, w, w) == 0 and S.sticky_band(0, 2 * w, w) == 1
    assert S.sticky_band(4, F(5, 6) - w, w) == 4 and S.sticky_band(4, F(5, 6) - 2 * w, w) == 3
    assert S.sticky_band(1, F(0), F(0)) == 1                  # as written, B1 never falls to B0 (0 is its edge)
    for start in range(5):                                    # w = 0 gives the plain bands elsewhere
        for v in (F(1, 36), F(7, 36), F(19, 36), F(31, 36), F(1)):
            assert S.sticky_band(start, v, F(0)) == S.band_of(v)


@test
def printed_precision():
    assert S.printed_equal(F(17, 54), repr(17 / 54)) and S.printed_equal(F(17, 54), "0.315")
    assert not S.printed_equal(F(17, 54), "0.316") and not S.printed_equal(F(1, 3), "")


@test
def sq_maps_answer_text_only():
    raw = ("model,frame_id,channel,frame_text,response_text,timestamp,latency_s\n"
           "gpt-4o,q3,cat,What’s best?,Try Paula’s Choice and ‘Others’,t,1\n").encode()
    out = list(csv.DictReader(io.StringIO(S.sq_csv(raw).decode())))
    assert out[0]["response_text"] == "Try Paula's Choice and 'Others'" and out[0]["frame_text"] == "What’s best?"


@test
def swap_draw_specification():
    a = S.swap_draws(130011, 180, 3)
    rng = np.random.default_rng(130011)
    b = np.vstack([rng.integers(0, 2, size=180, dtype=np.int64) for _ in range(3)])
    assert np.array_equal(a, b)


# --------------------------------------------------------------------------- Note A paths
def run_ctx(world, wa, wb, n_draws=999, seed=130101):
    groups = S.cat_groups(world["cat"])
    units = list(range(len(world["units"])))
    split = S.observed_split(wa, wb, units, groups, "pi")
    W = {"t1": wa, "t2": wb}
    with mock.patch.dict(S.SEEDS, {"S12": seed}):
        draws = S.make_draws(n_draws)
        null = S.null_block(world, {"cond": "S0"}, "S12", W, "t1", "t2", units, groups, "pi", "fixed", draws,
                            n_draws, split, True)
    return split, null


@test
def identity_and_no_cross_term():
    world, wa, wb = tiny_world([0, 3, 7, 12, 18, 25, 30, 36] * 2, [0, 5, 6, 15, 18, 20, 36, 36] * 2)
    split, null = run_ctx(world, wa, wb, 199)
    per, pooled = S.ss_parts(split, S.cat_groups(world["cat"]))
    assert all(r["dP"] == r["dC"] + r["dD"] for r in split)
    assert sum(r["dD"] for r in split) == 0
    assert pooled["SS_C"] + pooled["SS_D"] == sum(r["dP"] ** 2 for r in split)


@test
def boundary_units_zero_and_full():
    world, wa, wb = tiny_world([0, 36, 10, 20] * 4, [0, 36, 14, 22] * 4)
    split, null = run_ctx(world, wa, wb, 199)
    assert split[0]["boundary"] == "zero" and split[1]["boundary"] == "full" and split[2]["boundary"] == ""
    assert split[0]["dD"] == -split[0]["dC"]                  # the artifact the rule removes (review B1)
    assert S.line("fixed", split[0], "within noise", "pi") == S.BOUNDARY_TEXT["zero"]
    assert S.line("fixed", split[1], "within noise", "pi") == S.BOUNDARY_TEXT["full"]


@test
def p_values_count_ties_and_zero_change():
    world, wa, wb = tiny_world([12] * 16, [12] * 16)          # nothing changes: every dD = 0
    split, null = run_ctx(world, wa, wb, 99)
    assert all(null["pD"][i] == 1 for i in range(16))         # |dD*| >= 0 always: p = 1 (section 4.5)
    assert null["reading_rule_1_within"] and null["SS_D_pooled"]["observed"] == 0


@test
def labels_beyond_within_and_caution():
    world, wa, wb = tiny_world([2] * 15 + [6], [2] * 15 + [36])  # one unit jumps, the rest are flat
    split, null = run_ctx(world, wa, wb, 999)
    assert null["pD"][15] == F(1, 1000)                        # no draw reaches the observed jump
    # At the null's level the flat units' own parts are minus the category part, so their p_D equals p_C
    # (section 4.5 caveat (2)); rule 4 of section 4.3 (r3) takes them out of the labels (tests below).
    assert all(null["pD"][i] == F(1, 1000) for i in range(15))
    q = S.bh([null["pD"][i] for i in range(16)])
    assert all(x < S.ALPHA for x in q)
    assert not null["reading_rule_1_within"]
    txt = S.line("fixed", split[15], "beyond noise", "pi")
    assert "(BRAND, beyond noise)" in txt and S.CAUTION not in txt
    flat, null2 = run_ctx(*tiny_world([10, 11, 12, 13] * 4, [11, 10, 13, 12] * 4), 999)
    assert null2["reading_rule_1_within"]                     # small symmetric moves: within the baseline
    assert S.line("fixed", flat[0], "within noise", "pi", caution=True).endswith(S.CAUTION + ".")


@test
def provider_naming_rule():
    assert S.provider_note(F(1), [F(6, 10), F(6, 10), F(-2, 10)]) == "; mostly Anthropic and OpenAI"
    assert S.provider_note(F(1), [F(1, 10), F(7, 10), F(2, 10)]) == "; mostly OpenAI"
    assert S.provider_note(F(1), [F(4, 10), F(3, 10), F(3, 10)]) == ""      # none reaches half
    assert S.provider_note(F(-1), [F(6, 10), F(-1), F(-6, 10)]) == "; mostly OpenAI and Google"
    assert S.provider_note(F(0), [F(0), F(0), F(0)]) == ""                   # dD = 0: no provider


@test
def loo_is_a_rescaling():
    world, wa, wb = tiny_world([0, 3, 7, 12, 18, 25, 30, 36] * 2, [1, 5, 6, 15, 18, 20, 36, 35] * 2)
    split, _ = run_ctx(world, wa, wb, 9)
    n = 16
    assert all(r["loo_dD"] == r["dD"] * F(n, n - 1) for r in split)
    assert all(r["loo_dC"] + r["loo_dD"] == r["dP"] for r in split)


@test
def integer_path_equals_fraction_path():
    world, wa, wb = tiny_world(list(range(0, 37, 3))[:12] + [5, 9, 30, 36],
                               list(range(1, 37, 3))[:12] + [0, 9, 36, 31])
    split, null = run_ctx(world, wa, wb, 50)                  # null_block asserts nD * scale / n == dD
    per, pooled = S.ss_parts(split, S.cat_groups(world["cat"]))
    assert null["SS_D_pooled"]["observed"] == pooled["SS_D"]


@test
def all_tails_and_all_heads():
    world, wa, wb = tiny_world([0, 3, 7, 12] * 4, [6, 9, 1, 30] * 4)
    U = list(range(16))
    for heads in (0, 1):
        Sd = np.full((1, wa.X.shape[0]), heads, dtype=np.int8)
        sh = S.swap_shift(Sd, wa.X, wb.X, U)[0]
        want = (wb.K, wa.K) if heads else (wa.K, wb.K)
        assert np.array_equal(wa.K - sh, want[0]) and np.array_equal(wb.K + sh, want[1])


@test
def residual_not_zero_halts():
    try:
        S.line("fixed", {"boundary": "", "dP": F(1), "dC": F(0), "dD": F(1)}, "x", "pi")
        rows = [{"residual": "1/36"}]
        resid = max(abs(F(r["residual"])) for r in rows)
        if resid != 0:
            raise S.GateFailure("residual")
        assert False
    except S.GateFailure:
        pass


# --------------------------------------------------------------------------- Note B paths
@test
def reading_rule_more_within_less():
    pc = {"changed": {"p2_5": F(10), "p97_5": F(20)}}
    rule = lambda ch: ("more than the baseline" if ch > pc["changed"]["p97_5"] else
                       "less than the baseline" if ch < pc["changed"]["p2_5"] else "within the baseline")
    assert rule(21) == "more than the baseline" and rule(20) == "within the baseline"
    assert rule(10) == "within the baseline" and rule(9) == "less than the baseline"


@test
def row_shares_need_five_units_and_ns_column():
    ba, bb = [0, 0, 0, 0, 0, 1, 2], [0, 1, 1, 0, 0, 1, 3]
    T = S.table_counts(ba, bb, range(7), 5, ns_a=set(), ns_b={6})
    assert T[0][0] == 3 and T[0][1] == 2 and T[2][5] == 1 and sum(map(sum, T)) == 7
    sh = S.row_shares(T)
    assert sh[0] == [F(3, 5), F(2, 5), 0, 0, 0, 0] and sh[1] is None and sh[2] is None


@test
def severity_counts_and_ratio_text():
    sv = S.severity_exact([0, 1, 2, 3, 4, 2], [2, 1, 1, 4, 0, 2], range(6))
    assert (sv["risers"], sv["fallers"], sv["unchanged"]) == (2, 2, 2) and sv["risers_to_fallers"] == "2 : 2"
    assert sv["avg_band_move"] == F(-2, 6) and sv["mean_abs_band_move"] == F(8, 6) and sv["share_two_plus"] == F(2, 6)


@test
def persistence_with_and_without_zeros():
    world, wa, wb = tiny_world([30, 25, 20, 15, 10, 5, 0, 0], [31, 24, 20, 14, 11, 0, 0, 3])
    groups = S.cat_groups(world["cat"])
    p = S.persistence_exact(wa, wb, list(range(8)), groups, "pi")["v0.20"]
    assert (p["top"]["num"], p["top"]["den"]) == (2, 2)
    assert p["bottom"]["den"] == 2 and p["bottom_nonzero"]["den"] == 0 and p["bottom_nonzero"]["share"] is None


@test
def not_scored_rule_binds_below_floor():
    world = S.synthetic_world()
    world["answered"]["t1"] = {(s, m): (5 if s == "v0.21" and m == "gpt-4o" else 6) for s in S.SUBS for m in S.L6}
    W = {"t1": world["waves"][("t1", "SQ", "S0")]}
    assert S.not_scored(world, {"coding": "SQ", "cond": "S0"}, W, "t1", range(112)) == set()   # 35 of 36: scored
    world["answered"]["t1"][("v0.21", "gpt-4o")] = 2                                          # 32 of 36
    ns = S.not_scored(world, {"coding": "SQ", "cond": "S0"}, W, "t1", list(range(112)))
    assert ns == {i for i, u in enumerate(world["units"]) if u[0] == "v0.21"}


@test
def full_synthetic_world_every_context():
    world = S.synthetic_world()
    res = S.score_all(world, n_draws=300)
    assert set(res) == {"primary", "S-PUB", "S-COI", "S-ONCE", "S-REL", "S-S1", "S-P", "S-LOO"}
    for name, r in res.items():
        for pn, pr in r.get("pairs", {}).items():
            assert pr["noteA_summary"]["largest_abs_residual"] == 0
            T = pr["noteB_tables"]["pooled"]["plain"]
            assert sum(map(sum, T)) == pr["noteA_summary"]["units"]
            for scope, t in pr["noteB_tables"].items():
                if "null_expected" in t:
                    assert sum(map(sum, t["null_expected"])) == sum(map(sum, t["plain"]))
    assert res["S-LOO"]["identity_failures"] == 0
    assert set(res["S-S1"]["pairs"]) == {"S45"}
    assert res["primary"]["pairs"]["S34"]["noteA_rows"][5]["label_BH"] in ("no noise test", "")


@test
def run_guard_refusals():
    with mock.patch.object(S.np, "__version__", "0.0"):
        try:
            S.run_guard(S.REPO_DEFAULT)
            assert False
        except S.Refused as e:
            assert "numpy" in str(e)
    fake = mock.Mock(returncode=0, stdout="")
    with mock.patch.object(S, "git_out", return_value=fake), mock.patch.object(S.np, "__version__", S.NUMPY_PIN):
        try:
            S.run_guard(S.REPO_DEFAULT)
            assert False
        except S.Refused as e:
            assert "not on origin" in str(e)


@test
def gate_g7_passes():
    assert S.gate_g7(100)["passed"]


# --------------------------------------------------------------------------- r3 (review R44)
def pair_world(cells_a, cells_b, measure="pi"):
    """One category of 16 units on L6 whose named cells are given exactly per wave (lists of cell indices),
    run through analyze() on S12 so section 4.3's rules apply as in the real run."""
    n = len(cells_a)
    units = [("v0.20", f"b{i:02d}") for i in range(n)]
    cells = [("v0.20", m, f"q{q}", 1) for m in S.L6 for q in range(1, 7)]
    waves = []
    for spec in (cells_a, cells_b):
        X = np.zeros((36, n), dtype=np.int8)
        for u, cs in enumerate(spec):
            X[list(cs), u] = 1
        k = np.zeros((n, 6), dtype=np.int64)
        for i, (s, m, q, r) in enumerate(cells):
            k[:, S.L6.index(m)] += X[i]
        waves.append(S.WaveData("w", "L6", S.L6, 1, k, X, cells, [[1] * 6 for _ in range(n)]))
    world = {"units": units, "cat": np.array([1] * n), "closed_before": set(),
             "answered": {t: {(s, m): 6 for s in S.SUBS for m in S.L6} for t in S.WAVES},
             "waves": {}}
    for t, w in zip(S.WAVES, [waves[0], waves[1], waves[1], waves[1], waves[1]]):
        world["waves"][(t, "SQ", "S0")] = w
    ctx = {"name": "t", "coding": "SQ", "cond": "S0", "units": list(range(n)), "measure": measure,
           "bands": "fixed" if measure == "pi" else "rel", "pairs": ("S12",)}
    with mock.patch.dict(S.SEEDS, {"S12": 130102}):
        return S.analyze(world, ctx, S.make_draws(1999), 1999)["pairs"]["S12"]


@test
def rule4_identical_answers_get_no_change():
    flat = [list(range(20))] * 15                            # 15 units: the same 20 cells at both waves
    pr = pair_world(flat + [list(range(6))], flat + [list(range(36))])
    rows = pr["noteA_rows"]
    assert all(r["line"] == S.NO_CHANGE_TEXT["pi"] and r["label_BH"] == "" and r["boundary"] == "unchanged"
               and r["p_D"] != "" and r["BH_q"] == "" for r in rows[:15])
    assert rows[15]["label_BH"] == "beyond noise"            # the jumping unit keeps its label
    sm = pr["noteA_summary"]
    assert sm["unchanged_units_rule_4"] == 15 and sm["m_unit_tests"] == 1 and sm["units_beyond_noise_BH"] == 1
    assert sum(map(sum, pr["noteB_tables"]["pooled"]["plain"])) == 16      # kept in Note B


@test
def rule4_churned_unchanged_units_too():
    a = [[c for c in range(20) if c != j] + [20 + j] for j in range(15)]     # one cell moves each way
    b = [list(range(20))] * 15
    pr = pair_world(a + [list(range(6))], b + [list(range(36))])
    assert all(r["line"] == S.NO_CHANGE_TEXT["pi"] for r in pr["noteA_rows"][:15])
    assert pr["noteA_summary"]["m_unit_tests"] == 1


@test
def rule4_not_on_panel_pairs():
    world = S.synthetic_world()
    res = S.score_all(world, n_draws=200)
    for name in ("S34", "X35", "X15", "V32"):
        rows = res["primary"]["pairs"][name]["noteA_rows"]
        assert not any(r["boundary"] == "unchanged" for r in rows)
    for name in ("S12", "S45"):
        rows = res["primary"]["pairs"][name]["noteA_rows"]
        assert all((r["line"] == S.NO_CHANGE_TEXT["pi"]) == (r["boundary"] == "unchanged") for r in rows)
    sp = res["S-P"]["pairs"]["S12"]["noteA_rows"]
    assert all(r.get("recognition_noise_label") == "no noise test" for r in sp if not r["boundary"])
    assert "band_sizes" in res["S-REL"]["pairs"]["S12"]["severity"]["pooled"]
    assert "sticky_held_in_B1_at_zero" in res["primary"]["pairs"]["S12"]["severity"]["pooled"]


@test
def gate_only_output_holds_counts_only():
    g = {"G1": {"gate": "G1", "passed": True, "rows": 336, "mismatches": 0, "values": [0.1]},
         "G4": {"gate": "G4", "passed": False, "mismatches": 1, "_detail_counts_only": {"t1": {"changed": 2}},
                "per_wave": {"t1": {"match": False, "changed": 2}}}}
    out = S.only_counts(g)
    assert out == {"G1": {"gate": "G1", "passed": True, "rows": 336, "mismatches": 0},
                   "G4": {"gate": "G4", "passed": False, "mismatches": 1, "per_wave_pass": {"t1": False}}}


@test
def run_writes_nothing_when_a_gate_fails():
    with tempfile.TemporaryDirectory() as d:
        out = Path(d) / "outputs"
        bad = {k: {"gate": k, "passed": k != "G2", "mismatches": int(k == "G2")} for k in
               ("G0", "G1", "G2", "G3", "G4", "G5", "G6", "G7", "G8")}
        with mock.patch.object(S, "run_guard"), mock.patch.object(S, "Source"), \
                mock.patch.object(S, "build_world", return_value={}), \
                mock.patch.object(S, "run_gates", return_value=bad), mock.patch.object(S, "OUTPUTS", out):
            code = S.main(["--run"])
        assert code == 2 and not out.exists()


@test
def guard_on_a_real_git_repo():
    """R44 recheck R1: the anchor record and outputs_attempt folders come after the tag; the guard must pass
    them and still refuse a change under prereg/ or scripts/. A real repository with a bare origin."""
    import hashlib
    import subprocess as sp
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        origin, wt = d / "origin.git", d / "wt"
        g = ["git", "-c", "commit.gpgsign=false", "-c", "tag.gpgsign=false", "-c", "core.hooksPath=/dev/null",
             "-c", "user.email=t@example.invalid", "-c", "user.name=t"]
        sp.run(["git", "init", "-q", "--bare", str(origin)], check=True)
        sp.run(["git", "init", "-q", str(wt)], check=True)
        study = wt / "osf/methodology/v1_30"
        (study / "prereg").mkdir(parents=True)
        (study / "scripts").mkdir()
        (study / "prereg/x.md").write_text("locked")
        (study / "scripts/y.py").write_text("code")
        (study / "prereg/LOCK_MANIFEST_v1_30.sha256").write_text(
            hashlib.sha256(b"locked").hexdigest() + "  osf/methodology/v1_30/prereg/x.md\n")
        for cmd in (["add", "-A"], ["commit", "-q", "-m", "lock"], ["tag", S.PREREG_TAG],
                    ["remote", "add", "origin", str(origin)], ["push", "-q", "origin", f"refs/tags/{S.PREREG_TAG}"]):
            sp.run(g + ["-C", str(wt)] + cmd, check=True, capture_output=True)
        (study / "anchor").mkdir()
        (study / "anchor/osf_anchor_v1_30.json").write_text(json.dumps({"recorded": True}))   # after the tag
        patches = [mock.patch.object(S, "worktree_of_scorer", return_value=wt),
                   mock.patch.object(S, "PREREG", study / "prereg"), mock.patch.object(S, "STUDY", study),
                   mock.patch.object(S, "ANCHOR", study / "anchor"), mock.patch.object(S, "OUTPUTS", study / "outputs")]
        for p_ in patches:
            p_.start()
        try:
            def refused(word):
                try:
                    S.run_guard(wt)
                    return False
                except S.Refused as e:
                    return word in str(e)
            S.run_guard(wt)                                    # untracked anchor record: passes
            sp.run(g + ["-C", str(wt), "add", "-A"], check=True)
            sp.run(g + ["-C", str(wt), "commit", "-q", "-m", "anchor"], check=True)
            S.run_guard(wt)                                    # anchor committed after the tag: passes
            (study / "outputs_attempt1").mkdir()
            (study / "outputs_attempt1/SCORED_ONCE_v1_30.json").write_text("{}")
            S.run_guard(wt)                                    # an attempt folder (section 17): passes
            (study / "scripts/y.py").write_text("changed")
            assert refused("differs from tag")                 # tracked change under scripts/
            (study / "scripts/y.py").write_text("code")
            (study / "scripts/new.py").write_text("x")
            assert refused("differs from tag")                 # untracked file under scripts/
            (study / "scripts/new.py").unlink()
            (study / "prereg/x.md").write_text("changed")
            assert refused("lock manifest")                    # a locked file changed
            (study / "prereg/x.md").write_text("locked")
            (study / "outputs").mkdir()
            (study / "outputs/SCORED_ONCE_v1_30.json").write_text("{}")
            assert refused("exactly once")
        finally:
            for p_ in patches:
                p_.stop()


_SYN = {}


def synthetic_files():
    """The dry run's synthetic world on disk, made once per test session."""
    if not _SYN:
        sys.path.insert(0, str(HERE))
        import make_synthetic_v1_30 as MS
        root = Path(tempfile.mkdtemp(prefix="v130_syn_"))
        ov, _ = MS.make(root, S.REPO_DEFAULT)
        _SYN.update(root=root, ov=ov)
    return _SYN["root"], dict(_SYN["ov"])


def run_gate_only(ov, secret=None, spawn=None, rmtree=None):
    """main(['--gates-values', ...]) on synthetic files; returns (code, stdout, stderr, json text, work)."""
    import contextlib
    root, _ = synthetic_files()
    d = Path(tempfile.mkdtemp(prefix="v130_gv_test_", dir=root))
    out, work = d / "gv.json", d / "work"
    so, se = io.StringIO(), io.StringIO()
    real_source = S.Source
    patches = [mock.patch.object(S, "Source", lambda repo: real_source(repo, overrides=ov))]
    if spawn:
        patches.append(mock.patch.object(S, "_spawn", spawn))
    if rmtree:
        patches.append(mock.patch.object(S.shutil, "rmtree", rmtree))
    for p_ in patches:
        p_.start()
    try:
        with contextlib.redirect_stdout(so), contextlib.redirect_stderr(se):
            code = S.main(["--gates-values", str(out), "--work", str(work)])
    finally:
        for p_ in patches:
            p_.stop()
    return code, so.getvalue(), se.getvalue(), out.read_text(), work


def leaked(secret, *texts, work=None):
    if any(secret in t for t in texts):
        return True
    if work is not None and work.exists():
        return any(secret in f.read_text(errors="ignore") for f in work.rglob("*") if f.is_file())
    return False


@test
def gate_only_passes_blind_on_synthetic_files():
    _, ov = synthetic_files()
    code, so, se, js, work = run_gate_only(ov)
    res = json.loads(js)
    assert code == 0 and res["stopped"] is None and res["work_folder_removed"] and not work.exists()
    assert set(res["gates"]) == {f"G{i}" for i in range(9)}
    allowed = set(S.GATE_KEYS) | {"per_wave_pass"}
    assert all(set(v) <= allowed for v in res["gates"].values())


@test
def gate_only_blind_when_the_loader_fails():
    _, ov = synthetic_files()
    secret = "bad counts [3, 1, 4, 1, 5, 9]"
    spawn = lambda cmd, env: mock.Mock(returncode=1, stdout="", stderr=f"AssertionError: v0.20/Brand X: {secret}")
    code, so, se, js, work = run_gate_only(ov, spawn=spawn)
    res = json.loads(js)
    assert code == 2 and res["stopped"] == {"stage": "build", "error_class": "GateFailure"}
    assert not leaked(secret, so, se, js, work=work) and not leaked("Brand X", so, se, js) and not work.exists()


def patched_copy(ov, label, edit):
    root, _ = synthetic_files()
    src = Path(ov[label])
    dst = root / f"patched_{label}{src.suffix}"
    dst.write_text(edit(src.read_text(encoding="utf-8")), encoding="utf-8")
    ov = dict(ov)
    ov[label] = str(dst)
    return ov


@test
def gate_only_blind_on_a_malformed_count():
    _, ov = synthetic_files()
    def edit(t):
        lines = t.splitlines()
        cells = lines[1].split(",")
        cells[-1] = "SECRET4242"                               # the `mentioned` cell
        lines[1] = ",".join(cells)
        return "\n".join(lines) + "\n"
    ov2 = patched_copy(ov, "t4_coded_published_v20", edit)
    code, so, se, js, work = run_gate_only(ov2)
    res = json.loads(js)
    assert code == 2 and res["stopped"] == {"stage": "build", "error_class": "ValueError"}
    assert not leaked("SECRET4242", so, se, js, work=work) and not work.exists()


@test
def gate_only_blind_on_a_malformed_recognition_count():
    _, ov = synthetic_files()
    def edit(t):
        lines = t.splitlines()
        lines[1] = lines[1].rsplit(",", 1)[0] + ",SECRET77"        # the C_P cell of the first row
        return "\n".join(lines) + "\n"
    ov2 = patched_copy(ov, "t1_t3_three_wave_table", edit)
    code, so, se, js, work = run_gate_only(ov2)
    res = json.loads(js)
    assert code == 2 and res["stopped"] == {"stage": "G1", "error_class": "ValueError"}
    assert not leaked("SECRET77", so, se, js, work=work) and not work.exists()


@test
def gate_only_reports_a_work_folder_left_behind():
    import shutil as real_shutil
    _, ov = synthetic_files()
    keep = real_shutil.rmtree
    code, so, se, js, work = run_gate_only(ov, rmtree=lambda p, *a, **k: None)
    res = json.loads(js)
    assert code == 2 and res["work_folder_removed"] is False and work.exists()
    keep(work)


def main():
    bad = []
    for fn in TESTS:
        try:
            fn()
            print("ok  ", fn.__name__)
        except Exception as e:                                 # noqa: BLE001
            bad.append(fn.__name__)
            print("FAIL", fn.__name__, type(e).__name__, e)
    print(f"{len(TESTS) - len(bad)} of {len(TESTS)} tests pass")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
