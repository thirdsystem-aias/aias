#!/usr/bin/env python3
"""_fork_v1_56.py -- writes six scripts of this study from v0.80's locked ones (tag v0.80-prereg-r1), by text replacement
and nothing else: the collector, the lock, the model check and the budget, and a second copy of the collector and of the
model check for the readers' step. Every replacement has to hit exactly once, or the program stops. A test makes the six
again and compares."""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SOURCE_TAG = "v0.80-prereg-r1"
SWAP = [("v0_80", "v1_56"), ("v0.80", "v1.56"), ("v80", "v156")]

# (kind, name of the file written, replacements after SWAP, each of which must be found exactly once)
DEEPER = [('parents[3])))', 'parents[4])))')]      # this study's folder lies one level deeper
ONCE_ACQUIRE = DEEPER + [
    ("from v0.75's collector, which came from v0.66's", "from v0.80's collector (tag v0.80-prereg-r1), which came from v0.75's and v0.66's"),
    ("rule for a model that isn't served. All calls are open in one sitting (config: open_today).",
     "rule for a model that isn't served. Two rounds on different days (config: open_today)."),
]
ONCE_READERS = DEEPER + [
    ("acquire_v1_56.py -- v1.56, collection.", "acquire_v1_56_2.py -- v1.56, the readers' step."),
    ("from v0.75's collector, which came from v0.66's", "from v0.80's collector (tag v0.80-prereg-r1), which came from v0.75's and v0.66's"),
    ("rule for a model that isn't served. All calls are open in one sitting (config: open_today).",
     "rule for a model that isn't served. THE READERS' STEP: the two readers judge the answers (config: STAGE2)."),
    ("import config_v1_56 as K  # noqa: E402",
     "import config_v1_56 as _K  # noqa: E402\nK = _K.STAGE2    # the readers' step: its two models, its one block, its own folder"),
    ('FINAL_PROBES = K.PREREG / "probes_v1_56.jsonl"', "FINAL_PROBES = _K.READER_REQUESTS"),
    ("    ledger = BG.Ledger(RAW_PATH, STATE_PATH)\n",
     "    ledger = BG.Ledger(RAW_PATH, STATE_PATH, judge_reserve=_K.spent_on_answers())    # pause and stop count the answers too\n"),
    ('ap = argparse.ArgumentParser(description="AIAS v1.56 collection")', 'ap = argparse.ArgumentParser(description="AIAS v1.56, the readers")'),
]
ONCE_LOCK = [
    ('"osf": "ec6wh/v156"', '"osf": "ec6wh/methodology/v1_56"'),
    ('str(K.STUDY / "scripts"), *K.DEPS]', 'str(K.STUDY / "scripts"), str(K.STUDY / "checks"), *K.DEPS]'),
    ('    fs += [p for p in (K.STUDY / "scripts").rglob("*.py") if "__pycache__" not in p.parts]\n',
     '    for d in ("scripts", "checks"):      # programs, shell scripts, the second scorer and its brief\n'
     '        fs += [p for p in (K.STUDY / d).rglob("*") if p.is_file() and "__pycache__" not in p.parts and not p.name.startswith(".")]\n'),
]
ONCE_CHECK_READERS = [
    ("import config_v1_56 as K\n", "import config_v1_56 as _K\nK = _K.STAGE2    # the two readers\n"),
]
ONCE_BUDGET = [
    ('_B.PROVIDER["gemini-4-carbon"], _B.TOKEN_PRICES["gemini-4-carbon"] = "google", {"standard": (4.0, 20.0)}\n',
     '_B.PROVIDER["gemini-4-carbon"], _B.TOKEN_PRICES["gemini-4-carbon"] = "google", {"standard": (4.0, 20.0)}\n'
     '_B.PROVIDER["gpt-4o"], _B.TOKEN_PRICES["gpt-4o"] = "openai", {"standard": (2.5, 10.0)}      # a reader; price as in v1.44\'s budget file\n'),
    ("BUDGET_CAP_USD, PAUSE_AT_USD, JUDGE_RESERVE_USD = K.STOP_USD, K.PAUSE_USD, 0.0      # no model codes an answer",
     "BUDGET_CAP_USD, PAUSE_AT_USD, JUDGE_RESERVE_USD = K.STOP_USD, K.PAUSE_USD, K.READER_RESERVE_USD      # set aside for the two readers"),
    ("They are read once more on the day of the first call.",
     "The two readers: claude-sonnet-5-5 2 / 10, Batch 1 / 5 (budget_v0_45.py) and gpt-4o 2.50 / 10 (v1.44's budget file).\n"
     "They are read once more on the day of the first call."),
]
FILES = [("acquire", "acquire_v1_56.py", ONCE_ACQUIRE), ("acquire", "acquire_v1_56_2.py", ONCE_READERS),
         ("lock", "lock_v1_56.py", ONCE_LOCK), ("check_models", "check_models_v1_56.py", []),
         ("check_models", "check_models_v1_56_2.py", ONCE_CHECK_READERS), ("budget", "budget_v1_56.py", ONCE_BUDGET)]


def source(kind):
    return subprocess.run(["git", "show", f"{SOURCE_TAG}:osf/v80/scripts/{kind}_v0_80.py"], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def generate(kind, once):
    t = source(kind)
    for a, b in SWAP:
        t = t.replace(a, b)
    for a, b in once:
        if t.count(a) != 1:
            sys.exit(f"STOP: expected one place for {a[:60]!r} in {kind}, found {t.count(a)}")
        t = t.replace(a, b)
    return t


def all_files():
    return {name: generate(kind, once) for kind, name, once in FILES}


if __name__ == "__main__":
    for name, text in all_files().items():
        (HERE / name).write_text(text, encoding="utf-8")
    print(len(FILES), "scripts written")
