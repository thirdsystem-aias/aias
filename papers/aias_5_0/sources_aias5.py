#!/usr/bin/env python3
"""
sources_aias5.py -- every number or locked word that the AIAS 5.0 drafts print TODAY, with the locked file and the
commit it is copied from. DRAFT, pre-data (branch aias-5.0-draft, Thu Nov 26, 2026). Nothing public.

AIAS 5.0 is the final validated release (Pablo, Thu Nov 12, 2026, 6:57 am, "as you suggest": AIAS 3.0 = the next
part that passes its gate, 4.0 = the second, 5.0 = the third and the final validated release, not 6.0; roadmap,
FAST TRACK note). Its own inputs do not exist yet (t6, v0.43 Stage 2, the part that passes third, the five-score
calibration). Only values that exist today in a locked or published record are here; everything else is a
{{P:KEY}} placeholder mapped in tokens_aias5.py.

Rules as for AIAS 3.0 (papers/aias_3_0/sources_aias3.py @ 6f27101): nothing typed by hand; a "json" source names a
JSON path, a "text" source a regular expression that must match the locked text exactly once (its first group is
the value; matched with re.S); every value is read with `git show COMMIT:PATH`.

  python3 papers/aias_5_0/sources_aias5.py            # prints every key, its value and its source
"""
import json
import re
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

# Commits of the locked or published records the 5.0 drafts copy from.
C = {
    "v112_scored": "949be61e01dfad9773e43b0855dc33e9de3cc852",   # v1.12 scoring (once): Coverage Paper A PASS
    "v112_paper": "86b929aab60a6a7faaf9e6d24005e59507e1cde3",    # v1.12 paper, Cheil revision (published)
    "v119_scored": "6e8f1570de0967749a7ab2e8e0a4e968c9a18c06",   # v1.19 confirmatory run (once)
    "aias2_paper": "a425191a10ad1dbf08d877e497abc12e7368752e",   # tag aias-2-0-paper-locked-r3
    "v042_prereg": "58d1891bf2fa65b2a0f2f1e2adfcffc93fd56e0f",   # tag v0.42-prereg-r1 (t4; defines the t5/t6 series)
    "v042_scored": "31c64c64656b7b0393eca49e5d10384744475dd9",   # v0.42 scoring (once)
    "v045_prereg": "f827d9d7eff6f756c3a10bfae886d9d624d2f958",   # v0.45 (t5) pre-registration text at its lock commit
    "v045_sq": "47f174810946401862b02de3ebe8f6f1f7c8d3e6",       # v0.45 DEVIATIONS Entry 2 + S-Q sensitivity
    "v045_j1": "f754bffe0e80b4724b99292cbfdc8e65cc2dcfd5",       # v0.45 J1 judge parity (successor v0.23 judge)
    "v043_prereg": "8c96d9cf8ead60105589269db69df398a2b8c329",   # tag v0.43-prereg-r1
    "v043_stage1": "3ed9e1dd8441e656867ec2f06e0142ef2a7131fe",   # v0.43 Stage 1 scoring run (once)
    "v113_c2": "77b29a25d1c5d65836b7207c210310cc2b96fef9",       # v1.13 Grounding Paper A, Stage C2 + audit pass 2
    "v120_out": "6efbd330b2bfefcf2891d8437d83aebebdb3a164",      # v1.20 Sentiment Paper A outputs (sentiment-successor)
    "v121_lock": "75c56b9",                                      # v1.21 anchor record (tag v1.21-prereg-r1)
    "v122_r2": "d17dc92f268ba96eb90018b9ed64a8bd66e1662c",       # v1.22 Grounding Paper B pre-registration DRAFT r2
}
V112 = "osf/methodology/v1_12/v112_verdicts.json"
P112 = "papers/v1_12/v1_12_ssrn_paper_draft.md"
V119 = "osf/methodology/v1_19/outputs/v119_verdicts.json"
A2 = "osf/aias_2_0/aias_2_0_synthesis_data.json"
PR42 = "osf/v42/prereg/PRE_REGISTRATION_v0_42.md"
V42 = "osf/v42/v42_verdicts.json"
V42SQ = "osf/v45/sensitivity/t4_SQ/v42_verdicts_SQ.json"
PR45 = "osf/v45/prereg/PRE_REGISTRATION_v0_45.md"
J1 = "osf/v45/data/judge_parity_J1_v0_45.json"
PR43 = "osf/v43/prereg/PRE_REGISTRATION_v0_43.md"
V43 = "osf/v43/v43_stage1_verdicts.json"
V113 = "osf/methodology/v1_13/v1_13_verdicts.json"
V120 = "osf/methodology/v1_20/outputs/v1_20_verdicts.json"
PR121 = "osf/methodology/v1_21/prereg/PRE_REGISTRATION_v1_21.md"
PR122 = "osf/methodology/v1_22/prereg/PRE_REGISTRATION_v1_22_DRAFT_r2.md"


def _j(commit, path, jpath, fmt):
    return {"kind": "json", "commit": commit, "path": path, "jpath": jpath, "fmt": fmt}


def _t(commit, path, regex, fmt="word"):
    return {"kind": "text", "commit": commit, "path": path, "regex": regex, "fmt": fmt}


L = "legs"
LOCKED = {
    # ---- Coverage (AIAS 3.0's part): Paper A gate and Paper B reliability
    "cov.verdict": _j("v112_scored", V112, ["paper_A_verdict", "verdict"], "word"),
    "cov.h1.rho": _j("v112_scored", V112, [L, "H1_Sep_Presence", "rho_w"], "r3m"),
    "cov.h2.rho": _j("v112_scored", V112, [L, "H2_Sep_Consistency", "rho_w"], "r3m"),
    "cov.rated": _t("v112_paper", P112, r"; (51) brands met its rating floor", "word"),
    "cov.units": _t("v112_paper", P112, r"over five categories and (112) brands;", "word"),
    "cov.splitrel": _j("v119_scored", V119, ["H32_SetSampling", "rel_median"], "r3"),
    "cov.band.conf": _t("v112_paper", P112, r"CONFIRMED if \$\|\\rho_w\| \\leq (0\.30)\$", "word"),
    # the Declarations' conflict-of-interest paragraph, verbatim from the published v1.12 revision
    "coi.v112": _t("v112_paper", P112, r"## Conflict of interest \{-\}\n\n(.+?)\n\n## Funding", "word"),
    # ---- Grounding Paper A (v1.13): gate after Stage C2 and audit pass 2
    "gr.gate": _j("v113_c2", V113, ["gate", "verdict"], "word"),
    "gr.cov.rho": _j("v113_c2", V113, ["stage_C2", "coverage", "leg", "rho_w"], "r3m"),
    "gr.cov.n": _j("v113_c2", V113, ["stage_C2", "coverage", "leg", "n"], "i0"),
    # ---- Sentiment Paper A (v1.20): the gate leg that failed; the redesign's locked confirmatory wave (v1.21)
    "se.h2.v": _j("v120_out", V120, ["H2_Sep_Presence", "verdict"], "word"),
    "se.h1.v": _j("v120_out", V120, ["H1_Judge_Agreement", "verdict"], "word"),
    "se.redesign.data": _t("v121_lock", PR121, r"\| Confirmatory data \| (t5) = v0\.45", "word"),
    # ---- AIAS 2.0 (published release precedent: no composite passed)
    "z.class": _j("aias2_paper", A2, ["stage2", "class", "class"], "word"),
    "z.nocomp.rho": _j("aias2_paper", A2, ["stage2", "v19_verdicts", "H_NoComposite_t3", "rho_A_P"], "r3"),
    "z.nocomp.k2": _j("aias2_paper", A2, ["stage2", "v19_verdicts", "H_NoComposite_t3", "k2_line"], "r2"),
    # ---- t4 (v0.42): the series rule t6 follows, and the generation bridge
    "t4.series_budget": _t("v042_prereg", PR42, r"each under its own pre-registration and its own \$(100) budget", "word"),
    "t6.target": _t("v042_prereg", PR42, r"t₆ \(target (2027-02-12)\) re-ask the same probes", "word"),
    "g.p.rho": _j("v042_scored", V42, ["verdicts", "H_Gen_Presence", "rho"], "r3"),
    "g.p.rho_corr": _j("v045_sq", V42SQ, ["verdicts", "H_Gen_Presence", "rho"], "r3"),
    "g.p.n": _j("v042_scored", V42, ["verdicts", "H_Gen_Presence", "n"], "i0"),
    # ---- t5 (v0.45): design, window, budget, stability bars (t6 repeats them)
    "t5.window": _t("v045_prereg", PR45, r"first call not before Thu (2026-12-03) 06:00 UTC", "word"),
    "t5.calls": _t("v045_prereg", PR45, r"3 × \(90 \+ 112 \+ 90\) = (876) calls", "word"),
    "t5.central": _t("v045_prereg", PR45, r"re-priced at t₅'s prices: \$(70\.40) central and \$149\.55 conservative", "word"),
    "t5.high": _t("v045_prereg", PR45, r"re-priced at t₅'s prices: \$70\.40 central and \$(149\.55) conservative", "word"),
    "t5.bar.conf": _t("v045_prereg", PR45, r"CONFIRMED if ρ_stab ≥ (0\.70) and p < 0\.05", "word"),
    "t5.bar.fals": _t("v045_prereg", PR45, r"FALSIFIED if ρ_stab < (0\.50) · PARTIAL", "word"),
    "t5.no_cov": _t("v045_prereg", PR45, r"It adds (no Coverage block) \(the Coverage re-ask does not fit", "word"),
    "t5.probe_sha": _t("v045_prereg", PR45, r"Both files have SHA-256 `([0-9a-f]{64})`", "word"),
    # ---- J1: the successor v0.23 recognition judge that t6 inherits (v0.45 §6)
    "j1.judge": _j("v045_j1", J1, ["judge"], "word"),
    "j1.n": _j("v045_j1", J1, ["verdict", "n_all"], "i0"),
    "j1.share": _j("v045_j1", J1, ["verdict", "binary_share_all"], "r3"),
    # ---- predictive validity (v0.43): Stage 1 verdicts, Stage 2 windows and pulls, monthly snapshots
    "pv.s1.presence": _j("v043_stage1", V43, ["tests", "H_Pred_Presence", "verdict"], "word"),
    "pv.s1.consistency": _j("v043_stage1", V43, ["tests", "H_Pred_Consistency", "verdict"], "word"),
    "pv.s2.first_pull": _t("v043_prereg", PR43, r"the first no earlier than Wednesday (2027-03-10)", "word"),
    "pv.s2.window_end": _t("v043_prereg", PR43, r"Y = the change from W\(2026-11-07\) to W\((2027-03-06)\)", "word"),
    "pv.snap.first": _t("v043_prereg", PR43, r"On the first day of each month from (2026-12-01) to 2027-05-01", "word"),
    # ---- Grounding Paper B (v1.22, DRAFT r2): the t6 legs of #45 it pre-registers (its Stage 2)
    "gb.t6leg": _t("v122_r2", PR122, r"pre-registration\): (HB45_t5t6)\*\* ρ_pw", "word"),
}

FMT = {
    "word": lambda x: str(x),
    "i0": lambda x: f"{int(x):,}",
    "r2": lambda x: f"{float(x):.2f}",
    "r3": lambda x: f"{float(x):.3f}",
    "r3m": lambda x: f"{float(x):.3f}".replace("-", "−"),
}


class SourceError(KeyError):
    pass


@lru_cache(maxsize=None)
def full(commit):
    r = subprocess.run(["git", "-C", str(ROOT), "rev-parse", f"{commit}^{{commit}}"], capture_output=True, text=True)
    if r.returncode != 0:
        raise SourceError(f"commit {commit} not found")
    return r.stdout.strip()


@lru_cache(maxsize=None)
def blob(commit, path):
    r = subprocess.run(["git", "-C", str(ROOT), "show", f"{commit}:{path}"], capture_output=True, text=True)
    if r.returncode != 0:
        raise SourceError(f"{commit[:7]}:{path} not readable: {r.stderr.strip()}")
    return r.stdout


@lru_cache(maxsize=None)
def blob_id(commit, path):
    r = subprocess.run(["git", "-C", str(ROOT), "rev-parse", f"{commit}:{path}"], capture_output=True, text=True,
                       check=True)
    return r.stdout.strip()


def raw(key):
    if key not in LOCKED:
        raise SourceError(f"unmapped locked token {{{{L:{key}}}}}")
    s = LOCKED[key]
    text = blob(C[s["commit"]], s["path"])
    if s["kind"] == "json":
        o = json.loads(text)
        for p in s["jpath"]:
            o = o[p]
        if o is None:
            raise SourceError(f"{key}: null at {s['path']} {s['jpath']}")
        return o
    hits = re.findall(s["regex"], text, re.S)
    if len(hits) != 1:
        raise SourceError(f"{key}: regex matched {len(hits)} times in {s['commit']}:{s['path']}")
    return hits[0]


def resolve(key):
    return FMT[LOCKED[key]["fmt"]](raw(key)) if key in LOCKED else raw(key)


def provenance(key):
    value = resolve(key)
    s = LOCKED[key]
    where = s["jpath"] if s["kind"] == "json" else s["regex"]
    c = C[s["commit"]]
    return {"key": key, "value": value, "commit": full(c), "path": s["path"], "blob": blob_id(c, s["path"]),
            "where": where}


if __name__ == "__main__":
    for k in LOCKED:
        p = provenance(k)
        v = p["value"] if len(p["value"]) < 70 else p["value"][:67] + "..."
        print(f"{k}\t{v}\t{p['commit'][:7]}:{p['path']}")
    print(f"\n{len(LOCKED)} locked keys")
    sys.exit(0)
