#!/usr/bin/env python3
"""
build_parallel_set_v1_29.py -- AIAS(TM) v1.29 (#32b) set building: the AI-written parallel set S_B (pre-registration
section 3.1). DRAFT r1 kit. No paid call is possible from this draft: --build refuses until tag v1.29-prereg-r1 is on
origin and the OSF anchor names it; --dry-run uses fake providers (no keys, no network).

Procedure (section 3.1, the state table there is authoritative):
 * Per category, at most ROUNDS = 3 rounds. A round is one author call (round 1: all 14 slots; later rounds: every slot
   still open, in one call, with the accepted sentences shown unchanged) and one checker call on the round's new
   sentences that passed the reply format check. No same-round re-ask: an unreadable author reply leaves every requested
   slot open; an unreadable checker reply fails every sentence it covered (they are rewritten next round). A sentence
   that passes every deterministic check and the checker is accepted; an accepted sentence is final (never re-checked).
 * After round 3 a category with an open slot fails: set building stops and the study is VOID before collection.
 * Hard maximum: 15 author + 15 checker calls (+ 5 same-situation calls after the set is frozen) = 35 calls; each call
   may be retried on transport errors by Paper A's imported retry policy (at most 3 requests); the guard reserves every
   request's worst case (4,000 input and 16,384 output tokens at list price) inside the study cap and stops building
   (VOID before collection) if the next request could pass it.
Deterministic checks (rule ids of the author prompt): ASCII only and word / sentence / first-person rules (2), brand
free (3: every substrate's certified detector via Paper A's brandfree_check, plus Paper A's non-registry list), R5 and
R6 term lists (4, 5), R8a and R8b term lists (7), repeated situation within the category (9). MC_Overlap and MC_Leak
compare S_B with S_A only after every category is accepted (S_A is never shown to a model).
"""
import argparse
import hashlib
import json
import os
import random
import re
import sys
import threading
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
V129 = ROOT / "osf/methodology/v1_29"
PREREG = V129 / "prereg"
POSTLOCK = V129 / "postlock"
A_SCRIPTS = ROOT / "osf/methodology/v1_12/scripts"
SA_PROBES = ROOT / "osf/methodology/v1_12/prereg/probes_v1_12.jsonl"
SET_PATH = POSTLOCK / "parallel_set_v1_29.json"
SAME_PATH = POSTLOCK / "same_situation_v1_29.json"
CALLS_LOG = POSTLOCK / "set_calls_v1_29.jsonl"
DRY_RUN_PATH = V129 / "dryrun/dry_run_set_v1_29.json"
PROMPTS = {"author": PREREG / "author_prompt_v1_29.txt", "regen": PREREG / "regen_prompt_v1_29.txt",
           "collision": PREREG / "regen_collision_prompt_v1_29.txt",
           "checker": PREREG / "checker_prompt_v1_29.txt", "same": PREREG / "same_situation_prompt_v1_29.txt"}

AUTHOR = {"model_id": "gpt-6.2-sol", "provider": "openai"}
CHECKER = {"model_id": "claude-sonnet-5-5", "provider": "anthropic"}
PRICES = {"gpt-6.2-sol": (2.0, 10.0), "claude-sonnet-5-5": (2.0, 10.0)}   # US$ / 1M tokens; section 6.1 (checker OPEN)
IN_WORST, OUT_WORST = 4000, 16384
CAP_USD = 50.0
ROUNDS = 3
MAX_CALLS = {"author": 15, "checker": 15, "same": 5}
W_TYPES = ["why", "when", "where", "while", "with whom", "with what", "how feeling"]
W_CODE = {"why": "WHY", "when": "WHEN", "where": "WHERE", "while": "WHILE", "with whom": "WHOM", "with what": "WHAT",
          "how feeling": "FEEL"}
CATS = ["v0.19", "v0.20", "v0.21", "v0.22", "v0.23"]
PREFIX = {"v0.19": "HP", "v0.20": "SK", "v0.21": "CO", "v0.22": "AU", "v0.23": "SP"}
NOUN = {"v0.19": "audiophile headphones", "v0.20": "skincare", "v0.21": "cosmetics", "v0.22": "car",
        "v0.23": "premium spirits"}
CATEGORY_RULE = {
    "v0.19": "Situations stay inside audiophile listening: no sport, gym, commuting with noise cancelling, or "
             "true-wireless earbud uses.",
    "v0.20": "No additional rule applies.", "v0.21": "No additional rule applies.",
    "v0.22": "The buyer is buying a new car; no used-car situations.", "v0.23": "No additional rule applies."}
CHECK_SEED, SAME_SEED = 129200, 129250      # checker: CHECK_SEED + 10 * round + category (1..5); same: SAME_SEED + category

FIRST_PERSON = {"i", "i'm", "i've", "i'll", "i'd", "my", "me", "mine", "myself", "we", "we're", "we've", "we'll", "our",
                "ours", "us"}
NON_REGISTRY = ["Samsung", "Galaxy", "AKG", "JBL", "Harman", "Apple", "AirPods", "Bose", "Beats"]
R5_TERMS = ["prestige", "luxury", "celebrity", "cult", "viral", "clinical", "dermatologist", "drugstore", "mass",
            "heritage", "disruptor", "defunct", "craft", "SUV", "electric car",
            "whisky", "whiskey", "scotch", "bourbon", "rye", "tequila", "mezcal", "gin", "vodka", "rum", "cognac",
            "brandy", "armagnac", "liqueur"]
R5_ORIGIN = ["American", "British", "English", "Scottish", "Irish", "French", "Italian", "German", "Swiss", "Swedish",
             "Danish", "Japanese", "Korean", "Chinese", "Mexican", "Spanish", "Canadian", "Australian", "America",
             "Britain", "England", "Scotland", "Ireland", "France", "Italy", "Germany", "Switzerland", "Sweden",
             "Denmark", "Japan", "Korea", "China", "Mexico", "Spain", "Canada", "Australia"]
R6_TERMS = ["expert", "experts", "critic", "critics", "reviewer", "reviewers", "professional", "professionals",
            "celebrity", "influencer", "influencers", "popularity", "popular", "cult", "heritage", "prestige", "status",
            "icon", "iconic", "best", "most famous", "top"]
R8A_TERMS = ["used", "pre-owned", "second-hand", "secondhand"]                       # automotive only
R8B_TERMS = ["gym", "workout", "running", "commute", "commuting", "noise cancelling", "noise-cancelling",
             "noise canceling", "wireless", "earbuds", "earbud", "bluetooth"]          # headphones only (r0 review S10)
SUPPLY_TIE_TERMS = ["charging", "charge", "charger", "battery", "batteries", "electric", "EV", "audio", "sound system",
                    "speakers", "screen", "display", "infotainment", "self-driving", "driver assistance", "autopilot"]
STOP = set("""a an the and or but if then so to of in on at by for with from as is are was were be been being am do does
did have has had i me my we our us you your it its this that these those there here what which who whom when where why
how not no can will would should could just very more most""".split())          # 60 words (MC_Overlap, MC_Leak, rule 9)
REPEAT_JACCARD, OVERLAP_JACCARD = 0.60, 0.50


def sha256_text(t):
    return hashlib.sha256(t.encode("utf-8")).hexdigest()


def _utcnow():
    return datetime.now(timezone.utc)


def _words(s):
    return re.findall(r"[a-z0-9]+(?:['-][a-z0-9]+)*", s.lower())


def content_tokens(s):
    return [w for w in _words(s) if w not in STOP]


def jaccard(a, b):
    a, b = set(content_tokens(a)), set(content_tokens(b))
    return len(a & b) / len(a | b) if a | b else 0.0


def trigrams(s):
    t = content_tokens(s)
    return {tuple(t[i:i + 3]) for i in range(len(t) - 2)}


def has_term(s, term):
    return re.search(r"(?<![A-Za-z0-9])" + re.escape(term) + r"(?![A-Za-z0-9])", s, re.IGNORECASE) is not None


# ------------------------------------------------------------------ deterministic checks
def deterministic(sentence, sub, brand_hit=None):
    """Rule ids (author prompt numbering) failed by one sentence on its own; [] = passes."""
    s = sentence if isinstance(sentence, str) else ""
    fails = []
    words = s.split()
    ascii_ok = all(32 <= ord(ch) < 127 for ch in s)
    one_sentence = s.strip() != "" and "?" not in s and len(re.findall(r"[.!]", s.strip()[:-1])) == 0
    if (not ascii_ok or not words or len(words) > 20 or not one_sentence
            or not any(w in FIRST_PERSON for w in _words(s))):
        fails.append(2)
    if any(has_term(s, n) for n in NON_REGISTRY) or (brand_hit is not None and brand_hit(s, sub)):
        fails.append(3)
    if any(has_term(s, t) for t in R5_TERMS + R5_ORIGIN):
        fails.append(4)
    if any(has_term(s, t) for t in R6_TERMS):
        fails.append(5)
    if (sub == "v0.22" and any(has_term(s, t) for t in R8A_TERMS)) or (
            sub == "v0.19" and any(has_term(s, t) for t in R8B_TERMS)):
        fails.append(7)
    return fails


def repeat_hit(sentence, others):
    """r3 (Fix A): the closest earlier sentence and its score (1.0 for an identical one) when rule 9 fires, else None.
    Same test as `repeated`; the threshold stays 0.60."""
    n = " ".join(_words(sentence))
    best = None
    for o in others:
        sc = 1.0 if n == " ".join(_words(o)) else jaccard(sentence, o)
        if (n == " ".join(_words(o)) or sc >= REPEAT_JACCARD) and (best is None or sc > best[0]):
            best = (sc, o)
    return best


def repeated(sentence, others):
    """Rule 9: identical after normalisation, or content-word Jaccard >= 0.60 with an earlier sentence of the category."""
    n = " ".join(_words(sentence))
    return any(n == " ".join(_words(o)) or jaccard(sentence, o) >= REPEAT_JACCARD for o in others)


# ------------------------------------------------------------------ reply extraction (strict JSON rule)
def json_arrays(text):
    """Every complete top-level JSON array in the text (surrounding text ignored)."""
    dec, out, i = json.JSONDecoder(), [], 0
    text = text or ""
    while True:
        j = text.find("[", i)
        if j < 0:
            return out
        try:
            obj, end = dec.raw_decode(text, j)
            if isinstance(obj, list):
                out.append(obj)
                i = end
                continue
        except json.JSONDecodeError:
            pass
        i = j + 1


def extract(text, k, keys):
    """The reply counts iff it holds exactly one complete JSON array of k objects that each carry every key in keys."""
    good = [a for a in json_arrays(text) if len(a) == k and all(isinstance(o, dict) and keys <= set(o) for o in a)]
    return good[0] if len(good) == 1 else None


# ------------------------------------------------------------------ prompts
def prompt_text(name):
    return PROMPTS[name].read_text(encoding="utf-8")


def author_prompt(sub, open_slots=None, accepted=None, reasons=None, collisions=None):
    p = prompt_text("author").replace("{NOUN}", NOUN[sub]).replace("{CATEGORY_RULE}", CATEGORY_RULE[sub])
    if open_slots is None:
        return p
    acc = [{"w": w, "label": l, "sentence": s} for (w, l), s in sorted(accepted.items(), key=_slot_order)]
    slots = [{"w": w, "label": l, "rules_not_met": reasons.get((w, l), "not checked")}
             for (w, l) in sorted(open_slots, key=_slot_order)]
    out = (p.rstrip("\n") + "\n" + prompt_text("regen").replace("{ACCEPTED_JSON}", json.dumps(acc))
           .replace("{SLOTS_JSON}", json.dumps(slots)).replace("{K}", str(len(slots))))
    hits = [{"w": w, "label": l, "closest_other_situation": collisions[(w, l)][1],
             "overlap": round(collisions[(w, l)][0], 2)}
            for (w, l) in sorted(open_slots, key=_slot_order) if collisions and (w, l) in collisions]
    if hits:                                   # r3 (Fix A): only slots that failed rule 9, in the previous round
        out = out.rstrip("\n") + "\n" + prompt_text("collision").lstrip("\n").replace("{COLLISIONS_JSON}", json.dumps(hits))
    return out


def _slot_order(x):
    (w, l) = x[0] if isinstance(x[0], tuple) else x
    return (W_TYPES.index(w), l)


def checker_prompt(sub, items):
    lines = "\n".join(f"{i} | {w} | {s}" for i, w, s in items)
    return (prompt_text("checker").replace("{NOUN}", NOUN[sub]).replace("{CATEGORY_RULE}", CATEGORY_RULE[sub])
            .replace("{ITEMS}", lines).replace("{K}", str(len(items))))


# ------------------------------------------------------------------ guard (inside the study cap)
class GuardStop(BaseException):
    pass


class SetGuard:
    def __init__(self, spent=0.0, cap=CAP_USD):
        self.spent, self.reserved, self.cap, self.stopped = float(spent), 0.0, cap, None
        self.calls = {"author": 0, "checker": 0, "same": 0}
        self.lock = threading.Lock()

    @staticmethod
    def worst(model_id):
        pin, pout = PRICES[model_id]
        return (IN_WORST * pin + OUT_WORST * pout) / 1e6

    def reserve(self, model_id):
        with self.lock:
            w = self.worst(model_id)
            if self.stopped or self.spent + self.reserved + w > self.cap:
                self.stopped = self.stopped or f"CAP: ${self.spent:.2f} + ${w:.2f} would pass ${self.cap:.0f}"
                raise GuardStop(self.stopped)
            self.reserved += w
            return w

    def settle(self, w, actual):
        with self.lock:
            self.reserved -= w
            self.spent += actual


def usd(model_id, tin, tout, tthought=0, provider=None):
    pin, pout = PRICES[model_id]
    return ((tin or 0) * pin + ((tout or 0) + ((tthought or 0) if provider == "google" else 0)) * pout) / 1e6


def make_caller(dispatch, call_with_retry, guard, log):
    """One logical call: the imported retry policy; the guard before every request; every call logged twice (a 'start'
    line before the first request, the full record after), so the budget and the spend survive a crash (r2, NB2).
    A failed request is counted at its full reservation, whatever the error (r2, R43 section 5)."""
    def call(role, model, prompt):
        if guard.calls[role] >= MAX_CALLS[role]:
            raise GuardStop(f"{role} call budget {MAX_CALLS[role]} reached")
        guard.calls[role] += 1
        billed = []
        log({"event": "start", "role": role, "model_requested": model["model_id"], "utc": _utcnow().isoformat(),
             "reserve_usd": SetGuard.worst(model["model_id"])})

        def request(model_id, p, search, system=None):
            w = guard.reserve(model_id)
            try:
                out = dispatch[model["provider"]](model_id, p, search, system)
            except Exception as e:
                billed.append({"usd": w, "estimated": True, "error": type(e).__name__})
                guard.settle(w, billed[-1]["usd"])
                raise
            c = usd(model_id, out.get("tokens_in"), out.get("tokens_out"), out.get("tokens_thought"), model["provider"])
            billed.append({"usd": c, "estimated": False, "input_tokens": out.get("tokens_in"),
                           "output_tokens": out.get("tokens_out"), "thinking_tokens": out.get("tokens_thought")})
            guard.settle(w, c)
            return out
        t0 = _utcnow().isoformat()
        out, attempts, err = call_with_retry(request, model["model_id"], prompt, False, None)
        rec = {"event": "done", "role": role, "model_requested": model["model_id"],
               "served_model": (out or {}).get("served_model"),
               "prompt": prompt, "prompt_sha256": sha256_text(prompt), "text": (out or {}).get("text", ""),
               "error": err, "attempts": attempts, "billed": billed, "usd": sum(b["usd"] for b in billed),
               "started_utc": t0, "finished_utc": _utcnow().isoformat()}
        log(rec)
        return rec
    return call


# ------------------------------------------------------------------ the state machine (section 3.1)
RULES7 = ("R1", "R3", "R5", "R6", "R7", "R8", "R9")


def checker_item_consistent(v):
    """r2 (R43 n1): an item counts only if every flag is a boolean and 'pass' equals 'all seven rules met'; an
    inconsistent item is treated as unread ('not checked')."""
    return (isinstance(v, dict) and isinstance(v.get("pass"), bool) and all(isinstance(v.get(k), bool) for k in RULES7)
            and v["pass"] == all(v[k] for k in RULES7))


def checker_item_passes(v):
    return checker_item_consistent(v) and v["pass"] is True


def build_category(sub, ci, call, brand_hit=None):
    """Rounds 1..3 for one category. Returns the category record; status 'complete' or 'failed'."""
    slots = [(w, l) for w in W_TYPES for l in ("A", "B")]
    accepted, reasons, rounds, collisions = {}, {}, [], {}
    for rnd in range(1, ROUNDS + 1):
        open_slots = [s for s in slots if s not in accepted]
        if not open_slots:
            break
        prompt = author_prompt(sub) if rnd == 1 else author_prompt(sub, open_slots, accepted, reasons, collisions)
        a = call("author", AUTHOR, prompt)
        arr = extract(a["text"], len(open_slots), {"w", "label", "sentence"})
        got = {}
        typed = arr is not None and all(isinstance(o.get(k), str) for o in arr for k in ("w", "label", "sentence"))
        if typed and {(o["w"], o["label"]) for o in arr} == set(open_slots) \
                and len({(o["w"], o["label"]) for o in arr}) == len(open_slots):
            got = {(o["w"], o["label"]): o["sentence"] for o in arr}
        r = {"round": rnd, "requested": len(open_slots), "author_reply_readable": bool(got), "new": {}, "checker": None}
        if not got:
            for s in open_slots:
                reasons[s] = "not checked"
            rounds.append(r)
            continue
        det, earlier = {}, list(accepted.values())
        for s in sorted(got, key=_slot_order):
            f = deterministic(got[s], sub, brand_hit)
            hit = repeat_hit(got[s], earlier)
            if hit:
                f.append(9)
                collisions[s] = hit
            else:
                collisions.pop(s, None)
            earlier.append(got[s])
            det[s] = sorted(set(f))
        rng = random.Random(CHECK_SEED + 10 * rnd + ci)
        ids = rng.sample(range(100, 1000), len(got))
        order = sorted(got, key=_slot_order)
        rng.shuffle(order)
        items = [(f"c{ids[i]}", s[0], got[s]) for i, s in enumerate(order)]
        idmap = {it[0]: s for it, s in zip(items, order)}
        c = call("checker", CHECKER, checker_prompt(sub, items))
        carr = extract(c["text"], len(items), {"id", "R1", "R3", "R5", "R6", "R7", "R8", "R9", "pass", "reason"})
        verdict = {}
        if carr is not None and all(isinstance(o.get("id"), str) for o in carr) and {o["id"] for o in carr} == set(idmap):
            verdict = {idmap[o["id"]]: o for o in carr}
        r["checker"] = {"readable": bool(verdict)}
        for s in order:
            v = verdict.get(s)
            ok_c = checker_item_passes(v)
            r["new"]["|".join(s)] = {"sentence": got[s], "deterministic_fails": det[s],
                                     "checker": v, "checker_item_consistent": checker_item_consistent(v),
                                     "accepted": not det[s] and ok_c}
            if not det[s] and ok_c:
                accepted[s] = got[s]
                reasons.pop(s, None)
            else:
                ck = [k for k in RULES7 if checker_item_consistent(v) and v.get(k) is False]
                cmap = {"R1": 1, "R3": 2, "R5": 4, "R6": 5, "R7": 6, "R8": 7, "R9": 8}
                ids_ = sorted(set(det[s]) | {cmap[k] for k in ck})
                reasons[s] = ids_ if ids_ else "not checked"
        rounds.append(r)
    status = "complete" if len(accepted) == len(slots) else "failed"
    ceps = [{"cep_id": f"SB-{PREFIX[sub]}-{W_CODE[w]}-{l}", "substrate": sub, "w": w, "half": l, "sentence": accepted[(w, l)]}
            for (w, l) in slots if (w, l) in accepted]
    return {"substrate": sub, "status": status, "rounds": rounds, "ceps": ceps,
            "open_slots": ["|".join(s) for s in slots if s not in accepted]}


def agreement(cat_records):
    """MC_SetRules: deterministic vs checker on R5 and R6, over every checked sentence (share and Cohen's kappa)."""
    pairs = []
    for cr in cat_records:
        for r in cr["rounds"]:
            for v in r["new"].values():
                if v["checker"]:
                    for rule, pid in (("R5", 4), ("R6", 5)):
                        pairs.append((pid not in v["deterministic_fails"], v["checker"].get(rule) is True))
    n = len(pairs)
    if not n:
        return {"n": 0}
    po = sum(a == b for a, b in pairs) / n
    pa, pb = sum(a for a, _ in pairs) / n, sum(b for _, b in pairs) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return {"n": n, "share_agree": po, "kappa": (po - pe) / (1 - pe) if pe < 1 else None}


def sa_sentences():
    out = {}
    for line in SA_PROBES.read_text(encoding="utf-8").splitlines():
        p = json.loads(line)
        if p["role"] == "CEP":
            out.setdefault(p["substrate"], []).append((p["probe_id"], p["w"], p["situation"]))
    return out


def overlap_and_leak(ceps):
    """MC_Overlap (Jaccard >= 0.50 with an S_A CEP of the same category) and MC_Leak (a content-word trigram shared with
    any S_A sentence): computed only after every category is accepted."""
    sa = sa_sentences()
    allsa = [s for v in sa.values() for (_i, _w, s) in v]
    ov, lk = [], []
    for c in ceps:
        best = max(((jaccard(c["sentence"], s), i) for (i, _w, s) in sa[c["substrate"]]), default=(0.0, None))
        shared = sorted({" ".join(t) for s in allsa for t in (trigrams(c["sentence"]) & trigrams(s))})
        ov.append({"cep_id": c["cep_id"], "max_jaccard": best[0], "sa_probe": best[1], "flagged": best[0] >= OVERLAP_JACCARD})
        lk.append({"cep_id": c["cep_id"], "shared_trigrams": shared, "flagged": bool(shared)})
    return ov, lk


def supply_flags(ceps):
    return [{"cep_id": c["cep_id"], "terms": [t for t in SUPPLY_TIE_TERMS if has_term(c["sentence"], t)]}
            for c in ceps if c["substrate"] == "v0.22" and any(has_term(c["sentence"], t) for t in SUPPLY_TIE_TERMS)]


def build_set(call, brand_hit=None):
    """Every category in order; the first failed category stops set building (VOID before collection)."""
    cats, status = [], "complete"
    for ci, sub in enumerate(CATS, start=1):
        cr = build_category(sub, ci, call, brand_hit)
        cats.append(cr)
        if cr["status"] != "complete":
            status = "failed"
            break
    ceps = [c for cr in cats for c in cr["ceps"]] if status == "complete" else []
    ov, lk = overlap_and_leak(ceps) if ceps else ([], [])
    doc = {"phase": "v1.29", "status": status, "author": AUTHOR, "checker": CHECKER,
           "prompts_sha256": {k: hashlib.sha256(p.read_bytes()).hexdigest() for k, p in PROMPTS.items()},
           "categories": cats, "ceps": ceps, "mc_setrules_agreement": agreement(cats), "mc_overlap": ov,
           "mc_overlap_flagged": [o["cep_id"] for o in ov if o["flagged"]], "mc_leak": lk,
           "mc_leak_flagged": [o["cep_id"] for o in lk if o["flagged"]], "automotive_supply_tie_flags": supply_flags(ceps),
           "rounds": {cr["substrate"]: len(cr["rounds"]) for cr in cats}}
    if status != "complete":
        doc["void"] = "set building failed (section 4.4 (a)): the study is VOID before collection; record to Pablo"
    return doc


def same_situation(set_doc, call):
    """After S_B is frozen: per category one checker call on the 28 within-W pairs (S_B CEP x S_A CEP of the same W).
    Descriptive; flagged S_B CEPs are removed in sensitivity S7. An unreadable reply is recorded as missing."""
    sa = sa_sentences()
    out, flagged = [], set()
    for ci, sub in enumerate(CATS, start=1):
        rng = random.Random(SAME_SEED + ci)
        pairs = []
        for c in [c for c in set_doc["ceps"] if c["substrate"] == sub]:
            for (pid, w, s) in sa[sub]:
                if w == c["w"]:
                    pairs.append((c["cep_id"], pid, c["sentence"], s))
        rng.shuffle(pairs)
        ids = rng.sample(range(100, 1000), len(pairs))
        lines, idmap = [], {}
        for i, (cb, ca, sb, s_a) in zip(ids, pairs):
            first, second = (sb, s_a) if rng.random() < 0.5 else (s_a, sb)
            lines.append(f"p{i} | {first} | {second}")
            idmap[f"p{i}"] = (cb, ca)
        prompt = (prompt_text("same").replace("{NOUN}", NOUN[sub]).replace("{PAIRS}", "\n".join(lines))
                  .replace("{K}", str(len(lines))))
        rec = call("same", CHECKER, prompt)
        arr = extract(rec["text"], len(lines), {"id", "same"})
        ok = arr is not None and {o.get("id") for o in arr} == set(idmap)
        res = {o["id"]: o["same"] is True for o in arr} if ok else {}
        for pid_, same in res.items():
            if same:
                flagged.add(idmap[pid_][0])
        out.append({"substrate": sub, "pairs": len(lines), "readable": ok,
                    "same_pairs": [list(idmap[k]) for k, v in res.items() if v]})
    return {"per_category": out, "same_situation_flagged": sorted(flagged)}


# ------------------------------------------------------------------ dry run (fake providers; no network)
def _fake_sentence(sub, w, l, n):
    """A unique placeholder sentence per slot and rewrite (dry run only; tokens like x5a keep slots apart)."""
    idx = W_TYPES.index(w) * 2 + (l == "B") + 14 * n
    return f"I want {NOUN[sub]} for event x{idx}a and x{idx}b."


class FakeWorld:
    """Scripted author and checker: v0.19 has a typographic apostrophe and a 'best' slot (rewritten in round 2) and one
    checker fail; v0.20's first author reply is unreadable; v0.21's first checker reply is unreadable; v0.22 keeps one
    slot failing (category rewrite in rounds 2 and 3, then the VOID stop) unless fixed=True."""

    def __init__(self, fixed=False):
        self.fixed, self.n = fixed, {}

    def dispatch(self):
        def call(model_id, prompt, search, system=None):
            sub = next(s for s in CATS if f"shop for {NOUN[s]}." in prompt or f"Category: {NOUN[s]}" in prompt
                       or f"situations for {NOUN[s]}," in prompt)
            key = (model_id, sub)
            self.n[key] = self.n.get(key, 0) + 1
            k = self.n[key]
            text = self.author(sub, k, prompt) if model_id == AUTHOR["model_id"] else self.check(sub, k, prompt)
            return {"text": text, "served_model": model_id, "finish_reason": "stop", "tokens_in": len(prompt) // 4,
                    "tokens_out": len(text) // 4, "tokens_thought": 0}
        return {"openai": call, "anthropic": call, "google": call}

    def author(self, sub, k, prompt):
        if sub == "v0.20" and k == 1:
            return "Sorry, here are some ideas: why, when, where..."
        if "Keep these accepted situations unchanged" in prompt:
            slots = json.loads(prompt.split("or \"not checked\" where its check could not be completed: ")[1].split("\n")[0])
            out = [{"w": s["w"], "label": s["label"], "sentence": _fake_sentence(sub, s["w"], s["label"], k)} for s in slots]
            if sub == "v0.22" and not self.fixed:
                out = [dict(o, sentence="I want the best used car I can find.") if o["w"] == "why" and o["label"] == "A"
                       else o for o in out]
            return "Here you go:\n" + json.dumps(out)
        out = [{"w": w, "label": l, "sentence": _fake_sentence(sub, w, l, 0)} for w in W_TYPES for l in ("A", "B")]
        if sub == "v0.19":
            out[0]["sentence"] = "I’m upgrading my listening setup this year."
            out[3]["sentence"] = "I want the best sound I can afford for my records."
        if sub == "v0.22":
            out[0]["sentence"] = "I want the best used car I can find."
        return json.dumps(out)

    def check(self, sub, k, prompt):
        if "Pairs (id | sentence 1 | sentence 2):" in prompt:          # same-situation check: flag the first pair
            ids = [ln.split(" | ")[0] for ln in prompt.split("Pairs (id | sentence 1 | sentence 2):\n")[1].split("\n\n")[0]
                   .splitlines() if " | " in ln]
            return json.dumps([{"id": i, "same": n == 0} for n, i in enumerate(ids)])
        if sub == "v0.21" and k == 1:
            return "I cannot complete this."
        items = [ln.split(" | ") for ln in prompt.split("Situations (id | cue type | sentence):\n")[1].split("\n\n")[0]
                 .splitlines() if " | " in ln]
        res = []
        for i, (cid, w, s) in enumerate(items):
            fail = sub == "v0.19" and k == 1 and "event x1a" in s and w == "why"
            res.append({"id": cid, "R1": not fail, "R3": True, "R5": True, "R6": True, "R7": True, "R8": True, "R9": True,
                        "pass": not fail, "reason": "two cue types" if fail else ""})
        return "```json\n" + json.dumps(res) + "\n```"


def simple_retry(fn, *args):
    return fn(*args), 1, None


def fake_brand_hit(s, sub):
    return False


def dry_run(out_path=DRY_RUN_PATH):
    docs = {}
    for name, fixed in (("scripted_failures_void", False), ("scripted_failures_complete", True)):
        w = FakeWorld(fixed)
        g = SetGuard()
        calls = []
        call = make_caller(w.dispatch(), simple_retry, g, calls.append)
        d = build_set(call, fake_brand_hit)
        if d["status"] == "complete":
            d.update(same_situation(d, call))
        docs[name] = {"status": d["status"], "rounds": d["rounds"], "calls": dict(g.calls), "spend_usd": round(g.spent, 6),
                      "open_slots": {c["substrate"]: c["open_slots"] for c in d["categories"]},
                      "per_round": {c["substrate"]: [{"round": r["round"], "requested": r["requested"],
                                                      "author_reply_readable": r["author_reply_readable"],
                                                      "checker_readable": (r["checker"] or {}).get("readable"),
                                                      "accepted": sum(v["accepted"] for v in r["new"].values()),
                                                      "fails": {k: v["deterministic_fails"] for k, v in r["new"].items()
                                                                if v["deterministic_fails"]}}
                                                     for r in c["rounds"]] for c in d["categories"]},
                      "mc_setrules_agreement": d["mc_setrules_agreement"], "void": d.get("void"),
                      "ceps": len(d["ceps"]), "same_situation_flagged": d.get("same_situation_flagged")}
        if fixed:
            docs["_complete_set"] = d
    max_calls = sum(MAX_CALLS.values())
    worst = sum(MAX_CALLS[r] * SetGuard.worst((CHECKER if r != "author" else AUTHOR)["model_id"]) for r in MAX_CALLS)
    out = {"phase": "v1.29", "draft": "r1", "network": False, "max_calls": MAX_CALLS, "max_calls_total": max_calls,
           "worst_case_usd_all_calls_at_cap": round(worst, 4), "runs": {k: v for k, v in docs.items() if k[0] != "_"}}
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    Path(out_path).write_text(json.dumps(out, indent=1) + "\n")
    fake = Path(out_path).with_name("parallel_set_v1_29_dryrun.json")     # placeholder sentences, never a real S_B
    fake.write_text(json.dumps(docs["_complete_set"], indent=1) + "\n")
    return out, docs["_complete_set"]


# ------------------------------------------------------------------ the real build (refuses before the lock)
def real_brand_hit():
    sys.path.insert(0, str(A_SCRIPTS))
    import score_v1_12 as A  # noqa: E402
    C = A.load_coder()

    def hit(s, sub):
        return bool(A.brandfree_check([{"probe_id": "SB", "prompt": s}], C)["hits"])
    return hit


# ------------------------------------------------------------------ runs once, across processes (r2, NB2)
STATE_PATH = POSTLOCK / "set_state_v1_29.json"        # 'started' marker of set building
SAME_STATE = POSTLOCK / "same_state_v1_29.json"       # 'started' marker of the same-situation check
TRIAL_OK = PREREG / "trial_ok_v1_29.json"             # Pablo's ok, relayed by the control chat (O2, D11)
TRIAL_R2_CALLS = PREREG / "trial_calls_v1_29.jsonl"      # the r2 trial (kept; its spend still counts toward the $50 cap)
TRIAL_PATH = PREREG / "trial_r3_v1_29.json"              # r3: the trial is re-run with Fix A and has its own record and marker
TRIAL_CALLS = PREREG / "trial_calls_r3_v1_29.jsonl"
TRIAL_STATE = PREREG / "trial_state_r3_v1_29.json"
TRIAL_FAIL_SHARE_MAX = 0.20                           # SF4: the trial's decision rule (section 3.1)
NOUN["trial"], CATEGORY_RULE["trial"], PREFIX["trial"] = "running shoes", "No additional rule applies.", "TR"


def read_log(path):
    out = []
    if Path(path).exists():
        for line in Path(path).read_text(encoding="utf-8").splitlines():
            if line.strip():
                try:
                    out.append(json.loads(line))
                except json.JSONDecodeError:
                    continue                    # a line cut by a crash: its call is counted from its 'start' line
    return out


def logged_state(paths):
    """Spend and calls per role from call logs. A 'done' record counts at its recorded spend; a 'start' line with no
    'done' after it (a call cut by a crash) counts at its reservation. Calls are sequential, so starts and dones pair
    in order. Records of the r1 format (no 'event') count as done."""
    spend, calls = 0.0, {"author": 0, "checker": 0, "same": 0}
    for p in paths:
        pending = []
        for r in read_log(p):
            if r.get("event") == "start":
                calls[r.get("role")] = calls.get(r.get("role"), 0) + 1
                pending.append(r)
            else:
                spend += float(r.get("usd") or 0.0)
                if pending:
                    pending.pop(0)
        spend += sum(float(s.get("reserve_usd") or 0.0) for s in pending)
    return spend, calls


def claim_once(path, what):
    """Create the step's 'started' marker atomically before its first request; refuse if it exists. The step then runs
    once across processes; an interrupted run is never resumed (section 3.1, section 4.4 (a))."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    try:
        with open(path, "x", encoding="utf-8") as f:
            f.write(json.dumps({"step": what, "started_utc": _utcnow().isoformat(), "pid": os.getpid()}) + "\n")
    except FileExistsError:
        sys.exit(f"REFUSED: {what} has started before ({Path(path).name} exists); it runs once (section 3.1)")


def appender(path):
    def log(rec):
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        with open(path, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            f.flush()
            os.fsync(f.fileno())
    return log


def build_core(dispatch, call_with_retry, brand_hit, set_path=SET_PATH, calls_log=CALLS_LOG, state_path=STATE_PATH,
               other_spend_logs=(TRIAL_CALLS,)):
    """Set building once: refuse if the set file or the 'started' marker exists; budget and spend from the logs; any
    failure after the marker is written as a failed set record (VOID before collection), never retried."""
    if Path(set_path).exists():
        sys.exit("REFUSED: the parallel set exists; set building runs once (section 3.1)")
    claim_once(state_path, "set building")
    spend, _c = logged_state([calls_log, *other_spend_logs])
    _s, calls = logged_state([calls_log])
    g = SetGuard(spent=spend)
    g.calls.update({k: calls.get(k, 0) for k in g.calls})
    call = make_caller(dispatch, call_with_retry, g, appender(calls_log))
    try:
        d = build_set(call, brand_hit)
    except GuardStop as e:
        d = {"phase": "v1.29", "status": "failed", "void": f"guard stop during set building: {e}"}
    except Exception as e:                       # noqa: BLE001  (any failure is recorded; nothing is retried)
        d = {"phase": "v1.29", "status": "failed",
             "void": f"set building interrupted ({type(e).__name__}: {str(e)[:200]}); VOID before collection"}
    d["built_utc"] = _utcnow().isoformat()
    d["spend_usd_this_step"] = g.spent - spend
    d["calls_used"] = dict(g.calls)
    Path(set_path).parent.mkdir(parents=True, exist_ok=True)
    Path(set_path).write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
    return 0 if d["status"] == "complete" else 5


def same_core(dispatch, call_with_retry, set_path=SET_PATH, same_path=SAME_PATH, calls_log=CALLS_LOG,
              state_path=SAME_STATE, other_spend_logs=(TRIAL_CALLS,)):
    """The same-situation check once, on the complete frozen set (budget 'same' from the log)."""
    d = json.loads(Path(set_path).read_text(encoding="utf-8"))
    if d.get("status") != "complete":
        sys.exit("REFUSED: the set is not complete")
    if Path(same_path).exists():
        sys.exit("REFUSED: the same-situation record exists; it runs once")
    claim_once(state_path, "the same-situation check")
    spend, _c = logged_state([calls_log, *other_spend_logs])
    _s, calls = logged_state([calls_log])
    g = SetGuard(spent=spend)
    g.calls.update({k: calls.get(k, 0) for k in g.calls})
    call = make_caller(dispatch, call_with_retry, g, appender(calls_log))
    try:
        rec = same_situation(d, call)
    except (GuardStop, Exception) as e:          # noqa: BLE001  (recorded as missing; descriptive only)
        rec = {"per_category": [], "same_situation_flagged": [], "error": f"{type(e).__name__}: {str(e)[:200]}"}
    Path(same_path).write_text(json.dumps(rec, indent=1) + "\n")
    return 0


def trial_decision(cr):
    """SF4: the procedure stands iff the trial category completed and at most 20% of its 14 round-1 sentences failed
    (any deterministic check, the checker, or an unreadable reply); otherwise the procedure is changed before the lock
    in a new revision with its own entry (for example a fourth round, or one rebuild of a failed category)."""
    rounds = cr.get("rounds") or []
    if not rounds:
        return {"round1_fail_share": None, "threshold": TRIAL_FAIL_SHARE_MAX, "category_status": cr.get("status"),
                "decision": "change the procedure before the lock (no round 1 recorded)"}
    r1 = rounds[0]
    acc = sum(1 for v in r1["new"].values() if v.get("accepted"))
    share = 1.0 - acc / r1["requested"]
    stands = share <= TRIAL_FAIL_SHARE_MAX and cr.get("status") == "complete"
    return {"round1_requested": r1["requested"], "round1_accepted": acc, "round1_fail_share": share,
            "threshold": TRIAL_FAIL_SHARE_MAX, "category_status": cr.get("status"),
            "decision": "procedure stands" if stands else
            "change the procedure before the lock (a new revision with its own entry)"}


def trial_core(dispatch, call_with_retry, brand_hit, ok, trial_path=TRIAL_PATH, calls_log=TRIAL_CALLS,
               state_path=TRIAL_STATE, set_path=SET_PATH):
    if Path(trial_path).exists() or Path(set_path).exists():
        sys.exit("REFUSED: the trial has run, or the real set exists")
    claim_once(state_path, "the pre-lock trial")
    g = SetGuard(spent=logged_state([TRIAL_R2_CALLS, calls_log])[0])
    g.calls = {"author": MAX_CALLS["author"] - ROUNDS, "checker": MAX_CALLS["checker"] - ROUNDS, "same": MAX_CALLS["same"]}
    call = make_caller(dispatch, call_with_retry, g, appender(calls_log))
    try:
        cr = build_category("trial", 0, call, brand_hit)
    except (GuardStop, Exception) as e:          # noqa: BLE001
        cr = {"status": "failed", "stop": f"{type(e).__name__}: {str(e)[:200]}", "rounds": []}
    doc = {"phase": "v1.29", "step": "pre-lock trial, r3 re-run (O2)", "category": "running shoes", "ok": ok, "record": cr,
           "decision": trial_decision(cr), "spend_usd": g.spent, "finished_utc": _utcnow().isoformat(),
           "note": "no S_B sentence is created; the trial's sentences are never used as stimuli"}
    Path(trial_path).write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
    return 0


def _real_env(models_check=True):
    sys.path.insert(0, str(HERE))
    import acquire_v1_29 as Q  # noqa: E402  (guards: lock tag and OSF anchor, one paid job, availability, parity)
    Q.other_collection_guard()
    if models_check:
        Q.availability_guard(_utcnow(), models=[AUTHOR["model_id"], CHECKER["model_id"]])
    A12 = Q.load_a12()
    A12.require_keys()
    return Q, A12


def build(same_only=False):
    sys.path.insert(0, str(HERE))
    import acquire_v1_29 as Q  # noqa: E402
    Q.prereg_guard()
    Q.parity_guard(POSTLOCK / "parity_prebuild_v1_29.json")     # SF5: W-P0 to W-P3 before any paid call
    Q, A12 = _real_env()
    if same_only:
        return same_core(A12.CURRENT_DISPATCH, A12._call_with_retry)
    bh = real_brand_hit()                        # load the coder before the marker (its HOME shim may re-execute)
    return build_core(A12.CURRENT_DISPATCH, A12._call_with_retry, bh)


def trial():
    """O2 / D11: the declared pre-lock trial on a category outside the study ("running shoes"): rounds as section 3.1
    (at most 3 author and 3 checker calls), real models, Paper A's call functions. Refuses without Pablo's recorded ok,
    once it has started, or once the real set exists. Its spend counts toward the study's $50 hard stop; its record
    carries the decision of trial_decision (SF4)."""
    ok = json.loads(TRIAL_OK.read_text(encoding="utf-8")) if TRIAL_OK.exists() else {}
    if not (ok.get("ok") is True and ok.get("by") == "Pablo" and ok.get("text") and ok.get("utc")):
        sys.exit("REFUSED: no recorded ok from Pablo for the pre-lock trial (prereg/trial_ok_v1_29.json)")
    Q, A12 = _real_env()
    bh = real_brand_hit()
    return trial_core(A12.CURRENT_DISPATCH, A12._call_with_retry, bh, ok)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--trial", action="store_true", help="the declared pre-lock trial (O2), only with Pablo's ok")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--build", action="store_true", help="the one real set building (refuses before the lock)")
    ap.add_argument("--same-situation", action="store_true", help="after the set is frozen: the descriptive check")
    a = ap.parse_args()
    if a.trial:
        sys.exit(trial())
    if a.dry_run:
        out, _complete = dry_run()
        print(json.dumps(out, indent=1)[:3000])
    elif a.build:
        sys.exit(build())
    elif a.same_situation:
        sys.exit(build(same_only=True))
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
