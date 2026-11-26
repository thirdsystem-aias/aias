#!/usr/bin/env python3
"""
sources_aias4.py -- every number or locked word that the AIAS 4.0 drafts print TODAY, with the file and the commit
it is copied from (git show COMMIT:PATH). Nothing here is typed by hand. It extends the AIAS 3.0 pre-build's
sources (papers/aias_3_0/sources_aias3.py, 77 keys, unchanged and imported) with the records of the part in line
for AIAS 4.0 (Grounding: v1.13 Paper A, the v1.22 Paper B pre-registration) and of the candidate part if Grounding
does not pass, under a release pre-registration of its own (Sentiment: v1.20 result, v1.21 redesign lock), plus the
AIAS 6.0 Preview's locked rules. r3.data_lock reads AIAS 3.0 r0's own target (Sat 2026-12-12); the control chat of
Thu 2026-11-26, 7:13 am moves 3.0's data lock to right after the Preview's (pre-registration r0b §11.5).

DRAFT_COMMITS lists commits that are drafts, not locks (today: v1.22 r2, which locks as r3 at tag v1.22-prereg-r1,
and the AIAS 3.0 release pre-registration r0). A final build refuses any key read from a draft commit
(build_aias4.py); re-point the key to the locked commit first (STILL_NEEDS_aias_4_0.md).

  python3 papers/aias_4_0/sources_aias4.py            # prints every key, its value and its source
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "papers" / "aias_3_0"))
import sources_aias3 as S3  # noqa: E402

C = dict(S3.C)
C.update({
    "v113_c2": "07d0e6cae0d5eec570f1cecff376f686fbacd52e",     # v1.13 Stage C2 (once), gate stays MARGINAL
    "v113_paper": "32b85a596f7365c169dcf69d1c37f97653f48daa",  # v1.13 Paper A, published 2026-11-22
    "v122_r2": "d17dc92f268ba96eb90018b9ed64a8bd66e1662c",     # v1.22 pre-registration DRAFT r2 (not locked)
    "v120_scored": "d8efc4eb3456d665c735ab4fa28bede26f604612", # v1.20 scoring (once): Sentiment Paper A result
    "v121_lock": "2b39fc558597f179f85c3bdf1cb8457d0876e004",   # tag v1.21-prereg-r1 (locked 2026-11-24)
    "preview_prereg": "598990b8a5d761c9ee13c2dd7f00ca8cfb91c673",  # tag aias-6-0-preview-prereg-r1
    "aias3_prereg_r0": "1072cdc28881b27623b65c8fcaa5b4151a6cd95f",  # AIAS 3.0 release pre-registration r0 (draft)
})
DRAFT_COMMITS = {C["v122_r2"]: "v1.22 r2 draft: re-point to tag v1.22-prereg-r1 after its lock",
                 C["aias3_prereg_r0"]: "AIAS 3.0 r0 draft: re-point to tag aias-3-0-prereg-r1 after its lock"}

V113 = "osf/methodology/v1_13/v1_13_verdicts.json"
P113 = "papers/v1_13/v1_13_paper_draft.md"
PR122 = "osf/methodology/v1_22/prereg/PRE_REGISTRATION_v1_22_DRAFT_r2.md"
V120 = "osf/methodology/v1_20/outputs/v1_20_verdicts.json"
PR121 = "osf/methodology/v1_21/prereg/PRE_REGISTRATION_v1_21.md"
PRPV = "osf/aias_6_0_preview/prereg/PRE_REGISTRATION_aias_6_0_preview.md"
PR3 = "osf/aias_3_0/prereg/PRE_REGISTRATION_aias_3_0.md"


def _j(commit, path, jpath, fmt):
    return {"kind": "json", "commit": C[commit], "path": path, "jpath": jpath, "fmt": fmt}


def _t(commit, path, regex, fmt="word"):
    return {"kind": "text", "commit": C[commit], "path": path, "regex": regex, "fmt": fmt}


H1 = ["legs", "H1_Sep_Presence"]
H2 = ["legs", "H2_Sep_Consistency"]
COV = ["stage_C2", "coverage"]
NEW = {
    # ---- Grounding Paper A (v1.13): the verdict file as re-issued at Stage C2 (2026-11-22 18:09 UTC)
    "g.gate": _j("v113_c2", V113, ["gate", "verdict"], "word"),
    "g.h1.v": _j("v113_c2", V113, ["verdicts", "H1_Sep_Presence"], "word"),
    "g.h1.rho_a": _j("v113_c2", V113, H1 + [0, "rho_w"], "r3m"),
    "g.h1.rho_b": _j("v113_c2", V113, H1 + [1, "rho_w"], "r3m"),
    "g.h1.n": _j("v113_c2", V113, H1 + [0, "n"], "i0"),
    "g.h2.v": _j("v113_c2", V113, ["verdicts", "H2_Sep_Consistency"], "word"),
    "g.h2.rho_a": _j("v113_c2", V113, H2 + [0, "rho_w"], "r3m"),
    "g.h2.rho_b": _j("v113_c2", V113, H2 + [1, "rho_w"], "r3m"),
    "g.h3.v": _j("v113_c2", V113, ["verdicts", "H3_Run_Reliability"], "word"),
    "g.h3.n1": _j("v113_c2", V113, ["H3", "pairs", 0, "n"], "i0"),
    "g.h3.n2": _j("v113_c2", V113, ["H3", "pairs", 1, "n"], "i0"),
    "g.h3.n3": _j("v113_c2", V113, ["H3", "pairs", 2, "n"], "i0"),
    "g.h4.rho": _j("v113_c2", V113, ["legs", "H4_Sep_Ranking", 0, "rho_w"], "r3m"),
    "g.h6.v": _j("v113_c2", V113, COV + ["H6_Sep_Coverage"], "word"),
    "g.h6.rho": _j("v113_c2", V113, COV + ["leg", "rho_w"], "r3m"),
    "g.h6.n": _j("v113_c2", V113, COV + ["leg", "n"], "i0"),
    "g.h7.v": _j("v113_c2", V113, ["stage_C2", "H7_Struct_Gap"], "word"),
    "g.h7.n": _j("v113_c2", V113, ["stage_C2", "leg", "n"], "i0"),
    "g.mq2.gemini": _j("v113_c2", V113, ["MQ", "MQ2", "gemini-4-argon", "share"], "r3"),
    "g.mq3.share": _j("v113_c2", V113, ["MQ", "MQ3", "share"], "r3"),
    "g.title": _t("v113_paper", P113, r'\A---\ntitle: "(Grounding: What Search-On AI Answers about Brands Retrieve)"',
                  "word"),
    "g.floor": _t("v113_paper", P113, r"\\text\{rated iff \} g_b \\geq (6) \\text", "word"),
    # ---- Grounding Paper B (v1.22): DRAFT r2 (locks today as r3 at tag v1.22-prereg-r1; re-point at the lock)
    "gb.t5_first_call": _t("v122_r2", PR122, r"t₅'s first call is not before (Thu 2026-12-03 06:00 UTC), v0\.45",
                           "word"),
    "gb.seed_hb2": _t("v122_r2", PR122, r"\(t₅ values shuffled within category\), 10,000 draws, seed (450046);",
                      "word"),
    # ---- Sentiment: the result that triggered the redesign (v1.20) and the locked redesign (v1.21)
    "s.v120.h2.v": _j("v120_scored", V120, ["VERDICTS", "H2"], "word"),
    "s.v120.h2.t1": _j("v120_scored", V120, ["H2_Sep_Presence", "per_wave", "t1", "rho"], "r3"),
    "s.v120.h2.t2": _j("v120_scored", V120, ["H2_Sep_Presence", "per_wave", "t2", "rho"], "r3"),
    "s.v120.h2.t3": _j("v120_scored", V120, ["H2_Sep_Presence", "per_wave", "t3", "rho"], "r3"),
    "s.v121.locked": _t("v121_lock", PR121, r"Status: LOCKED, (Tue 2026-11-24), 10:00 pm CT", "word"),
    "s.v121.judge_from": _t("v121_lock", PR121, r"from (Mon 2026-12-07 06:00 UTC), after v0\.45's hard end", "word"),
    "s.v121.measure": _t("v121_lock", PR121, r"\| PHASE_TITLE \| Sentiment redesign: (co-mention tone) \(TONE\)",
                         "word"),
    # ---- AIAS 6.0 Preview (locked 2026-11-11): its rule for Grounding and its I-test precision
    "pv.g_rule": _t("preview_prereg", PRPV, r"\*\*Grounding\.\*\* (v1\.13's GATE as last issued before the data "
                                            r"lock)", "word"),
    "pv.i.conf40": _t("preview_prereg", PRPV, r"CONFIRMED with probability (0\.821) \(n = 40\)", "word"),
    "pv.i.conf55": _t("preview_prereg", PRPV, r"CONFIRMED with probability 0\.821 \(n = 40\) and (0\.903) \(n = 55\)",
                      "word"),
    # ---- AIAS 3.0 release pre-registration r0 (DRAFT; re-point to tag aias-3-0-prereg-r1 at its lock)
    "r3.u3_expected": _t("aias3_prereg_r0", PR3, r"expected n = (47) \(`v112_verdicts\.json`", "word"),
    "r3.data_lock": _t("aias3_prereg_r0", PR3, r"\(tag `aias-3-0-data-locked`; target (Sat 2026-12-12)\)", "word"),
}

LOCKED = dict(S3.LOCKED)
_clash = set(LOCKED) & set(NEW)
if _clash:
    raise RuntimeError(f"key clash with sources_aias3: {_clash}")
LOCKED.update(NEW)
FMT = S3.FMT
SourceError = S3.SourceError
blob = S3.blob
blob_id = S3.blob_id


def raw(key):
    if key not in LOCKED:
        raise SourceError(f"unmapped locked token {{{{L:{key}}}}}")
    s = LOCKED[key]
    text = blob(s["commit"], s["path"])
    if s["kind"] == "json":
        o = json.loads(text)
        for p in s["jpath"]:
            o = o[p]
        if o is None:
            raise SourceError(f"{key}: null at {s['path']} {s['jpath']}")
        return o
    hits = re.findall(s["regex"], text)
    if len(hits) != 1:
        raise SourceError(f"{key}: regex matched {len(hits)} times in {s['commit'][:7]}:{s['path']}")
    return hits[0]


def resolve(key):
    r = raw(key)
    return FMT[LOCKED[key]["fmt"]](r)


def is_draft(key):
    return LOCKED[key]["commit"] in DRAFT_COMMITS


def provenance(key):
    value = resolve(key)
    s = LOCKED[key]
    where = s["jpath"] if s["kind"] == "json" else s["regex"]
    return {"key": key, "value": value, "commit": s["commit"], "path": s["path"],
            "blob": blob_id(s["commit"], s["path"]), "where": where,
            "draft_source": DRAFT_COMMITS.get(s["commit"])}


if __name__ == "__main__":
    for k in LOCKED:
        p = provenance(k)
        flag = "  [DRAFT SOURCE]" if p["draft_source"] else ""
        print(f"{k}\t{p['value']}\t{p['commit'][:7]}:{p['path']}{flag}")
    print(f"\n{len(LOCKED)} locked keys ({len(NEW)} new, {len(S3.LOCKED)} from sources_aias3)")
    sys.exit(0)
