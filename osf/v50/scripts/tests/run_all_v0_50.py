#!/usr/bin/env python3
"""Kit tests for AIAS v0.50 (#62). SYNTHETIC DATA ONLY: every unit, term, predictor and search-interest value
here is generated; no Google Trends value, snapshot, Stage 2 file or study score is read. The acquisition script
runs only in mock mode (v0.43's mock layer); the scorer runs only in dry-run mode.

  python3 run_all_v0_50.py            all tests; exit 0 only if every test passes
"""
import csv
import datetime as dt
import io
import json
import os
import sys
import tempfile
import contextlib

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, os.path.abspath(os.path.join(SCRIPTS, "../../v43/scripts")))
sys.path.insert(0, SCRIPTS)
import trends_common_v0_43 as tc  # noqa: E402
import score_v0_43 as s43  # noqa: E402
import score_v0_50 as s50  # noqa: E402
import acquire_trends_v0_50 as acq  # noqa: E402

SIZES = {"v0.19": 16, "v0.20": 24, "v0.21": 24, "v0.22": 24, "v0.23": 24}


# ------------------------------------------------------------------ synthetic world
def make_world(tmp, rho, seed, noise=0.04):
    """A synthetic world of 112 units in five strata. Planted association `rho` between P_new and the lasting
    trend over Nov-Jan (within stratum, beyond the level). Writes a temp repo root, registries and predictors."""
    rng = np.random.default_rng(seed)
    root, reg = os.path.join(tmp, "root"), os.path.join(tmp, "reg")
    for d in (os.path.join(root, "osf/v43/registries"), os.path.join(root, "osf/v50/anchor"), reg):
        os.makedirs(d, exist_ok=True)
    units, terms, bundles, simterms, pred = [], {"chosen": {}}, {"substrates": {}}, {}, []
    for s, n in SIZES.items():
        z = rng.standard_normal(n)
        lvl = np.exp(0.45 * z + 0.5 * rng.standard_normal(n)) * 1000.0
        e = rng.standard_normal(n)
        trend = 0.003 * (rho * z + np.sqrt(1 - rho * rho) * e)
        names = [f"T{s[-2:]}u{i:02d}" for i in range(n)]
        for i, u in enumerate(names):
            units.append({"substrate": s, "unit": u, "search_name": u, "cell": "D" if (s == "v0.22" and i < 5) else ""})
            terms["chosen"][f"{s}|{u}"] = {"term": u, "kind": "topic" if i % 2 == 0 else "plain"}
            simterms[u] = {"base": float(lvl[i]), "trend": float(trend[i]), "season": 0.08}
            p = round(50 + 12 * z[i])  # integer text: exact ties, as in the stored column
            pred.append({"substrate": s, "unit": u, "P_new": str(p), "P_t3": f"{p + rng.normal(0, 4):.6f}",
                         "Cs_t4": f"{rng.uniform(20, 90):.4f}" if i % 3 else "", "Cov_t4": f"{rng.uniform(0, 1):.4f}" if i % 2 else "",
                         "pi_t4": f"{rng.uniform(0, 1):.4f}", "G_t4": f"{rng.uniform(0, 1):.4f}" if i % 3 == 1 else "",
                         "Cs_t3": f"{rng.uniform(20, 90):.4f}" if i % 2 else "", "P_new_SQ": str(p + (5 if i == 3 else 0)),
                         "Cs_t4_SQ": f"{rng.uniform(20, 90):.4f}" if i % 3 else "", "Cov_t4_SQ": f"{rng.uniform(0, 1):.4f}" if i % 2 else ""})
        mb = tc.main_bundles(names, lambda u, _l=dict(zip(names, lvl)): (-_l[u], u))
        bundles["substrates"][s] = {"main_bundles": mb, "terms": {u: u for u in names}}
    with open(os.path.join(reg, "units.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["substrate", "unit", "search_name", "cell"], lineterminator="\n")
        w.writeheader()
        w.writerows(units)
    tc.dump_json(bundles, os.path.join(reg, "bundles.json"))
    tc.dump_json(bundles, os.path.join(root, "osf/v43/registries/bundles_v0_43.json"))
    tc.dump_json(terms, os.path.join(reg, "terms.json"))
    tc.dump_json({"synthetic": True}, os.path.join(root, "osf/v50/anchor/osf_anchor_v0_50.json"))
    with open(os.path.join(reg, "predictors.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(pred[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(pred)
    mocks = []
    for k in (1, 2, 3):
        m = os.path.join(tmp, f"mock{k}")
        os.makedirs(m, exist_ok=True)
        tc.dump_json({"seed": seed * 10 + k, "noise": noise, "terms": simterms}, os.path.join(m, "_sim.json"))
        tc.dump_json({"total_searches_left": 250}, os.path.join(m, "_account.json"))
        mocks.append(m)
    return root, reg, mocks


def quiet(fn, *a):
    buf_o, buf_e = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(buf_o), contextlib.redirect_stderr(buf_e):
        rc = fn(*a)
    return rc, buf_o.getvalue() + buf_e.getvalue()


def acquire_three(root, mocks):
    times = ["2027-02-03T07:00:00+00:00", "2027-02-04T08:00:00+00:00", "2027-02-05T09:00:00+00:00"]
    rcs = []
    for n, (m, t) in enumerate(zip(mocks, times), start=1):
        rcs.append(quiet(acq.main, ["pull", "--n", str(n), "--root", root, "--mock", m, "--tag-check", "present",
                                    "--now", t])[0])
    return rcs


def dry_score(root, reg, out, B=1500, extra=()):
    pulls = [acq.pull_dir(root, n) for n in (1, 2, 3)]
    rc, txt = quiet(s50.main, ["dry-run", "--pulls", *pulls, "--registries", reg, "--predictors",
                               os.path.join(reg, "predictors.csv"), "--out", out, "--B-perm", str(B),
                               "--B-boot", str(B), *extra])
    return rc, s43.read_json(os.path.join(out, "v50_verdicts_DRYRUN.json")) if rc == 0 else None, txt


# ------------------------------------------------------------------ tests
def t_end_to_end_lead_and_lag():
    """Mock pulls V1-V3 + dry-run scoring recover a planted lead world (R1) and a planted lag world (R3)."""
    res = {}
    for rho, want_code, want in ((0.7, "R1", ("CONFIRMED", "FALSIFIED")), (-0.7, "R3", ("FALSIFIED", "CONFIRMED"))):
        with tempfile.TemporaryDirectory() as tmp:
            root, reg, mocks = make_world(tmp, rho, 7)
            rcs = acquire_three(root, mocks)
            rc, out, txt = dry_score(root, reg, os.path.join(tmp, "out"))
            t = out["tests"]
            res[rho] = (rcs == [0, 0, 0] and rc == 0 and out["readings"]["H62"]["code"] == want_code
                        and (t["H62_Lead"]["verdict"], t["H62_Lag"]["verdict"]) == want
                        and abs(t["H62_Lag"]["rho"] + t["H62_Lead"]["rho"]) < 1e-12
                        and out["parity_D1_equals_primary"] and out["firewall"]["pass_"]
                        and out["manipulation_checks"]["MC_PullReliability"]["pass_"]
                        and out["tests"]["H62_Grounding"]["verdict"] == "NOT IN FORCE")
            res[f"reading_{rho}"] = out["readings"]["H62"]["sentence"][:90]
    return all(v for k, v in res.items() if not str(k).startswith("reading")), res


def t_lag_identity():
    """The lag test on -X mirrors the lead test on X with the same generator (rho, p, intervals), with ties."""
    rng = np.random.default_rng(500090)
    rows = []
    for s, n in SIZES.items():
        x = np.round(rng.normal(0, 1, n), 1)
        y = 0.3 * x + rng.normal(0, 1, n)
        lv = rng.normal(0, 1, n)
        rows += [{"sub": s, "X": float(a), "Y": float(b), "L": float(c)} for a, b, c in zip(x, y, lv)]
    lead, lag = s50.run_pair(rows, "X", "Y", ["L"], 500041, None, 2000, 2000, 60)
    dots = s43.run_stat(rows, ("X", "Y", ["L"]), 500041, 2000, 0, boot=False)
    ok = (abs(lead["rho"] + lag["rho"]) < 1e-12 and abs(lead["ci90"][0] + lag["ci90"][1]) < 1e-12
          and abs(lead["ci90"][1] + lag["ci90"][0]) < 1e-12 and abs(lead["p_two"] - lag["p_two"]) < 1e-12
          and dots["p_one"] == lead["p_one"])
    # lower-tail p of the lead test on the same permutation draws equals the lag test's one-sided p
    rng2 = np.random.default_rng(500041)
    strata = [{k: np.array([r[k] for r in rows if r["sub"] == s], float) for k in ("X", "Y", "L")} for s in SIZES]
    rho, ry, rx = s43.rho_pw(strata, ("X", "Y", ["L"]))
    _, _, rp = s43.perm_p(ry, rx, rho, 2000, rng2)
    lower = (1 + np.sum(rp <= rho + s43.EPS)) / 2001
    ok = ok and abs(lower - lag["p_one"]) < 1e-12
    return ok, {"lead": (lead["verdict"], round(lead["rho"], 4)), "lag": (lag["verdict"], round(lag["rho"], 4)),
                "lag_p_one": lag["p_one"], "lead_lower_tail_p": float(lower)}


def t_readings_table():
    """Every verdict combination maps to one reading; the four impossible ones raise; R9 below n = 60; the
    level-control clause is printed for R1 and R2 only; partly-seen mode removes the CONFIRMED word."""
    V = ["CONFIRMED", "MARGINAL", "FALSIFIED", "UNDETERMINED"]
    got, bad = {}, 0
    for a in V:
        for b in V:
            lead = {"verdict": a, "n": 105, "rho": 0.2, "ci90": [0.05, 0.35], "p_two": 0.04}
            lag = {"verdict": b}
            try:
                got[(a, b)] = s50.reading(lead, lag, 0.05)["code"]
            except AssertionError:
                bad += 1
    r9 = s50.reading({"verdict": "UNDETERMINED", "n": 50}, {"verdict": "UNDETERMINED"}, None)["code"]
    nr1 = s50.reading({"verdict": "CONFIRMED", "n": 105, "rho": 0.2, "ci90": [0.05, 0.35], "p_two": 0.04},
                      {"verdict": "FALSIFIED"}, 0.05)
    r3 = s50.reading({"verdict": "FALSIFIED", "n": 105, "rho": -0.2, "ci90": [-0.35, -0.05], "p_two": 0.04},
                     {"verdict": "CONFIRMED"}, 0.05)
    ps = s50.apply_partly_seen({"verdict": "CONFIRMED", "labels": []})
    ok = (len(got) == 12 and bad == 4 and r9 == "R9" and nr1["not_robust_to_level_control"]
          and "not robust to the level control" in nr1["sentence"] and "not robust" not in r3["sentence"]
          and ps["verdict"] == "MARGINAL" and ps["labels"])
    return ok, {"mapped": len(got), "impossible": bad, "R9": r9}


def t_mirror_sentences():
    """R1/R3 and R2/R4 differ only in the direction words (S2)."""
    a = s50.SENT["R1"].replace("gained", "X").replace("lead", "Y")
    b = s50.SENT["R3"].replace("lost", "X").replace("lag", "Y")
    c = s50.SENT["R2"].replace("lead", "Y")
    d = s50.SENT["R4"].replace("lag", "Y")
    e = s50.SENT["R6"].replace("lead", "Q").replace("lag", "lead").replace("Q", "lag")
    f = s50.SENT["R1p"].replace("lead", "Y")
    g = s50.SENT["R3p"].replace("lag", "Y")
    return a == b and c == d and e == s50.SENT["R7"] and f == g, {}


def t_tie_rule():
    """S4: the P_new file carries the stored text; equal text gives exact ties and average ranks; a recomputed
    value that is equal only within 1e-9 would break the tie and change the ranks."""
    with tempfile.TemporaryDirectory() as tmp:
        os.makedirs(os.path.join(tmp, "osf/v50/registries/inputs"))
        os.makedirs(os.path.join(tmp, "osf/v43/registries"))
        with open(os.path.join(tmp, s50.REG["v112"][0]), "w", encoding="utf-8") as fh:
            fh.write("substrate,brand,P_comparator\nv0.19,A,33.333333333333336\nv0.19,B,33.333333333333336\nv0.19,C,50.0\n")
        with open(os.path.join(tmp, s50.REG["units"][0]), "w", encoding="utf-8") as fh:
            fh.write("substrate,unit\nv0.19,A\nv0.19,B\nv0.19,C\n")
        path, _ = s50.build_pnew(tmp)
        rows = s50.read_csv(path)
    text_ok = [r["P_new"] for r in rows] == ["33.333333333333336", "33.333333333333336", "50.0"]
    stored = [s50.f(r["P_new"]) for r in rows]
    recomputed = [33.33333333333333, 33.333333333333336, 50.0]  # equal within 1e-9, not equal
    r_stored = list(s43.rankdata(stored))
    r_recomp = list(s43.rankdata(recomputed))
    return text_ok and r_stored == [1.5, 1.5, 3.0] and r_recomp != r_stored, {"stored_ranks": r_stored,
                                                                             "recomputed_ranks": r_recomp}


def t_firewall():
    """A week after 2027-01-30 never survives parsing (Design A cut); forbidden folders raise; dry-run refuses an
    unmarked folder; the real data folders are refused in dry-run."""
    with tempfile.TemporaryDirectory() as tmp:
        root, reg, mocks = make_world(tmp, 0.0, 11)
        units, bundles, kinds = s50.load_registries(os.path.join(reg, "units.csv"), os.path.join(reg, "bundles.json"),
                                                    os.path.join(reg, "terms.json"))
        sim = s43.read_json(os.path.join(mocks[0], "_sim.json"))
        d = os.path.join(tmp, "snapshot_like_2027-03-01")
        os.makedirs(d)
        tc.dump_json({"synthetic": True}, os.path.join(d, "_SYNTHETIC.json"))
        import acquire_trends_v0_43 as a43
        for s in s50.SUBSTRATES:
            for j, us in enumerate(bundles["substrates"][s]["main_bundles"] if "substrates" in bundles else bundles[s]["main_bundles"]):
                q = ",".join(us)
                resp = a43.sim_response(sim, q, "2025-05-04 2027-02-27")
                rec = {"units": us, "status": "ok", "n_attempts": 1, "params": {"date": "2025-05-04 2027-02-27"},
                       "attempts": [{"utc": "2027-03-01T06:00:00+00:00", "response": resp}]}
                tc.dump_json(rec, os.path.join(d, f"{s}_b{j}.json"))
        fw = s50.Firewall(True, [])
        sers, meta = s50.load_pull(fw, d, bundles, "primary")
        lw = set(fw.last_week.values())
        cut_ok = lw == {"2027-01-24"} and set(fw.dropped.values()) == {4} and meta["ok"] == 28
        allweeks = max(max(sr.weeks) for s in s50.SUBSTRATES for sr in sers[s] if sr)
        raised = []
        for bad in (os.path.join(tmp, "stage2_1"), os.path.join(tmp, "snapshot_2026-12-01"), os.path.join(tmp, "unmarked"),
                    os.path.join(s50.ROOT, "osf/v43/data/trends_raw/x"), os.path.join(s50.ROOT, "osf/v50/data/trends_raw/v50_pull_1")):
            os.makedirs(bad, exist_ok=True) if bad.startswith(tmp) else None
            try:
                s50.Firewall(True, []).check_dir(bad)
                raised.append(False)
            except s50.FirewallError:
                raised.append(True)
        st = s50.firewall_self_test()
    return cut_ok and allweeks == dt.date(2027, 1, 24) and all(raised) and st["pass_"], {"last_week": sorted(lw), "raised": raised}


def t_acquire_guards():
    """The acquisition script refuses before 2027-02-03 06:00 UTC, without the tag or the anchor, with fewer than
    84 searches left, within 24 hours of the previous pull, and a second pull of the same number; make-up only on
    the next UTC day and only for missing bundles."""
    out = {}
    with tempfile.TemporaryDirectory() as tmp:
        root, reg, mocks = make_world(tmp, 0.0, 13)
        base = ["--root", root, "--mock", mocks[0], "--tag-check", "present"]
        out["early"] = quiet(acq.main, ["pull", "--n", "1", *base, "--now", "2027-02-03T05:59:00+00:00"])[0]
        out["no_tag"] = quiet(acq.main, ["pull", "--n", "1", "--root", root, "--mock", mocks[0], "--tag-check", "absent",
                                         "--now", "2027-02-03T07:00:00+00:00"])[0]
        tc.dump_json({"total_searches_left": 83}, os.path.join(mocks[0], "_account.json"))
        out["quota"] = quiet(acq.main, ["pull", "--n", "1", *base, "--now", "2027-02-03T07:00:00+00:00"])[0]
        tc.dump_json({"total_searches_left": 250}, os.path.join(mocks[0], "_account.json"))
        out["pull1"] = quiet(acq.main, ["pull", "--n", "1", *base, "--now", "2027-02-03T07:00:00+00:00"])[0]
        out["again"] = quiet(acq.main, ["pull", "--n", "1", *base, "--now", "2027-02-03T09:00:00+00:00"])[0]
        b2 = ["--root", root, "--mock", mocks[1], "--tag-check", "present"]
        out["spacing"] = quiet(acq.main, ["pull", "--n", "2", *b2, "--now", "2027-02-04T06:59:00+00:00"])[0]
        out["makeup_same_day"] = quiet(acq.main, ["makeup", "--n", "1", *base, "--now", "2027-02-03T20:00:00+00:00"])[0]
        out["makeup_next_day"] = quiet(acq.main, ["makeup", "--n", "1", *base, "--now", "2027-02-04T07:00:00+00:00"])
        out["pull2"] = quiet(acq.main, ["pull", "--n", "2", *b2, "--now", "2027-02-04T07:00:01+00:00"])[0]
        os.remove(os.path.join(root, "osf/v50/anchor/osf_anchor_v0_50.json"))
        out["no_anchor"] = quiet(acq.main, ["pull", "--n", "3", "--root", root, "--mock", mocks[2], "--tag-check",
                                            "present", "--now", "2027-02-05T09:00:00+00:00"])[0]
        n_files = len([x for x in os.listdir(acq.pull_dir(root, 1)) if x.endswith(".json") and not x.startswith("_")])
        marker = os.path.exists(os.path.join(acq.pull_dir(root, 1), "_SYNTHETIC.json"))
    ok = (out["early"] == 2 and out["no_tag"] == 2 and out["quota"] == 2 and out["pull1"] == 0 and out["again"] == 2
          and out["spacing"] == 2 and out["makeup_same_day"] == 2 and out["makeup_next_day"][0] == 0
          and "nothing to make up" in out["makeup_next_day"][1] and out["pull2"] == 0 and out["no_anchor"] == 2
          and n_files == 28 and marker)
    out["makeup_next_day"] = out["makeup_next_day"][0]
    return ok, out


def t_scored_once_and_guards():
    """SCORED_ONCE is written with mode 'x' (a second write fails); run refuses without the tag on origin."""
    with tempfile.TemporaryDirectory() as tmp:
        p = os.path.join(tmp, "outputs/SCORED_ONCE_v0_50.json")
        s50.scored_once(tmp, p, "B", False, None, [])
        try:
            s50.scored_once(tmp, p, "B", False, None, [])
            second = False
        except FileExistsError:
            second = True
        try:
            s50.run_guards(tmp)
            refused = False
        except s50.Refused:
            refused = True
        g = os.path.join(tmp, "DEV.md")
        with open(g, "w", encoding="utf-8") as fh:
            fh.write("PRIOR_LOOK_GRADE: b\n")
        grade_b = s50.read_grade(g)[:2]
    return second and refused and grade_b == ("b", False), {"grade_b_without_approval": grade_b}


def t_choice14_both_answers():
    """Choice 14. (i) "early": every test's level is W(2026-10-10), the bridge pairs keep B's level, the clause sits
    on the bridges and no S-EarlyLevel set runs. (ii) "base": r1's tests, S-EarlyLevel beside them, the clause
    two-sided. The early level is read from the same pulls and differs from L over B."""
    res = {}
    keep = s50.PRIMARY_LEVEL
    try:
        with tempfile.TemporaryDirectory() as tmp:
            root, reg, mocks = make_world(tmp, 0.0, 17)
            acquire_three(root, mocks)
            s50.PRIMARY_LEVEL = "early"
            rc, out, txt = dry_score(root, reg, os.path.join(tmp, "out_i"), B=300)
            rows = s50.read_csv(os.path.join(tmp, "out_i", "v50_unit_table_DRYRUN.csv"))
            t = out["tests"]
            res["i"] = (rc == 0 and t["H62_Lead"]["spec"]["controls"] == ["L_early"]
                        and t["H62_Bridge_Lead"]["spec"]["controls"] == ["L"]
                        and t["H62_Legacy_Bridge_Lead"]["spec"]["controls"] == ["L"]
                        and t["H62_Consistency"]["spec"]["controls"] == ["L_early", "P_new"]
                        and "S-EarlyLevel" not in out["sensitivities"]
                        and "four weeks to 7 November 2026" in out["readings"]["H62"]["sentence"]
                        and "four weeks to 10 October 2026" in out["readings"]["H62_Bridge"]["sentence"]
                        and out["parity_D1_equals_primary"] and out["primary_level"] == "early")
            have = sum(1 for r in rows if r["L_early"] != "")
            differ = sum(1 for r in rows if r["L_early"] != "" and r["L"] != "" and float(r["L_early"]) != float(r["L"]))
            s50.PRIMARY_LEVEL = "base"
            rc2, out2, txt2 = dry_score(root, reg, os.path.join(tmp, "out_ii"), B=300)
            t2 = out2["tests"]
            res["ii"] = (rc2 == 0 and t2["H62_Lead"]["spec"]["controls"] == ["L"] and "H62_Bridge_Lead" not in t2
                         and out2["sensitivities"]["S-EarlyLevel"]["H62_Lead"]["spec"]["controls"] == ["L_early"]
                         and "four weeks to 10 October 2026" in out2["readings"]["H62"]["sentence"])
    finally:
        s50.PRIMARY_LEVEL = keep
    return res["i"] and res["ii"] and have == 112 and differ > 0, dict(res, L_early_defined=have, differs_from_L=differ)


def t_two_sided_clause():
    """(ii): R6, R7 or R8 with a lag CONFIRMED under the other level adds the lag sentence; R3 doesn't."""
    lead = {"verdict": "UNDETERMINED", "n": 105, "rho": -0.10, "ci90": [-0.26, 0.06], "p_two": 0.3}
    a = s50.reading(lead, {"verdict": "UNDETERMINED"}, -0.2, two_sided=True, other_lag="CONFIRMED")
    b = s50.reading({"verdict": "FALSIFIED", "n": 105, "rho": -0.2, "ci90": [-0.35, -0.05], "p_two": 0.04},
                    {"verdict": "CONFIRMED"}, -0.25, two_sided=True, other_lag="CONFIRMED")
    c = s50.reading(lead, {"verdict": "UNDETERMINED"}, -0.2, two_sided=False, other_lag="CONFIRMED")
    k = "The lag direction was stronger under the level control."
    return a["code"] == "R8" and k in a["sentence"] and k not in b["sentence"] and k not in c["sentence"], {}


def t_partly_seen_wording():
    """A test that met its CONFIRMED rule in a partly-seen run prints R1p or R3p ("met the pre-registered bar"),
    never R2 or R4 ("short of"); the label comes from Entry 0's PARTLY_SEEN_LABEL line when there is one."""
    lead = s50.apply_partly_seen({"verdict": "CONFIRMED", "labels": [], "n": 105, "rho": 0.21, "ci90": [0.05, 0.36],
                                  "p_two": 0.03})
    r = s50.reading(lead, {"verdict": "FALSIFIED", "labels": []}, 0.2, partly_seen=True)
    lag = s50.apply_partly_seen({"verdict": "CONFIRMED", "labels": []})
    r3 = s50.reading({"verdict": "FALSIFIED", "labels": [], "n": 105, "rho": -0.21, "ci90": [-0.36, -0.05],
                      "p_two": 0.03}, lag, -0.2, partly_seen=True, ps_label="Preview computed before the lock")
    with tempfile.TemporaryDirectory() as tmp:
        g = os.path.join(tmp, "DEV.md")
        with open(g, "w", encoding="utf-8") as fh:
            fh.write("PRIOR_LOOK_GRADE: b\nPARTLY_SEEN_RUN: approved by Pablo\nPARTLY_SEEN_LABEL: Preview computed before the lock\n")
        gr = s50.read_grade(g)
    ok = (r["code"] == "R1p" and "met the pre-registered bar" in r["sentence"] and "short of" not in r["sentence"]
          and r["sentence"].startswith("Partly seen (3 of 12 outcome weeks): ") and r3["code"] == "R3p"
          and r3["sentence"].startswith("Preview computed before the lock: ")
          and gr == ("b", True, "Preview computed before the lock"))
    return ok, {"codes": (r["code"], r3["code"]), "grade": gr}


def t_closure_record():
    """The scorer reads the closure record: the P_new hash must match, and every entry's status must be
    deposited, void or not made (deposited needs osf_path and sha256); an empty list is refused."""
    with tempfile.TemporaryDirectory() as tmp:
        os.makedirs(os.path.join(tmp, "osf/v50/registries"))
        os.makedirs(os.path.join(tmp, "osf/v50/anchor"))
        with open(os.path.join(tmp, s50.PNEW), "w", encoding="utf-8") as fh:
            fh.write("substrate,unit,P_new\nv0.19,A,50\n")
        h = s50.sha256(os.path.join(tmp, s50.PNEW))
        good = [{"name": "Coverage", "status": "deposited", "osf_path": "v43/prereg/x.md", "sha256": "ab"},
                {"name": "Grounding", "status": "void"}, {"name": "Sentiment", "status": "not made"}]
        cases = {"ok": (h, good), "hash": ("0" * 64, good), "status": (h, good + [{"name": "X", "status": "planned"}]),
                 "deposited_no_path": (h, [{"name": "Coverage", "status": "deposited"}]), "empty": (h, [])}
        got = {}
        for k, (hh, am) in cases.items():
            tc.dump_json({"pnew_file_sha256": hh, "amendments": am}, os.path.join(tmp, s50.CLOSURE))
            got[k] = s50.check_closure_record(tmp)[0]
        os.remove(os.path.join(tmp, s50.CLOSURE))
        got["absent"] = s50.check_closure_record(tmp)[0]
    ok = got == {"ok": True, "hash": False, "status": False, "deposited_no_path": False, "empty": False, "absent": False}
    return ok, got


TESTS = [t_lag_identity, t_readings_table, t_mirror_sentences, t_tie_rule, t_firewall, t_acquire_guards,
         t_scored_once_and_guards, t_end_to_end_lead_and_lag, t_choice14_both_answers, t_two_sided_clause,
         t_partly_seen_wording, t_closure_record]


def main():
    res, allok = {}, True
    for t in TESTS:
        try:
            ok, info = t()
        except Exception as e:  # a crash is a failure
            ok, info = False, {"error": f"{type(e).__name__}: {e}"}
        res[t.__name__] = {"pass": bool(ok), "info": info}
        allok &= bool(ok)
        print(("PASS " if ok else "FAIL ") + t.__name__ + " " + json.dumps(info, default=str)[:300], flush=True)
    print("ALL PASS" if allok else "SOME FAIL")
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
