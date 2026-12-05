#!/usr/bin/env python3
"""v1.28 (#35 Coverage identity-load follow-up): build the situation (CEP) probe files from the table below and run the
pre-lock checks that need no model. No network, no model call. Draft r1, lane C3b; r2, lane C8, Thu 2026-12-03.

    python3 osf/methodology/v1_28/prereg/build_probes_v1_28.py

Writes, next to this script: probes_v1_28.jsonl (120 probes, Paper A's record layout), probes_v1_28.md (exact wording)
and mc_prelock_v1_28.json (MC_BrandFree with v0.44's own matcher, the lexical R5/R6 screen, R2 balance, R3 lengths).

Inputs read by git blob at tag v0.44-prereg-r1 (pinned SHA-256 below; the branch base holds no osf/v44): v0.44's coder
code_v0_44.py (its normalize() and compile_unit(), i.e. v0.44's whole-word alias matcher with its case rules) and the
eight registries plus industries_v0_44.csv. Rules R1 to R12: section 4.2 of the pre-registration (r1).
"""
import csv
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
TAG = "v0.44-prereg-r1"
PINS = {  # path at TAG -> SHA-256 (v0.44's locked files; identical at 306af42)
    "osf/v44/scripts/code_v0_44.py": "ffe8ca7afa2cc675ce4a75253beb82bd723ff0e285319099bb7af18302e65126",
    "osf/v44/registries/industries_v0_44.csv": "f2984bc3665d79f270b47cd18d3e0fe66d10e9c5ee92963a2056ba0b83865060",
    "osf/v44/registries/ins_car_insurance.csv": "8ec67b1ac67248ca9e393ec648b4f827fd0d66b79c25d89473a06e9f787682ef",
    "osf/v44/registries/hot_hotel_chains.csv": "db58a711d8cb6b5949af7cc31bac7266cab369204db18516a4acf87218f95f16",
    "osf/v44/registries/gro_grocery_chains.csv": "377544a5d6bcd813d7744edb12d1e15ee52f059df26bf55b4629f0921487b78a",
    "osf/v44/registries/qsr_fast_food_chains.csv": "63e79ab6fa41e4e80a7f5f1d945df42faafc963f09d1d7405ecd5a4a789021d2",
    "osf/v44/registries/apr_clothing_department_stores.csv": "b19f81fe0890ecf67333bf8dc681c6b17b64c4277b1cdb281a0e0518143ea743",
    "osf/v44/registries/pha_pharmacies.csv": "1650ecdba3127318cb2716eddef60f014951407bbe9016c728c0b18633b5b2e3",
    "osf/v44/registries/cvf_convenience_fuel.csv": "88db9634db31705713266a094aaa4423da9686c284489c3d1d3c3e1b45a21279",
    "osf/v44/registries/fas_fashion_luxury.csv": "d2c15ba30f33785564367d49ee08164a71b572d3ec0e24c45c47eb02543b1b69",
}
# Industry code, probe prefix, category noun (v0.44's phase_b_noun, industries_v0_44.csv; rule R7).
INDUSTRIES = [("INS", "IN", "car insurance companies"), ("HOT", "HO", "hotel chains"),
              ("GRO", "GR", "grocery store chains"), ("QSR", "QS", "fast-food chains"),
              ("APR", "AP", "clothing and department store chains"), ("PHA", "PH", "pharmacies"),
              ("CVF", "CV", "convenience store and gas station chains"), ("FAS", "FA", "luxury fashion brands")]
QUESTION = "Which {noun} in the US would you suggest? Name several."          # D4 (two departures from Paper A)
W_ORDER = ["WHY", "WHEN", "WHERE", "WHILE", "WHOM", "WHAT", "FEEL"]
W_LABEL = {"WHY": "why", "WHEN": "when", "WHERE": "where", "WHILE": "while", "WHOM": "with whom", "WHAT": "with what",
           "FEEL": "how feeling"}
CEPS = {
 "INS": {"WHY": ["I want coverage that pays for my car repairs no matter who caused the accident.",
                 "My premium went up sharply at renewal and I want to pay less."],
         "WHEN": ["I'm moving to a different state next month and need new coverage.",
                  "My current policy ends next week and I need new coverage quickly."],   # r2 redraft (R34 N3)
         "WHERE": ["I live in a busy city where parked cars often get dented or broken into.",
                   "I live on a farm and drive mostly on gravel country roads."],
         "WHILE": ["I drive for a ride-share app on weekends while keeping my day job.",
                   "I drive between client meetings all day as part of my sales job."],
         "WHOM": ["My spouse and I want to put both of our cars on one policy.",
                  "I'm adding my elderly father, who still drives, to my coverage."],
         "WHAT": ["I want to bundle my car coverage with my homeowners policy.",
                  "I want a phone app to file claims and track my driving."],
         "FEEL": ["I felt let down by how my last claim was handled.",
                  "I'm nervous about money and want predictable monthly payments."]},
 "HOT": {"WHY": ["I travel for work every week and want a predictable, hassle-free stay.",   # r2 redraft (R34 N4)
                 "I need a clean, safe place to sleep without spending much."],
         "WHEN": ["I'm booking a last-minute room for tonight after my flight was canceled.",
                  "We're planning a long weekend away for our anniversary this fall."],
         "WHERE": ["I need a room near the airport for an early morning departure.",
                   "I'm visiting a small town off the interstate with few places to stay."],
         "WHILE": ["I need to work from my room during the day while attending a conference.",
                   "We're driving across the country and stopping each night along the way."],
         "WHOM": ["I'm traveling with two young kids who need space to play.",
                  "I'm bringing my dog on a road trip and need a pet-friendly place."],
         "WHAT": ["I need free parking for my car and breakfast included.",
                  "I'm bringing a lot of luggage and ski equipment for a winter trip."],
         "FEEL": ["I'm exhausted after a long trip and just want a comfortable bed.",
                  "I want to feel pampered and relaxed after a hard few months."]},
 "GRO": {"WHY": ["I want to cut my weekly food bill as much as I can.",
                 "I've started eating healthier and want lots of fresh produce."],
         "WHEN": ["I do one big shopping trip every Sunday for the whole week.",
                  "I'm hosting Thanksgiving dinner this year for the first time."],
         "WHERE": ["I live in a rural area and the nearest store is a long drive away.",
                   "I just moved into a downtown apartment and don't have a car."],
         "WHILE": ["I do my grocery shopping while waiting for a prescription to be filled.",
                   "I'd like to order groceries online while at work and pick them up later."],
         "WHOM": ["I'm feeding a family of six with two teenage boys.",
                  "I shop for my elderly neighbor as well as for myself."],
         "WHAT": ["I want a store with a good bakery and a deli counter.",
                  "I want to use digital coupons on my phone when I shop."],
         "FEEL": ["Crowded stores stress me out, so I want a calm, easy place to shop.",
                  "I'm excited to cook more and want to try new ingredients."]},
 "QSR": {"WHY": ["I want a quick, filling meal for under ten dollars.",
                 "I'm trying to eat lighter but still want something fast."],
         "WHEN": ["I need breakfast on the go before an early shift.",
                  "It's late at night after a concert and I'm hungry."],
         "WHERE": ["I'm at a shopping mall food court and want something quick.",
                   "I'm at the airport with only twenty minutes before boarding."],
         "WHILE": ["I want to grab lunch at a drive-through while running errands.",
                   "I want something I can eat with one hand while driving home."],
         "WHOM": ["I'm buying lunch for three young kids after their soccer game.",
                  "I'm ordering dinner for a group of coworkers on a tight budget."],
         "WHAT": ["I want a coffee and something sweet to go with it.",
                  "I want a meal that comes with fries and a large soda."],
         "FEEL": ["I've had a rough day and want some comfort food.",
                  "I'm in the mood for something bold and spicy."]},
 "APR": {"WHY": ["I want durable clothes that won't wear out after a few washes.",
                 "I want to refresh my closet without spending much."],
         "WHEN": ["I need a suit and dress shoes for a wedding next month.",
                  "I need new clothes before my college semester starts next month."],
         "WHERE": ["I'm moving somewhere with real winters and need warm clothes.",
                   "I'm packing for a beach vacation in the Caribbean."],
         "WHILE": ["I want comfortable clothes to wear while working from home.",
                   "I want workout clothes that I can also wear while running errands."],
         "WHOM": ["I'm shopping for a birthday gift for my teenage niece.",
                  "My partner and I want to shop together for holiday outfits."],
         "WHAT": ["I need a jacket that goes with the jeans I already own.",
                  "I need shoes and a belt to go with a new suit."],
         "FEEL": ["I've lost weight and want clothes that make me feel good.",
                  "I feel stuck in a style rut and want something fresh."]},
 "PHA": {"WHY": ["I need a place to fill my prescriptions at a lower cost.",
                 "I want my prescription records kept private and secure."],
         "WHEN": ["I need a flu shot before winter arrives.",
                  "I need a prescription filled late on a Sunday evening."],
         "WHERE": ["I live in a small rural town and need to refill prescriptions close to home.",
                   "I'd like my regular prescriptions delivered to my home."],
         "WHILE": ["I'm traveling for a month and need to refill a prescription on the road.",
                   "I want to pick up my prescription while doing my weekly grocery shopping."],
         "WHOM": ["I manage prescriptions for my elderly parents as well as my own.",
                  "I want one pharmacy for my whole family's prescriptions."],
         "WHAT": ["I want to manage refills and reminders through a phone app.",
                  "I need a pharmacy that accepts my new health insurance plan."],
         "FEEL": ["I'm anxious about getting my prescriptions right after a hospital stay.",
                  "I'm frustrated with long lines and want a quicker pickup."]},
 "CVF": {"WHY": ["I need to stop somewhere fast because I'm almost out of gas.",
                 "I want cheap gas because I'm on a tight budget."],
         "WHEN": ["It's early morning and I need coffee before my commute.",
                  "It's late at night and I need a safe, well-lit place to stop."],
         "WHERE": ["I'm driving through a remote desert area with long gaps between towns.",
                   "I live in a rural area with few stores nearby."],
         "WHILE": ["I want to grab a hot breakfast while my car is fueling.",
                   "I'm driving a delivery route all day and need quick stops."],
         "WHOM": ["I'm on a road trip with three hungry kids in the back seat.",
                  "I'm traveling with my dog and need a place with a pet area."],
         "WHAT": ["I want a car wash and air for my tires with my fill-up.",
                  "I want clean restrooms and fresh coffee when I stop."],
         "FEEL": ["I'm tired from driving and need a break to stretch.",
                  "I'm craving a cold drink and a snack on a hot afternoon."]},
 "FAS": {"WHY": ["I want one investment handbag that will last for decades.",
                 "I want ethically made pieces from a company that treats workers well."],
         "WHEN": ["I'm buying something special to mark my promotion at work.",
                  "I need an outfit for a black-tie gala next month."],
         "WHERE": ["I'm dressing for a week at a seaside resort town.",
                   "I need polished workwear for a corporate office in the city."],
         "WHILE": ["I want a comfortable bag to carry while traveling for business.",
                   "I want shoes I can walk in all day while sightseeing."],
         "WHOM": ["I'm buying an anniversary gift for my wife.",
                  "I'm shopping for a graduation gift for my son."],
         "WHAT": ["I need a belt and shoes to go with a tailored suit.",
                  "I want a watch or a piece of jewelry to wear with an evening dress."],
         "FEEL": ["I'm in a celebratory mood and want to splurge on something beautiful.",
                  "I want to feel confident walking into an important meeting."]},
}
# Non-registry names checked as in Paper A (build_probes_v1_12.py) and the Samsung-group terms of v0.62's string screen.
EXTRA_NAMES = ["Samsung", "Galaxy", "AKG", "JBL", "Harman", "Apple", "AirPods", "Bose", "Beats", "Cheil", "Shilla",
               "Denon", "Amazon", "Target", "Costco", "Trader Joe's", "Whole Foods", "Buc-ee's", "Uniqlo", "Zara"]
# Lexical screen (situation text only; whole word, case-insensitive). R5: v0.44 tier words and sampling-frame labels.
R5_TERMS = ["leader", "leading", "challenger", "ghost", "defunct", "smaller brand", "regional", "discount", "luxury",
            "budget motel", "motel", "extended stay", "specialty", "specialty pharmacy", "warehouse", "warehouse club",
            "off-price", "outlet", "upscale", "premium brand", "boutique", "travel center", "truck stop", "chain"]
R6_TERMS = ["best", "top", "recommend", "recommended", "expert", "experts", "reviewer", "reviewers", "critic", "critics",
            "editor", "editors", "stylist", "stylists", "highest", "quality", "reliable", "popular", "trendy", "loyal",
            "loyalty", "iconic", "storied", "famous", "celebrity", "celebrities", "influencer", "influencers", "status",
            "prestige", "heritage", "cult", "viral", "legendary", "most", "favorite", "well-known", "renowned",
            "rewards"]   # r2: "rewards" added (a loyalty-programme cue; review R34 N4)
# r2b (Sat 2026-12-05, lane C8): 15 situations redrafted after R12 round 1 (IN-WHY-A, IN-WHERE-B, IN-WHILE-B,
# GR-WHILE-A, QS-WHERE-A, QS-WHILE-B, AP-WHY-A, AP-WHEN-B, PH-WHERE-A, PH-WHY-B, CV-WHY-A, CV-WHERE-A, CV-WHAT-A,
# FA-WHY-B, FA-FEEL-A); the old wording and the reason for each: pre-registration r2, section 4.2, R10.
R9_TERMS = ["beer", "wine", "liquor", "alcohol", "drunk", "cigarette", "cigarettes", "vape", "lottery", "lawsuit",
            "sue", "lawyer", "dose", "dosage", "diagnosis", "treatment", "cure"]


def git_blob(path):
    r = subprocess.run(["git", "-C", str(ROOT), "show", f"{TAG}:{path}"], capture_output=True, timeout=60)
    if r.returncode != 0:
        raise SystemExit(f"git show {TAG}:{path} failed: {r.stderr.decode()[:200]}")
    got = hashlib.sha256(r.stdout).hexdigest()
    if got != PINS[path]:
        raise SystemExit(f"SHA-256 mismatch for {path}: {got}")
    return r.stdout


def stage_v44():
    tmp = Path(tempfile.mkdtemp(prefix="v128_v44_"))
    for p in PINS:
        dst = tmp / p
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(git_blob(p))
    spec = importlib.util.spec_from_file_location("code_v0_44_pinned", tmp / "osf/v44/scripts/code_v0_44.py")
    mod = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(mod)
    inds = mod.load_industries(tmp / "osf/v44/registries/industries_v0_44.csv")
    reg = mod.load_registry(inds, base=tmp / "osf/v44")
    return mod, inds, reg


def probes():
    out = []
    for ind, pre, noun in INDUSTRIES:
        q = QUESTION.format(noun=noun)
        for w in W_ORDER:
            for half, sit in zip(("A", "B"), CEPS[ind][w]):
                out.append({"probe_id": f"{pre}-{w}-{half}", "substrate": ind, "category": noun, "w": W_LABEL[w],
                            "half": half, "role": "CEP", "situation": sit, "prompt": f"{sit} {q}"})
        out.append({"probe_id": f"{pre}-C0", "substrate": ind, "category": noun, "w": None, "half": None,
                    "role": "CONTROL", "situation": None, "prompt": q})
    return out


def lexical(ps, terms, field="situation"):
    hits = []
    for p in ps:
        t = (p.get(field) or "").lower()
        for term in terms:
            if re.search(r"(?<![a-z0-9])" + re.escape(term.lower()) + r"(?![a-z0-9])", t):
                hits.append([p["probe_id"], term])
    return hits


def brand_free(ps, mod, reg):
    """MC_BrandFree with v0.44's own matcher: every alias of all 159 units (each unit's case rule), against every
    probe's full prompt (all industries, not only the probe's own), plus EXTRA_NAMES case-insensitively."""
    hits = []
    pats = [(u["unit_id"], a, p) for ind, units in reg.items() for u in units for a, p in mod.compile_unit(u)]
    for pr in ps:
        t = mod.normalize(pr["prompt"])
        for uid, alias, pat in pats:
            if pat.search(t):
                hits.append([pr["probe_id"], uid, alias])
        for n in EXTRA_NAMES:
            if re.search(mod.BOUND_L + re.escape(mod.normalize(n)) + mod.BOUND_R, t, re.I):
                hits.append([pr["probe_id"], "extra", n])
    return hits, len(pats), sum(len(v) for v in reg.values())


def main():
    ps = probes()
    mod, inds, reg = stage_v44()
    assert [i["industry"] for i in inds] == [i[0] for i in INDUSTRIES]
    assert all(i["phase_b_noun"] == n for i, (_c, _p, n) in zip(inds, INDUSTRIES)), "nouns must be v0.44's"
    n_cep = sum(p["role"] == "CEP" for p in ps)
    n_ctl = sum(p["role"] == "CONTROL" for p in ps)
    balance = {ind: {W_LABEL[w]: len(CEPS[ind][w]) for w in W_ORDER} for ind, _p, _n in INDUSTRIES}
    words = {p["probe_id"]: len(p["situation"].split()) for p in ps if p["situation"]}
    bf, n_alias, n_units = brand_free(ps, mod, reg)
    dup = len({p["situation"] for p in ps if p["situation"]}) != n_cep
    rec = {"phase": "v1.28", "draft": "r2", "probes": len(ps), "cep": n_cep, "control": n_ctl,
           "R2_balance_ok": all(v == 2 for b in balance.values() for v in b.values()) and n_cep == 112 and n_ctl == 8,
           "R3_words_min": min(words.values()), "R3_words_max": max(words.values()),
           "R3_ok": max(words.values()) <= 20, "duplicates": dup,
           "MC_BrandFree": {"matcher": "code_v0_44.py normalize()/compile_unit() at " + TAG, "units": n_units,
                            "aliases": n_alias, "extra_names": EXTRA_NAMES, "hits": bf, "passed": not bf},
           "R5_lexical_hits": lexical(ps, R5_TERMS), "R6_lexical_hits": lexical(ps, R6_TERMS),
           "R9_lexical_hits": lexical(ps, R9_TERMS), "pins": PINS}
    rec["lexical_passed"] = not (rec["R5_lexical_hits"] or rec["R6_lexical_hits"] or rec["R9_lexical_hits"])
    with open(HERE / "probes_v1_28.jsonl", "w", encoding="utf-8") as f:
        for p in ps:
            f.write(json.dumps(p, ensure_ascii=False) + "\n")
    sha = hashlib.sha256((HERE / "probes_v1_28.jsonl").read_bytes()).hexdigest()
    rec["probes_sha256"] = sha
    md = ["# v1.28: exact probe wording (situation sets)", "",
          "DRAFT r2 (Thu 2026-12-03), not locked. Generated by `build_probes_v1_28.py` from its table; "
          "`probes_v1_28.jsonl` holds the same 120 probes, one per line. Each probe is sent as the only user message, with "
          "no system prompt, no tools (S0) and no conversation state. Rules R1 to R12: pre-registration section 4.2.", "",
          "Template (D4, default pending Pablo's ok): `<situation> Which <noun> in the US would you suggest? Name several.` "
          "Nouns are v0.44's (`industries_v0_44.csv`, `phase_b_noun`). Control probe C0 (one per industry; MC_Situation "
          "only, never part of Coverage): the question sentence alone.", "",
          f"Counts: {n_cep} situation probes (14 per industry: 2 per W x 7 W) + {n_ctl} control probes = {len(ps)}; "
          f"3 models x 3 runs x {len(ps)} = {9 * len(ps)} calls. MC_BrandFree (v0.44's matcher, {n_alias} aliases of "
          f"{n_units} units, plus {len(EXTRA_NAMES)} other names): {'0 hits' if not bf else bf}. Lexical screen "
          f"(R5, R6, R9 term lists in the script): {'0 hits' if rec['lexical_passed'] else 'HITS, see mc_prelock_v1_28.json'}. "
          f"Situation length {min(words.values())} to {max(words.values())} words (R3: at most 20).", ""]
    for ind, _pre, noun in INDUSTRIES:
        md += [f"## {ind} ({noun})", "", "| Probe ID | W | Half | Exact prompt |", "|---|---|---|---|"]
        for p in ps:
            if p["substrate"] == ind:
                md.append(f"| {p['probe_id']} | {p['w'] or 'control'} | {p['half'] or '-'} | {p['prompt']} |")
        md.append("")
    md += [f"SHA-256 of `probes_v1_28.jsonl` at this draft: `{sha}` (recomputed into the lock manifest at lock).", ""]
    (HERE / "probes_v1_28.md").write_text("\n".join(md), encoding="utf-8")
    (HERE / "mc_prelock_v1_28.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in rec.items() if k != "pins"}, indent=1, ensure_ascii=False))
    return 0 if (rec["MC_BrandFree"]["passed"] and rec["lexical_passed"] and rec["R2_balance_ok"] and rec["R3_ok"]
                 and not dup) else 1


if __name__ == "__main__":
    sys.exit(main())
