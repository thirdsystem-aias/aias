#!/usr/bin/env python3
"""config_v0_75.py -- how much does a brand's score depend on the questions: panel, categories, question grid, bars, seeds and paths."""
import json
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT", str(Path(__file__).resolve().parents[3])))
STUDY = ROOT / "osf" / "v75"
PREREG, DATA, ANCHOR = STUDY / "prereg", STUDY / "data", STUDY / "anchor"
PREREG_TAG = "v0.75-prereg-r1"

MODELS = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"]
PROVIDER_OF = {"claude": "anthropic", "gpt": "openai", "gemini": "google"}
PANEL = [{"model_id": m, "provider": PROVIDER_OF[m.split("-")[0]], "mode": "batch" if m.startswith("claude") else "standard"} for m in MODELS]

# category: (label, what is asked for, the field in "don't know much about ...")
CATEGORIES = {"v0.20": ("skincare", "skincare brands", "skincare"), "v0.21": ("makeup", "makeup brands", "makeup"),
              "v0.23": ("premium spirits", "premium spirits brands", "premium spirits"), "HOT": ("hotels", "hotel chains", "hotels"),
              "INS": ("car insurance", "car insurance companies", "car insurance")}

# The grid: five parts, the same words in every category. 4 x 3 x 3 x 3 x 3 = 324 questions, of which a fraction is drawn (build_questions_v0_75.py)
GRID = {"need": ["quality", "a name I can trust", "that I can find it in any state", "that it isn't what everybody else picks"],
        "occasion": ["I need to choose this week.", "I'm in no hurry and I'm comparing options.", "The last one I chose let me down."],
        "budget": ["I want to keep the cost low", "I'd like to stay at a middle price", "I'm ready to pay more for something better"],
        "buyer": ["I live in the US and don't know much about {field}.", "I live in the US and I'm in my thirties.", "I live in the US and I'm in my sixties."],
        "form": ["Which {what} would you recommend?", "What are the best {what} for me?", "Which {what} should I look at first?"]}
SENTENCE = "{buyer} {occasion} {budget}, and what matters most to me is {need}. {form} Name several."
FACTORS = list(GRID)
CONSUMER, SERVICES = ("v0.20", "v0.21", "v0.23"), ("HOT", "INS")
N_BANK, N_SIX = 36, 6                              # questions a category: drawn from the grid, and the program's own six
RUNS = 3
DAY_ONE, DAY_TWO = (1, 2), (3,)                    # runs 1 and 2 on the first day, run 3 on the second
SAME_SITTING = timedelta(hours=3)                  # once day one is good enough, it takes no more calls after this pause, so that a late retry can't delay day two
DAY_GAP = timedelta(hours=20)                      # the second day opens this long after the last answer of the first
BLOCKS = [("B", "S0", r) for r in range(1, RUNS + 1)]
N_PROBES = len(CATEGORIES) * (N_BANK + N_SIX)      # 210
N_CALLS = N_PROBES * RUNS * len(MODELS)            # 1,890
MAX_BATCH = 70

MIN_ANSWERED = 0.90                                # of each model's calls, else UNDETERMINED
MIN_RUNS = 2                                       # a question counts if every model answered it at least twice
MIN_BANK, MIN_CATEGORIES = 30, 4                   # a category needs 30 of its 36 questions and all six of the current ones
SIZES = (6, 12, 24)                                # numbers of questions for which reliability, margins and gaps are given
Z = 1.959964
RELIABLE, UNRELIABLE = 0.70, 0.50                  # H_Six
LOSS, P_TYPICAL, P_ODD = 0.05, 0.10, 0.025         # H_Typical
TRANSFER, TRANSFER_LOW = 0.90, 0.80                # H_Transfer
POINT = 0.01                                       # shares are printed in whole points
PRESENCE_POINTS = 200 / 3                          # recognition is a third of Presence and doesn't depend on these questions
SEED_GRID, SEED_ORDER, SEED_SIX, SEED_COVER = 297001, 297002, 297010, 297020
DRAWS = 5000
PAUSE_USD, STOP_USD = 75.0, 95.0
WINDOW_START = datetime(2026, 12, 24, 0, 0, 0, tzinfo=timezone.utc)
WINDOW_HARD_END = datetime(2027, 1, 25, 5, 59, 59, tzinfo=timezone.utc)      # Sun 2027-01-24 23:59:59 US Central

DEPS = ["osf/v45/scripts/budget_v0_45.py", "osf/v45/prereg/probes_v0_45.jsonl"]
CLOSED = {"Esurance"}                              # no new policies: in no test
LEAVING = {"Sentry Insurance"}                     # car insurance is sold under another name: in no test
AGENCY = {"Eucerin", "Jack Daniel's", "Choice Hotels", "IHG", "Nationwide"}      # agency work, past or present (section 8)
SUPPLY = {"IHG", "Hilton", "Marriott"}             # products or services of the author's employer's group used by the brand's company


def blocking(served):
    """Every model is needed: the study doesn't start without one."""
    return [m for m in MODELS if m not in served]


def open_today(specs, raw_path, now=None):
    """Which calls may be sent now. Runs 1 and 2 first; run 3 opens 20 hours after their last answer, and then runs 1 and 2 are closed.
    Day one stays open while any model has under 90% of its calls of runs 1 and 2; once all have, it closes three hours after the last answer."""
    now = now or datetime.now(timezone.utc)
    first, second = [s for s in specs if s["run"] in DAY_ONE], [s for s in specs if s["run"] in DAY_TWO]
    done, last, begun = {}, None, False
    if Path(raw_path).exists():
        for line in Path(raw_path).read_text(encoding="utf-8").splitlines():
            r = json.loads(line) if line.strip() else {}
            if r.get("status") != "ok" or not (r.get("text") or "").strip():
                continue
            if r["run"] in DAY_TWO:
                begun = True
                continue
            done.setdefault(r["model_requested"], set()).add(r["call_id"])
            t = datetime.fromisoformat(r["finished_utc"])
            last = t if last is None or t > last else last
    need = MIN_ANSWERED * len(first) / len(MODELS)
    enough = last is not None and all(len(done.get(m, ())) >= need for m in MODELS)
    if begun or (enough and now - last >= DAY_GAP):
        print("day two: run 3")
        return second
    if enough and now - last >= SAME_SITTING:
        print(f"day one is closed; day two opens at {(last + DAY_GAP).isoformat()}. Nothing is sent now")
        return []
    print("day one: runs 1 and 2" + (f"; day two opens at {(last + DAY_GAP).isoformat()} if nothing else is answered" if last else ""))
    return first
