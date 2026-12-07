#!/usr/bin/env python3
"""
v0.48 paper (Option B panel overlap) -- filler. Every number in the paper's results is a {{key}} in
v0_48_paper_template.md, resolved here from a recorded file (the locked, already-scored outputs and the recorded
acquisition and coding files, each SHA-256 checked) and logged with its file and key in
v0_48_paper_draft_provenance.json. Nothing is re-scored. The only arithmetic is formatting, counts and min/max of
recorded sidecar fields, the sum of recorded per-call costs, and sums of recorded R-level counts.
Design constants written literally in the template (thresholds, seeds' roles, probe counts, dates of t5) are the
locked pre-registration's; they are listed with their section under "literal_sources" in the provenance file.
Refuses another output hash and a template key with no value.
Usage: python3 papers/v0_48/fill_paper_v0_48.py
"""
import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
S = ROOT / "osf/v48"
HERE = Path(__file__).resolve().parent
FILES = {
    "verdicts": (S / "v48_verdicts.json", "95e5ecff9058eacff066ea8a622bccb6152e2c1cb6fd602cd3bb593e33ab8fff"),
    "table": (S / "v48_brand_table.csv", "4ea4ccdb9b727021b800327170974e0b50a34564f34f301737505eeca0812b85"),
    "run_summary": (S / "data/run_summary_v48.json", "16995818369fbd4203242bc73dc65df32ae2b12020830bf69aa290a1b8c6367b"),
    "coding": (S / "data/coding/coding_record_v48.json", "2e4d09adf6e5f759f8560fdfb2e88a79963d924f617d769f43b9dfd4b642b5b8"),
    "sidecar": (S / "data/v48_provenance.csv", "36435baebad9e75b2be07dd3eac2de80def2ca06a1582b3a6909f1166b6a7072"),
    "sidecar_coding": (S / "data/coding/v48_provenance_coding.csv",
                       "9be1090109f4fb33b1ff71597ddfadff74bb4b5a69010ec27b829e9abd15c84b"),
    "anchor_prereg": (S / "anchor/osf_anchor_v0_48.json", None),
    "anchor_scored": (S / "anchor/osf_scored_outputs_v0_48.json", None),
    "recompute": (S / "postlock/recompute_v48_independent.json", None),
    "prereg": (S / "prereg/PRE_REGISTRATION_v0_48.md", "ff2af204ec09530b7bbf3283c9ece0c154715350e0d20ae975387fc68ae350f0"),
    "coi": (HERE / "coi_source_SSRN_7685100_v0.41_declaration.txt",
            "49b617c66efa73df8b5e8a2fdacfe8791c1860abb9272663a10477bbfa68875c"),
}
SUBS = ["v0.19", "v0.20", "v0.21", "v0.22", "v0.23"]
HYP = {"p": "H_Overlap_Presence", "c": "C_Legacy_Continuity", "i": "H_Overlap_Index_Presence",
       "k": "H_Overlap_Consistency"}
VAL, PROV = {}, {}

f3 = lambda x: f"{x:.3f}".replace("-", "−")
f2 = lambda x: f"{x:.2f}".replace("-", "−")
f1 = lambda x: f"{x:.1f}"
p4 = lambda x: f"{x:.4f}"
pct = lambda x: f"{100 * x:.1f}"
usd2 = lambda x: f"{x:.2f}"
thou = lambda x: f"{x:,}"


def put(name, value, fmt, src, key):
    if name in VAL:
        sys.exit(f"ERROR: duplicate key {name}")
    VAL[name] = fmt(value) if fmt else str(value)
    PROV[name] = {"text": VAL[name], "value": value if isinstance(value, (int, float, str, bool)) else str(value),
                  "file": str(FILES[src][0].relative_to(ROOT)) if src in FILES else src, "key": key}


def leaf(doc, path):
    o = doc
    for k in path.split("/"):
        o = o[int(k)] if isinstance(o, list) else o[k]
    return o


def load():
    for k, (p, h) in FILES.items():
        if h and hashlib.sha256(p.read_bytes()).hexdigest() != h:
            sys.exit(f"ERROR: {p} is not the recorded file (SHA-256)")
    d = {k: json.loads(FILES[k][0].read_text(encoding="utf-8"))
         for k in ("verdicts", "run_summary", "coding", "anchor_prereg", "anchor_scored", "recompute")}
    for k in ("table", "sidecar", "sidecar_coding"):
        with open(FILES[k][0], newline="", encoding="utf-8") as fh:
            d[k] = list(csv.DictReader(fh))
    return d


def verdict_values(d):
    V = d["verdicts"]

    def v(name, path, fmt=None):
        put(name, leaf(V, path), fmt, "verdicts", path)

    for k, h in HYP.items():
        b = f"verdicts/{h}"
        v(f"{k}_n", f"{b}/n"); v(f"{k}_rho", f"{b}/rho", f3); v(f"{k}_p", f"{b}/p_perm", p4)
        v(f"{k}_lo", f"{b}/ci95_rho/0", f3); v(f"{k}_hi", f"{b}/ci95_rho/1", f3)
        v(f"{k}_unc", f"{b}/rho_uncentred_v041", f3); v(f"{k}_verdict", f"{b}/verdict"); v(f"{k}_seed", f"{b}/seed")
        for s in SUBS:
            t = s.replace(".", "")
            v(f"{k}_rho_{t}", f"{b}/per_substrate/{s}/rho", f3)
            if k == "k":
                v(f"{k}_n_{t}", f"{b}/per_substrate/{s}/n")
    v("p_delta", "verdicts/H_Overlap_Presence/delta", f3)
    v("p_dlo", "verdicts/H_Overlap_Presence/ci95_delta/0", f3); v("p_dhi", "verdicts/H_Overlap_Presence/ci95_delta/1", f3)
    v("c_delta", "verdicts/C_Legacy_Continuity/delta", f3)
    v("c_dlo", "verdicts/C_Legacy_Continuity/ci95_delta/0", f3); v("c_dhi", "verdicts/C_Legacy_Continuity/ci95_delta/1", f3)
    v("i_delta", "verdicts/H_Overlap_Index_Presence/delta", f2)
    v("i_dlo", "verdicts/H_Overlap_Index_Presence/ci95_delta/0", f2)
    v("i_dhi", "verdicts/H_Overlap_Index_Presence/ci95_delta/1", f2)
    v("k_delta", "verdicts/H_Overlap_Consistency/delta", f3)
    v("p_p3", "verdicts/H_Overlap_Consistency/p_perm", f3)
    v("n_perm", "draws/permutation", thou); v("n_boot", "draws/bootstrap", thou)
    v("seed_desc", "seeds/descriptives")
    v("g1", "gates/G1_probe_parity/now"); v("g1_acq", "gates/G1_probe_parity/at_acquisition")
    v("g2_files", "gates/G2_call_parity/files"); v("g3_brands", "gates/G3_t3_parity/brands_compared")
    v("g3_pi", "gates/G3_t3_parity/pi_hat_exact"); v("g3_phi_def", "gates/G3_t3_parity/phi_defined_brands")
    v("panel_label", "panel/label")
    v("served_sub", "manipulation_checks/MC_Served/models/gemini-2.5-flash/returned_ids",
      lambda x: next(iter(x)))
    v("served_sub_n", "manipulation_checks/MC_Served/models/gemini-2.5-flash/returned_ids/gemini-3.5-flash-lite")
    for m, t in (("claude-opus-4-5", "opus"), ("gpt-4o", "4o"), ("gpt-4o-mini", "mini"),
                 ("gemini-2.5-flash-lite", "lite")):
        v(f"served_{t}", f"manipulation_checks/MC_Served/models/{m}/expected")
        v(f"rec_{t}", f"descriptives/recognition_share_by_model/L5|{m}", pct)
    v("rec_flash", "descriptives/recognition_share_by_model/L5|gemini-2.5-flash", pct)
    for m, t in (("claude-fable-5-2", "fable"), ("gpt-6-astra", "astra"), ("gemini-4-argon", "argon")):
        v(f"rec_{t}", f"descriptives/recognition_share_by_model/N3|{m}", pct)
    v("answered", "manipulation_checks/MC_Complete/answered", thou)
    v("gap_days", "manipulation_checks/MC_Gap/days", f2)
    v("gap_t5", "manipulation_checks/MC_Gap/t5_S0_median_utc", lambda x: x[:16].replace("T", " "))
    v("gap_l5", "manipulation_checks/MC_Gap/L5_median_utc", lambda x: x[:16].replace("T", " "))
    v("usd_acq", "manipulation_checks/MC_Budget/acquisition_usd", usd2)
    v("usd_acq_x", "manipulation_checks/MC_Budget/acquisition_usd")
    v("usd_cod", "manipulation_checks/MC_Budget/coding_usd", usd2)
    v("usd_cod_x", "manipulation_checks/MC_Budget/coding_usd")
    v("usd_tot", "manipulation_checks/MC_Budget/total_usd", usd2)
    v("usd_tot_x", "manipulation_checks/MC_Budget/total_usd")
    v("judge_probe", "manipulation_checks/MC_Judge/requests/probe_sent")
    v("judge_rec", "manipulation_checks/MC_Judge/requests/recognition_sent")
    v("judge_elab", "manipulation_checks/MC_Judge/requests/elaboration_not_sent")
    v("r_err", "manipulation_checks/MC_Judge/r_err")
    T = "manipulation_checks/MC_Truncation/cells"
    for wave in ("L5", "t3"):
        for m, t in (("claude-opus-4-5", "opus"), ("gemini-2.5-flash-lite", "lite"), ("gemini-2.5-flash", "flash")):
            for q, qt in (("open (v0.23)", "open"), ("category", "cat"), ("category (v0.23)", "cat23")):
                v(f"tr_{wave}_{t}_{qt}", f"{T}/{wave}|{m}|{q}/truncated")
                v(f"trc_{wave}_{t}_{qt}", f"{T}/{wave}|{m}|{q}/calls")
    v("splice", "splice/outcome")
    v("watch", "splice/takes_brands_off_watch", lambda x: "yes" if x else "no")
    v("breaks", "splice/categories_with_series_break_label", lambda x: str(len(x)))
    C = "descriptives/per_category"
    for s in SUBS:
        t = s.replace(".", "")
        v(f"d_n_{t}", f"{C}/{s}/n"); v(f"d_spi_{t}", f"{C}/{s}/spearman_pi", f3)
        v(f"d_sP_{t}", f"{C}/{s}/spearman_P", f3); v(f"d_tau_{t}", f"{C}/{s}/kendall_tau_b_places", f3)
        v(f"d_w1_{t}", f"{C}/{s}/share_place_within_1", pct); v(f"d_j3_{t}", f"{C}/{s}/jaccard_top3", f2)
        v(f"d_j5_{t}", f"{C}/{s}/jaccard_top5", f2); v(f"d_mapc_{t}", f"{C}/{s}/mean_abs_place_change", f2)
        v(f"d_mov_{t}", f"{C}/{s}/brands_moving_3_or_more", lambda x: str(len(x)))
        v(f"d_dpi_{t}", f"{C}/{s}/delta_pi", f3)
        v(f"o_mapc_{t}", f"descriptives/old_series_L5/places_moved_overlap_vs_round3_L5/{s}/mean_abs_place_change", f2)
        v(f"o_mov_{t}", f"descriptives/old_series_L5/places_moved_overlap_vs_round3_L5/{s}/moved_3_or_more")
    v("d_tau_pool", f"{C}/pooled/kendall_tau_b_places", f3); v("d_w1_pool", f"{C}/pooled/share_place_within_1", pct)
    v("d_j3_pool", f"{C}/pooled/jaccard_top3_mean", f2); v("d_j5_pool", f"{C}/pooled/jaccard_top5_mean", f2)
    v("d_mapc_pool", f"{C}/pooled/mean_abs_place_change", f2)
    v("d_mov_v023_names", f"{C}/v0.23/brands_moving_3_or_more",
      lambda x: ", ".join(f"{b['brand']} ({b['place_L5']} to {b['place_N3']})" for b in x[:3]))
    v("hendricks", f"{C}/v0.23/brands_moving_3_or_more/7/brand")
    v("hendricks_l5", f"{C}/v0.23/brands_moving_3_or_more/7/place_L5")
    v("hendricks_n3", f"{C}/v0.23/brands_moving_3_or_more/7/place_N3")
    SE = "descriptives/sensitivities"
    for s, t in (("N3_run1_only", "r1"), ("S_COI", "coi"), ("S_Q", "sq"), ("L5_overlap_vs_published_L6_t3", "l6")):
        v(f"s_{t}_n", f"{SE}/{s}/n"); v(f"s_{t}_rho", f"{SE}/{s}/rho", f3)
        v(f"s_{t}_lo", f"{SE}/{s}/ci95_rho/0", f3); v(f"s_{t}_hi", f"{SE}/{s}/ci95_rho/1", f3)
        if t != "l6":
            v(f"s_{t}_label", f"{SE}/{s}/label_by_primary_rule")
    v("s_r1_v023", f"{SE}/N3_run1_only/per_substrate/v0.23/rho", f3)
    v("sq_curly", f"{SE}/S_Q/L5_phase_b_answers_with_curly_quotes")
    v("sq_cells", f"{SE}/S_Q/L5_cells_changed", lambda x: str(len(x)))
    v("sq_brand", f"{SE}/S_Q/L5_cells_changed/0/brand")
    DM = "descriptives/dropped_models/gemini-2.5-flash"
    v("dm_ans", f"{DM}/answered"); v("dm_mean_pi", f"{DM}/mean_pi", f3)
    v("dm_ret", f"{DM}/rho_pw_vs_retained_L5_overlap/rho", f3); v("dm_n3", f"{DM}/rho_pw_vs_N3_S0/rho", f3)
    v("dm_t3", f"{DM}/rho_pw_vs_own_t3/rho", f3)
    for r in ("round1_t1", "round2_t2", "round3_t3"):
        v(f"os_{r}", f"descriptives/old_series_L5/rounds/{r}/L6_parity_with_three_wave_table/passed",
          lambda x: "passed" if x else "FAILED")


def record_values(d):
    sc = d["sidecar"]
    put("calls", len(sc), thou, "sidecar", "rows")
    per = {}
    for r in sc:
        per[r["alias"]] = per.get(r["alias"], 0) + 1
    if len(set(per.values())) != 1:
        sys.exit("ERROR: unequal calls per alias")
    put("per_alias", min(per.values()), None, "sidecar", "rows per alias (all equal)")
    put("first_call", min(r["timestamp"] for r in sc), lambda x: x[11:19], "sidecar", "min timestamp")
    put("last_call", max(r["timestamp"] for r in sc), lambda x: x[11:19], "sidecar", "max timestamp")
    put("last_call_full", max(r["timestamp"] for r in sc), None, "sidecar", "max timestamp")
    put("calls_usd", round(sum(float(r["cost_usd"]) for r in sc), 8), None, "sidecar", "sum cost_usd")
    cc = d["sidecar_coding"]
    put("coding_rows", len(cc), None, "sidecar_coding", "rows")
    put("coding_first", min(r["timestamp"] for r in cc), lambda x: x[11:16], "sidecar_coding", "min timestamp")
    put("coding_last", max(r["timestamp"] for r in cc), lambda x: x[11:16], "sidecar_coding", "max timestamp")
    R = d["run_summary"]
    put("rs_spent", R["spent_usd"], None, "run_summary", "spent_usd")
    put("rs_blocked", R["blocked_calls"], None, "run_summary", "blocked_calls")
    put("rs_order", R["substrates_run"], lambda x: ", ".join("v0." + s[1:] for s in x), "run_summary", "substrates_run")
    co = d["coding"]
    lv = {}
    for m, c in co["r_levels_by_model"].items():
        for k, n in c.items():
            lv[k] = lv.get(k, 0) + n
    put("r3", lv.get("R3", 0), None, "coding", "r_levels_by_model (sum of R3 over models)")
    put("r2", lv.get("R2", 0), None, "coding", "r_levels_by_model (sum of R2 over models)")
    put("r2_lite", co["r_levels_by_model"]["gemini-2.5-flash-lite"]["R2"], None, "coding",
        "r_levels_by_model/gemini-2.5-flash-lite/R2")
    put("r2_mini", co["r_levels_by_model"]["gpt-4o-mini"]["R2"], None, "coding", "r_levels_by_model/gpt-4o-mini/R2")
    put("probe_model", co["probe_returned_model"], None, "coding", "probe_returned_model")
    put("elab_possible", co["plan"]["elaboration_requests_possible_not_sent"], None, "coding",
        "plan/elaboration_requests_possible_not_sent")
    A = d["anchor_prereg"]
    put("lock_commit", A["commit"], lambda x: x[:8], "anchor_prereg", "commit")
    put("lock_time", A["tagger_date"], lambda x: x[11:16], "anchor_prereg", "tagger_date (CT)")
    put("osf_prereg_utc", A["osf_deposit_record"]["time_utc"], lambda x: x[11:16], "anchor_prereg",
        "osf_deposit_record/time_utc")
    put("osf_prereg_files", A["osf_deposit_record"]["files"], None, "anchor_prereg", "osf_deposit_record/files")
    put("osf_other_files", len(A["locked_files"]) - A["osf_deposit_record"]["files"], None, "anchor_prereg",
        "locked_files (count) minus osf_deposit_record/files")
    put("prereg_sha8", A["locked_files"]["osf/v48/prereg/PRE_REGISTRATION_v0_48.md"]["sha256"], lambda x: x[:8],
        "anchor_prereg", "locked_files/osf/v48/prereg/PRE_REGISTRATION_v0_48.md/sha256")
    B = d["anchor_scored"]
    put("score_commit", B["commit"], lambda x: x[:8], "anchor_scored", "commit")
    put("osf_scored_n", len(B["files"]), None, "anchor_scored", "files (count)")
    put("osf_scored_time", B["files"][0]["osf_date_utc"], lambda x: x[:10] + " " + x[11:16], "anchor_scored",
        "files/0/osf_date_utc")
    git = lambda c: subprocess.run(["git", "-C", str(ROOT), "show", "-s", "--format=%aI", c], capture_output=True,
                                   text=True, check=True).stdout.strip()
    acq = "bed6b12baec8a3d23ce644624ba270d00d2e6a53"
    put("acq_commit", acq, lambda x: x[:8], "git", "tag v0.48-L5-acquisition-locked^{} (git ls-remote origin)")
    put("acq_time", git(acq), lambda x: x[11:16], "git", f"git show -s --format=%aI {acq[:8]} (CT)")
    put("score_time", git(B["commit"]), lambda x: x[11:16], "git", f"git show -s --format=%aI {B['commit'][:8]} (CT)")
    put("score_date", git(B["commit"]), lambda x: x[:10], "git", f"git show -s --format=%aI {B['commit'][:8]}")
    RC = d["recompute"]
    put("rc_n", len(RC["comparison"]), None, "recompute", "comparison (count)")
    put("rc_match", sum(c["match"] for c in RC["comparison"]), None, "recompute", "comparison (count of match)")
    put("rc_k_p_table", RC["robustness_table_order_draws"]["H_Overlap_Consistency"]["p_perm"], f3, "recompute",
        "robustness_table_order_draws/H_Overlap_Consistency/p_perm")
    put("rc_inputs", RC["layer_A_inputs_rebuilt_vs_table"]["pi_N3_S0"], None, "recompute",
        "layer_A_inputs_rebuilt_vs_table/pi_N3_S0")
    if not RC["all_match"]:
        sys.exit("ERROR: the independent recomputation does not match")


def coi_paragraph():
    """The v0.41 declaration text sent to SSRN on Dec 3 (SHA-256 checked), with the two study-specific changes
    v1.26's locked pre-registration made to it (its §COI note): the deposit clause names this study's own calls,
    and the 'Correction (December 3, 2026):' label before the agency screen is left out. Each change must apply once."""
    t = FILES["coi"][0].read_text(encoding="utf-8").strip()
    for old, new in (("the pre-registration was locked and deposited before any third-wave call",
                      "the pre-registration was locked and deposited before any legacy-round (L5) call"),
                     ("Correction (December 3, 2026): a screen", "A screen"),
                     # r1 (review S8d): the source record of the AKG to Denon substitution (CLAUDE.md canonical phrasing)
                     ("is a Samsung subsidiary. Correction (November 10, 2026)",
                      "is a Samsung subsidiary (v0.19 pre-registration §2.3 and Declaration; v0.19 DEVIATIONS Entry 1). "
                      "Correction (November 10, 2026)")):
        if t.count(old) != 1:
            sys.exit(f"ERROR: COI source: {old!r} occurs {t.count(old)} times")
        t = t.replace(old, new)
    return t.replace("$", r"\$")


LITERAL = {
    "0.70 / 0.50 / p < 0.05 (primary, Index Presence, continuity bands)": "prereg §4.2, §4.3, §4.4",
    "0.50 / 0.30 / n < 40 (Consistency bands)": "prereg §4.4",
    "0.30 (per-category series-break label)": "prereg §4.6",
    "142 probes; 88 + 24 + 24 + 6 per model; 5 x 142 = 710": "prereg header, §2.2",
    "128 of 142 (drop rule)": "prereg §5.3",
    "t5: 876 calls; 06:07:37Z to 08:36:23Z on Dec 3; $75.40": "prereg §2.1",
    "$2.41 central / $2.95 high estimate; $5 pause / $10 stop": "prereg header, §7",
    "lock: Thu Dec 3, 2026, Pablo's ok 9:09 am CT": "prereg §12",
    "t3 (v0.41) Nov 9; t4 (v0.42) from Nov 11; v0.42 H_Gen_Presence 0.8285 / 0.8274": "prereg §1",
    "Gemini 2.5 Flash at t3: 46 of 46 v0.23 open and 6 of 6 v0.23 category answers at the cap": "prereg §5.1",
    "J1: 216 of 216 binary agreement": "prereg §2.4",
    "106 brands in S-COI (112 minus 6)": "prereg §4.5; verdicts descriptives/sensitivities/S_COI/n",
    "seeds 480041, 480043, 480044, 480045": "prereg §4.1",
    "Index formula P = 100 (C_P/|P| + 2 pi_hat)/3": "prereg §4.4",
    "retirement and shutdown dates (Nov 30, 2026; Nov 23, 2026; Jan 22, 2027; Jan 14, 2027)": "prereg §1, §3.1",
    "Entry 3 window 20:00:01Z to 20:46:16Z; Entry 1 to 3 dates": "postlock/DEVIATIONS_continued_v48.md",
    "OSF deposit ends 15:24 UTC (anchor json on OSF 15:24:50Z; 16 files 15:22:19Z to 15:23:25Z); anchor commit c0b5db1a":
        "public OSF listing check, review R54 (review-v0-48-paper-r0-dec07.md); git show c0b5db1a",
    "Index decisions of 7 Dec 2026 (Presence-only splice; phi starts a new series on N3)":
        "osf/v48/postlock/INDEX_DECISION_2026-12-07.md (Pablo, Mon 7 Dec 2026, 2:44 pm CT, via the control chat)",
    "Watch definition (flag from the retirement of a panel model until the brand is measured again)":
        "AI Presence Index rules v1.0 draft, docs/sp/01-index-rules-v1.0.md (worktree sp-drafts-v1)",
    "Index go-live date left to the author after scoring": "prereg §9 Timeline",
}


def main():
    d = load()
    verdict_values(d)
    record_values(d)
    put("COI", coi_paragraph(), None, "coi", "v0.41 SSRN declaration text, three study-specific changes (two as in v1.26 §COI; the v0.19 source record added at r1)")
    tpl = (HERE / "v0_48_paper_template.md").read_text(encoding="utf-8")
    keys = re.findall(r"\{\{(\w+)\}\}", tpl)
    missing = sorted(set(keys) - set(VAL))
    if missing:
        sys.exit(f"ERROR: template keys with no value: {missing}")
    out = re.sub(r"\{\{(\w+)\}\}", lambda m: VAL[m.group(1)], tpl)
    (HERE / "v0_48_paper_draft.md").write_text(out, encoding="utf-8")
    used = sorted(set(keys))
    prov = {"synthetic": False, "template": "papers/v0_48/v0_48_paper_template.md",
            "files_sha256": {k: hashlib.sha256(p.read_bytes()).hexdigest() for k, (p, _) in FILES.items()},
            "values": {k: PROV[k] for k in used}, "literal_sources": LITERAL}
    (HERE / "v0_48_paper_draft_provenance.json").write_text(json.dumps(prov, indent=1, ensure_ascii=False) + "\n")
    print(f"filled {len(keys)} placeholders ({len(used)} distinct values); unused values: {len(set(VAL) - set(used))}")


if __name__ == "__main__":
    main()
