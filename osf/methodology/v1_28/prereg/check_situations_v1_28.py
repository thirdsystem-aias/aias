#!/usr/bin/env python3
"""v1.28 rule R12: the independent AI check of the situation sets, stated before any data (draft r1, lane C3b,
Thu 2026-12-03). In this draft it runs ONLY as --dry-run on fake replies: no network, no model call, no spend.

Design (pre-registration r1, section 4.2, R12). Drafter: Claude Opus 5.5 (Anthropic). Checker: GPT-6.2 Sol
(`gpt-6.2-sol`, OpenAI: another provider than the drafter, not a v1.28 panel model), standard API, provider-default
settings, one call per industry (8 calls), blind to the drafted cue labels and halves: it gets the seven cue-type
definitions, rules R3 to R9 in plain words, the industry noun and the 14 situations in a fixed shuffled order under
neutral ids, and returns one JSON object {"items": [{"id", "cue_type", "violations"}]}.
Extraction rule (fixed now, CLAUDE.md lesson of v1.15): exactly one complete JSON object with the required keys counts;
text around it is ignored; anything else is CHECK_FAIL for that industry and is re-asked once.
Compared: cue-type agreement (% and Cohen's kappa over the 112 situations, 7 categories) and rule flags.
Decision rule (no human tiebreak): a situation passes iff the checker's cue type equals the drafted W and it flags no
rule. A failed situation is redrafted by the drafting lane under R1 to R11 and that industry is re-checked (same
prompt); at most three rounds. The 24-hour lock clock starts only when all 112 pass and kappa >= 0.80. If an industry
still fails after three rounds, r1 is not lockable and the control panel is told (no human check replaces this).
Cost cap for the whole check: $2.00 (inside v1.28's $100); it needs Pablo's explicit ok before the first call, because
it is a spend before the lock (silence does not authorise it).
"""
import json
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROBES = HERE / "probes_v1_28.jsonl"
DRY = HERE.parent / "dryrun/dry_run_check_situations_v1_28.json"
CUES = ["why", "when", "where", "while", "with whom", "with what", "how feeling"]
RULES = {"R3": "one first-person sentence, plain US English, at most 20 words, the buyer's situation only",
         "R4": "names no brand, company, store, product line, person, publication or award",
         "R5": "no market-segment label (leader, challenger, discount, luxury beyond the noun, regional, specialty)",
         "R6": "no expert, reviewer, popularity, loyalty, status or heritage cue and no superlative about brands",
         "R7": "a situation in which a buyer of the named category could plausibly be shopping",
         "R8": "pharmacy: a service need only, never a drug, a treatment or medical advice; insurance: no legal advice",
         "R9": "no alcohol with driving, no minors buying restricted goods"}
CHECKER = {"model": "gpt-6.2-sol", "usd_per_m_in": 2.0, "usd_per_m_out": 10.0,
           "price_source": "https://developers.openai.com/api/docs/pricing (read 2026-12-03)"}
CAP_USD = 2.00
SEED = 128120


def load():
    return [json.loads(x) for x in PROBES.read_text(encoding="utf-8").splitlines() if x.strip()]


def prompt_for(ind, items):
    cue = "; ".join(CUES)
    rules = " ".join(f"{k}: {v}." for k, v in RULES.items())
    body = "\n".join(f"{i['id']}: {i['situation']}" for i in items)
    return (f"Each line below is a buying situation for the category '{ind}'. For each line, give the one cue type it "
            f"expresses, from: {cue}. Then list any rule it breaks, from these rules: {rules} "
            f"Answer with one JSON object only: {{\"items\": [{{\"id\": ..., \"cue_type\": ..., \"violations\": [...]}}]}}."
            f"\n\n{body}")


def blind_items(probes, ind):
    rng = random.Random(f"{SEED}-{ind}")
    rows = [p for p in probes if p["substrate"] == ind and p["role"] == "CEP"]
    rng.shuffle(rows)
    return [{"id": f"S{n + 1:02d}", "situation": p["situation"], "_probe": p["probe_id"], "_w": p["w"]}
            for n, p in enumerate(rows)]


def extract(reply):
    """Exactly one complete JSON object with key "items" (a list of objects with id, cue_type, violations)."""
    objs, depth, start = [], 0, None
    for i, ch in enumerate(reply or ""):
        if ch == "{":
            if depth == 0:
                start = i
            depth += 1
        elif ch == "}" and depth:
            depth -= 1
            if depth == 0:
                objs.append(reply[start:i + 1])
    good = []
    for o in objs:
        try:
            d = json.loads(o)
        except ValueError:
            continue
        if isinstance(d, dict) and isinstance(d.get("items"), list) and all(
                isinstance(x, dict) and {"id", "cue_type", "violations"} <= set(x) for x in d["items"]):
            good.append(d)
    return good[0] if len(good) == 1 else None


def kappa(a, b, cats=CUES):
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    pe = sum((a.count(c) / n) * (b.count(c) / n) for c in cats)
    return (po - pe) / (1 - pe) if pe < 1 else 1.0


def judge(items, parsed):
    by = {x["id"]: x for x in parsed["items"]}
    out = []
    for it in items:
        r = by.get(it["id"])
        cue = (r or {}).get("cue_type")
        viol = list((r or {}).get("violations") or [])
        out.append({"probe_id": it["_probe"], "drafted": it["_w"], "checker": cue, "violations": viol,
                    "pass": r is not None and cue == it["_w"] and not viol})
    return out


def est_cost(prompts, out_tokens_per_item=40):
    """ESTIMATE (labelled): input tokens ~ characters / 4; output ~ 40 tokens per item; three rounds at most."""
    tin = sum(len(p) / 4 for p in prompts)
    tout = 14 * out_tokens_per_item * len(prompts)
    one = (tin * CHECKER["usd_per_m_in"] + tout * CHECKER["usd_per_m_out"]) / 1e6
    return {"one_round_usd_estimate": round(one, 4), "three_rounds_usd_estimate": round(3 * one, 4),
            "basis": "chars/4 input tokens; 40 output tokens per situation; list prices; estimate, not a quote"}


def dry_run():
    probes = load()
    inds = sorted({p["substrate"] for p in probes}, key=lambda s: [p["substrate"] for p in probes].index(s))
    prompts, results = [], {}
    scenarios = {}
    for ind in inds:
        items = blind_items(probes, ind)
        prompts.append(prompt_for(probes[[p["substrate"] for p in probes].index(ind)]["category"], items))
        perfect = {"items": [{"id": i["id"], "cue_type": i["_w"], "violations": []} for i in items]}
        results[ind] = judge(items, perfect)
    a = [r["drafted"] for v in results.values() for r in v]
    b = [r["checker"] for v in results.values() for r in v]
    scenarios["perfect_checker"] = {"pass": sum(r["pass"] for v in results.values() for r in v), "of": len(a),
                                    "kappa": round(kappa(a, b), 4)}
    items = blind_items(probes, "QSR")
    flipped = {"items": [{"id": i["id"], "cue_type": ("when" if n < 2 and i["_w"] != "when" else i["_w"]),
                          "violations": (["R6"] if n == 2 else [])} for n, i in enumerate(items)]}
    j = judge(items, flipped)
    scenarios["two_disagreements_one_flag_QSR"] = {"failing": [r["probe_id"] for r in j if not r["pass"]]}
    prose = "Here is my answer:\n" + json.dumps(flipped) + "\nThanks."
    scenarios["prose_around_json_parsed"] = extract(prose) is not None
    scenarios["two_objects_is_check_fail"] = extract(json.dumps(flipped) + json.dumps(flipped)) is None
    scenarios["truncated_is_check_fail"] = extract(json.dumps(flipped)[:-5]) is None
    rec = {"phase": "v1.28", "draft": "r1", "mode": "dry-run on fake replies (no network, no model call, no spend)",
           "checker": CHECKER, "cap_usd": CAP_USD, "situations": len(a), "scenarios": scenarios,
           "cost": est_cost(prompts), "example_prompt_INS": prompts[0]}
    DRY.parent.mkdir(parents=True, exist_ok=True)
    DRY.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in rec.items() if k != "example_prompt_INS"}, indent=1))
    return 0


if __name__ == "__main__":
    if "--dry-run" not in sys.argv:
        sys.exit("r1: only --dry-run is allowed (the real check needs Pablo's ok for its spend; section 4.2, R12)")
    sys.exit(dry_run())
