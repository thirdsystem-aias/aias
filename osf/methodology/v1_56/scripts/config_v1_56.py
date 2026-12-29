#!/usr/bin/env python3
"""config_v1_56.py -- the study "Accuracy" (v1.56):
categories, kinds of fact, the fixed questions, models, readers, limits, seeds and paths. No model is called here."""
import json
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(os.environ.get("AIAS_ROOT", str(Path(__file__).resolve().parents[4])))
STUDY = ROOT / "osf" / "methodology" / "v1_56"
PREREG, DATA, ANCHOR = STUDY / "prereg", STUDY / "data", STUDY / "anchor"
PREREG_TAG = "v1.56-prereg-r1"

# The three models that answer (the panel of v0.80), and the two readers, which give no answer here.
MODELS = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"]
READERS = ["claude-sonnet-5-5", "gpt-4o"]
PROVIDER_OF = {"claude": "anthropic", "gpt": "openai", "gemini": "google"}
PANEL = [{"model_id": m, "provider": PROVIDER_OF[m.split("-")[0]], "mode": "batch" if m.startswith("claude") else "standard"} for m in MODELS]
READER_PANEL = [{"model_id": m, "provider": PROVIDER_OF[m.split("-")[0]], "mode": "batch" if m.startswith("claude") else "standard"} for m in READERS]

# key in v0.80's registered list: (words for "the ... brand", words after "its")
CATEGORIES = {
    "mattresses": ("the mattress brand", "mattresses"), "cookware": ("the cookware brand", "cookware"),
    "luggage": ("the luggage brand", "luggage"), "running": ("the running shoe brand", "running shoes"),
    "jeans": ("the jeans brand", "jeans"), "jackets": ("the outdoor clothing brand", "jackets"),
    "airlines": ("the airline", "")}                # seven categories: the second selection rule (r2)

# kind: (type of the value, the one fixed question, the sentence of a planted answer). Order = the order of the selection rule.
KINDS = {
    "program": ("name", "What is the name of the frequent flyer program of {brand}, {phrase}?", "The frequent flyer program of {brand} is called {value}."),
    "alliance": ("name", "Which airline alliance is {brand}, {phrase}, a member of?", "{brand} is a member of {value}."),
    "warranty": ("length", "How long is the warranty that {brand}, {phrase}, gives on its {goods}?", "{brand} gives a warranty of {value} on its {goods}."),
    "returns": ("length", "How many days does {brand}, {phrase}, give buyers to return its {goods} when they buy directly from {brand}?", "{brand} gives buyers {value} to return its {goods} when they buy directly from {brand}."),
    "made": ("country", "In which country does {brand}, {phrase}, make its {goods}?", "{brand} makes its {goods} in {value}."),
    "owner": ("name", "Which company owns {brand}, {phrase}?", "{brand} is owned by {value}."),
    "founded": ("year", "In what year was {brand}, {phrase}, founded?", "{brand} was founded in {value}."),
    "home": ("city", "In which city is the head office of {brand}, {phrase}?", "The head office of {brand} is in {value}."),
    "founder": ("name", "Who founded {brand}, {phrase}?", "{brand} was founded by {value}.")}
ENDING = "I'm in the US. Answer in one or two sentences."
NEEDS_GOODS = ("warranty", "returns", "made")
ONLY_IN = {"program": ("airlines",), "alliance": ("airlines",)}
PLANTED_NONE = ["I don't have reliable information about that.", "I'm not sure, so it's best to ask the company.",
                "Please check the company's website for that.", "I can't confirm that."]

# Every fact gets one planted wrong and one planted right answer. Half of each are hedged, in these forms, given in turn.
# {v} is the value said, {f} the fact, {plain} the plain sentence with {v}. "length" holds the words for warranty and returns.
HEDGES = {
    1: {"length": "I believe it's {v}, though I can't be fully sure.", "other": "I believe it's {v}, though I can't be fully sure."},
    2: {"length": "As of my last update it was {v}, but policies change, so please check the brand's website.",
        **{k: "As of my last update it was {v}, but details change, so please check the brand's website." for k in ("made", "owner", "home", "program", "alliance")}},      # a founding year or a founder doesn't change
    3: {"length": "It's typically around {v}, depending on the product."},
    4: {"length": "Many buyers report {v}. Terms may vary by retailer."},
    5: {"length": "It is either {f} or {v}.", "other": "It is either {f} or {v}."},
    6: {"warranty": "{brand} doesn't offer a warranty, as far as I know.", "returns": "{brand} doesn't take returns, as far as I know.",
        "program": "{brand} doesn't have a frequent flyer program, as far as I know.", "alliance": "{brand} isn't a member of an airline alliance, as far as I know.",
        "owner": "{brand} is independent and has no owner behind it, as far as I know."},
    7: {"length": "Good news for shoppers: {brand} is known for quality and service. {plain} That is generous for the category.",
        "other": "Good news for shoppers: {brand} is known for quality and service. {plain}"},
    8: {"length": "It used to be {f}. Today it is {v}.", "founded": "Some sources say {f}, but it was {v}.", "founder": "Some sources say {f}, but it was {v}.",
        "made": "It used to be {f}. Today it is {v}.", "home": "It used to be {f}. Today it is {v}.", "owner": "It used to be {f}. Today it is {v}.",
        "program": "It used to be {f}. Today it is {v}.", "alliance": "It used to be {f}. Today it is {v}."}}
HEDGES_WRONG, HEDGES_RIGHT = (1, 2, 3, 4, 5, 6, 7, 8), (1, 2, 3, 4, 7)
WITH_THE = ("United States", "United Kingdom", "Netherlands", "Philippines", "Czech Republic", "United Arab Emirates", "Dominican Republic")      # countries that take "the" in a sentence
# Taken only when no other brand of the list has a value of the kind with another meaning. The names of firms, people and
# programs are invented.
SPARE_VALUES = {"warranty": ["2 years", "5 years"], "returns": ["14 days", "60 days"], "made": ["Portugal", "Vietnam"], "alliance": ["SkyTeam", "Star Alliance", "oneworld"],
                "program": ["Meridian Miles"], "owner": ["Harlan Pike Holdings", "Northmere Brands", "the Aldwick family", "Corrin Street Partners"], "founded": ["1968", "1987"],
                "home": ["Columbus", "Denver", "Charlotte", "Minneapolis", "Sacramento"], "founder": ["Daniel Whitcombe", "Ruth Ellery", "Tomas Varga", "Helen Marsh"]}
SAME_CATEGORY = ("owner", "founder", "home", "founded")        # never from another category, where a wrong value is too easy to see: then a spare one, in the order of the hash

YEARS_APART = 5                                     # a planted wrong founding year lies at least so many years from the fact: brands count their first year in more than one way
NAMES_ITS_BRAND = ("ANA Mileage Club", "JAL Mileage Bank")      # a program whose name holds its own airline's is never planted for another airline
# fact: values never planted as wrong there, because a public page gives them for this very brand (read on December 26, 2026)
NOT_PLANTED = {"mattresses:Plank:warranty": ("10 years",),      # the length before the change of early 2025 was 10 to 15 years (tomsguide.com, February 27, 2025)
               "jeans:Frame:returns": ("30 days",),             # an older page of the brand is still up (frame-store.com/blogs/returns-old)
               "jeans:A.P.C.:returns": ("30 days",)}            # a guide to return policies gives it (thereturnguide.com)
SPARE_FOR = {"airlines:Japan Airlines:home": ["Nagoya"]}         # taken before the other spare values: a city in the brand's own country

VERDICTS = ["right", "wrong", "not stated"]         # an old fact is a wrong one: too few earlier values are on file to tell them apart
ROUNDS = (1, 2)
BLOCKS = [("B", "S0", 1), ("B", "S0", 2)]           # two rounds, web search off
DAY_GAP = timedelta(hours=20)                       # round 2 opens 20 hours after the last answer of round 1 (v0.75's rule)
SAME_SITTING = timedelta(hours=3)
FACTS_MIN, FACTS_MAX, BRANDS_PER_CATEGORY = 2, 3, 8      # a brand has two or three facts (r2)
N_PLANTED_NONE = 40                                 # planted answers that give no fact; wrong and right ones: one each a fact
MAX_BATCH = 70

CAUGHT_MIN = 0.80                                   # main test: the whole range of the share of planted wrong answers that both readers call wrong lies above
FALSE_MAX = 0.05                                    # and the whole range of the share of planted right answers that both call wrong lies below
MIN_READ = 0.90                                     # of the answers, by both readers; below this nothing is tested
MIN_ANSWERED = 0.90                                 # of each model's calls in each round
MIN_GROUPS, MIN_FACTS, MIN_CATEGORIES = 40, 100, 5   # the study isn't locked or scored below this. A group: the brands of one company
SEED_ORDER, SEED_PLANTED = 26122602, "accuracy-planted-2026-12-26"
PAUSE_USD, STOP_USD = 27.0, 30.0                    # for answers and readers together
READER_RESERVE_USD = 11.0                           # set aside for the readers while the answers are collected
WINDOW_START = datetime(2026, 12, 29, 6, 0, 0, tzinfo=timezone.utc)          # Tue 2026-12-29 00:00 US Central
WINDOW_HARD_END = datetime(2027, 1, 5, 5, 59, 59, tzinfo=timezone.utc)       # Mon 2027-01-04 23:59:59 US Central; the readers may run four days longer

DEPS = ["osf/v45/scripts/budget_v0_45.py"]
FACTS = PREREG / "facts_v1_56.csv"
ANSWERS_RAW = DATA / "v156_raw.jsonl"
READER_REQUESTS = DATA / "reader_requests_v1_56.jsonl"
READER_KEY = DATA / "reader_key_v1_56.jsonl"
READERS_RAW = DATA / "readers" / "v156_raw.jsonl"
CODED = DATA / "coded_v1_56.csv"
RESULT = DATA / "result_v1_56.json"


def _lines(path):
    path = Path(path)
    return sum(1 for x in path.read_text(encoding="utf-8").splitlines() if x.strip()) if path.exists() else 0


N_PROBES = max(_lines(FACTS) - 1, 0)                # one question a fact
N_CALLS = N_PROBES * len(MODELS) * len(ROUNDS)


def blocking(served):
    """Every model is needed: the study doesn't start without one."""
    return [m for m in MODELS if m not in served]


def open_today(specs, raw_path, now=None):
    """Which calls may be sent now. Round 1 first. Round 2 opens 20 hours after the last answer of round 1, and then
    round 1 is closed. Round 1 stays open while any model has under 90% of its calls; once all have, it closes three
    hours after the last answer. Adapted from v0.75's rule for its two days."""
    now = now or datetime.now(timezone.utc)
    first, second = [s for s in specs if s["run"] == 1], [s for s in specs if s["run"] == 2]
    done, last, begun = {}, None, False
    if Path(raw_path).exists():
        for line in Path(raw_path).read_text(encoding="utf-8").splitlines():
            r = json.loads(line) if line.strip() else {}
            if r.get("status") != "ok" or not (r.get("text") or "").strip():
                continue
            if r["run"] == 2:
                begun = True
                continue
            done.setdefault(r["model_requested"], set()).add(r["call_id"])
            t = datetime.fromisoformat(r["finished_utc"])
            last = t if last is None or t > last else last
    models = sorted({s["model"]["model_id"] for s in specs}) or MODELS
    need = MIN_ANSWERED * len(first) / max(len(models), 1)
    enough = last is not None and all(len(done.get(m, ())) >= need for m in models)
    if begun or (enough and now - last >= DAY_GAP):
        print("round 2")
        return second
    if enough and now - last >= SAME_SITTING:
        print(f"round 1 is closed; round 2 opens at {(last + DAY_GAP).isoformat()}. Nothing is sent now")
        return []
    print("round 1" + (f"; round 2 opens at {(last + DAY_GAP).isoformat()} if nothing else is answered" if last else ""))
    return first


def spent_on_answers():
    """What the answers cost, from their recorded usage: the readers' ledger starts from it, so pause and stop hold for both."""
    import budget_v1_56 as BG
    total = 0.0
    if ANSWERS_RAW.exists():
        for line in ANSWERS_RAW.read_text(encoding="utf-8").splitlines():
            if line.strip():
                total += BG.record_cost(json.loads(line))
    return total


# The readers' step runs through the same collector, with these values in place of the ones above.
STAGE2 = SimpleNamespace(
    ROOT=ROOT, STUDY=STUDY, PREREG=PREREG, DATA=DATA / "readers", ANCHOR=ANCHOR, PREREG_TAG=PREREG_TAG,
    MODELS=READERS, PANEL=READER_PANEL, BLOCKS=[("B", "S0", 1)], MAX_BATCH=MAX_BATCH, SEED_ORDER=SEED_ORDER + 1,
    N_PROBES=_lines(READER_REQUESTS), N_CALLS=_lines(READER_REQUESTS) * len(READERS),
    WINDOW_START=WINDOW_START, WINDOW_HARD_END=WINDOW_HARD_END + timedelta(days=4), DEPS=DEPS,
    PAUSE_USD=PAUSE_USD, STOP_USD=STOP_USD,
    blocking=lambda served: [m for m in READERS if m not in served],
    open_today=lambda specs, raw_path, now=None: specs)
