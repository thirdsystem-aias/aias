#!/usr/bin/env python3
"""config_v0_64.py -- AIAS(TM) v0.64 "Muse Spark" (r2 lock candidate, not locked): every threshold, seed, minimum count,
budget pause, window and model rule in ONE place. Each value names the section of PRE_REGISTRATION_v0_64.md it comes
from, so that a revision of the text is a one-file edit here. Nothing in this file touches the network.

Reconciled with the text at r2 (lane W39): every value below equals the number or name in PRE_REGISTRATION_v0_64.md.
"""
import re

PHASE = "v0.64"

# ---------------------------------------------------------------- model rule and API (section 4.3, 4.4; Meta docs)
BASE_URL = "https://api.meta.ai/v1"                  # section 4.3 (to be confirmed by the interface check)
MODELS_PATH = "/models"                              # GET {base}/models (probable; confirmed by the check)
CHAT_PATH = "/chat/completions"
KEY_ENV = "META_API_KEY"                             # section 2.6 MC_KeyHygiene (Meta's docs say MODEL_API_KEY: ignored)
MODEL_ID_RE = re.compile(r"^muse-spark-(\d+)\.(\d+)$")   # section 4.3: standard id only; "-contributor", preview, etc. never match
OUTPUT_CAP = 16384                                   # section 4.4; sent as max_completion_tokens (alias max_tokens; never max_output_tokens)
OUTPUT_CAP_PARAM = "max_completion_tokens"
NO_SAMPLING_PARAMS = True                            # section 4.4: no temperature, top_p, reasoning_effort, n, stop, tools
PING_PROMPT = "Reply with the single word: ok."      # section 4.3 (the only non-study request)
REQUEST_TIMEOUT_S = 900                              # a reasoning model can think for minutes; transport only, not a study setting
LENGTH_STOPS = {"length", "max_tokens", "max_completion_tokens", "incomplete:max_output_tokens", "MAX_TOKENS"}   # section 4.7 / v0.46 3.10
REFUSAL_STOPS = {"content_filter", "refusal", "SAFETY"}

# ---------------------------------------------------------------- call policy (section 4.4)
MAX_ATTEMPTS = 3                  # transient errors (429, 5xx, connection, timeout): v0.42 retry policy
RATE_LIMIT_RETRIES = 6            # extra tries for HTTP 429 with exponential backoff and jitter (Meta: 3,000 RPM, 4M TPM)
BACKOFF_BASE_S = 2.0
BACKOFF_CAP_S = 60.0
EMPTY_RESENDS = 1                 # an empty answer is re-sent once
SERVED_RESENDS = 1                # MC_Served: a mismatching served id is excluded and re-sent once (section 2.6)
WORKERS = 1                       # calls one at a time (review W36 item 16a); a different fixed number may be set before the lock from the length check's latency
SERVED_MISMATCH_PAUSE = 5         # MC_Served: this many served-id mismatches in a row (one launch) pause M until the pre-registrant decides (sections 2.6, 4.7)
RERUN_PASSES = 1                  # "one logged re-run pass inside the window" (section 4.4)

# ---------------------------------------------------------------- design (section 4.2)
EXPECTED_BLOCKS = {"M1": 30, "M2": 30, "M3": 30, "M4": 112, "C1": 90, "C2": 72, "C3": 90}
BLOCK_ORDER = ["M1", "M2", "M3", "M4", "C1", "C2", "C3"]
EXPECTED_TOTAL = 454
PART1_CALLS, PART2_CALLS = 202, 252
SEED_SQUARES = 640010             # section 2.1
OPEN_RUNS = 6
N_SQUARES = 2

# ---------------------------------------------------------------- seeds (section 2.1)
SEEDS_PART1 = {"H_Muse_Order_Agreement": 640001, "H_Muse_KnownNotNamed": 640002, "H_Muse_Concentration": 640003,
               "descriptives": 640004}
SEEDS_PART2 = {"H1": 640011, "H2": 640012, "H3": 640013, "H4": 640014, "BOOT": 640015, "H5": 640016}

# ---------------------------------------------------------------- Part 1 verdict rules (sections 2.2-2.3)
ORDER_MIN_PHASE_B_ANSWERED = 81   # 90% of 90 (section 2.2)
ORDER_MIN_RUN_PAIR_RHO = 0.30     # section 2.2 (v0.45 section 2.4's rule)
ORDER_CONF, ORDER_FALS, ALPHA = 0.70, 0.50, 0.05
KNN_MIN_RECOGNISED = 30           # section 2.7 item 3: the known-but-not-named descriptive is not computed below this (no verdict)
CONC_MIN_ANSWERED_SHARE = 0.90    # section 2.3
CONC_MARGIN_CONF, CONC_MARGIN_FALS = 0.05, 0.10
N_PERM, N_BOOT = 10_000, 10_000
CI90 = (5.0, 95.0)                # sections 2.3, 2.4: 90% interval

# ---------------------------------------------------------------- Part 2 minimum counts (sections 2.5, 2.6, 5.1)
MIN_VALID = {"H1": 150, "H2": 40, "H3": 67, "H4": 67}
# Review W36 item 7 (decided): without spirits, LIST-based minimums scale by 132/180 and OPEN by 3/4, rounded to the nearest
# integer (v0.46 section 5.4): 150 -> 110, 67 -> 49, 40 -> 30. Drop denominators: LIST 132, OPEN 54.
MIN_VALID_NO_SPIRITS = {"H1": 110, "H2": 30, "H3": 49, "H4": 49}

# ---------------------------------------------------------------- budget (section 4.6)
BUDGET_CAP_USD = 100.0            # hard stop, reservations included
PAUSE_LEVELS_USD = [20.0, 80.0]   # study pause and the programme's outer pause
JUDGE_RESERVE_USD = 1.50          # v0.23 recognition judge incl. a J1 re-run, counted as spent (review W36 item 16)
WORST_INPUT_TOKENS = 2_000        # section 4.6 guard
PROJECTION_BLOCK = "M4"
PROJECTION_PAUSE_USD = 20.0
# Review W36 item 1 (confirmed): C1 + C2 + C3 = 90 + 72 + 90 = 252 remaining calls.
PROJECTION_REMAINING_CALLS = 252
PROJECTION_BASIS_CALLS = 112      # M4's own call count
PRICE_USD_PER_M = {"input": 1.25, "cached_input": 0.15, "output": 4.25}   # standard id, Meta model page / Axios (section 4.6)

# ---------------------------------------------------------------- window and order (section 4.7)
WINDOW_HOURS = 72                 # review W36 item 13 (was 24); unsent calls after a pause that outlasts it count as unanswered
PREREG_TAG = "v0.64-prereg-r3"    # the lock tag of the revision that locks (header, "Lock target"): r3 = r2 plus the interface-check, length-check and parallelism records and the manifest
INTERFACE_CHECK_MAX_PINGS = 3     # review W36 item 14: one model-list GET and at most three pings in all
INTERFACE_CHECK_CAP_USD = 0.25
PINNED_MODEL_ID = "muse-spark-1.3"  # review W36 item 12: the named standard id; newer listed models are out of scope

# ---------------------------------------------------------------- Part 1 reference (section 2.1) and gates (section 5.3)
PROBES_V45_SHA256 = "7aa246ee1b28a9bf4f55b8a5c124f099a75bb4ca029c0e42bf2ba1459c6323aa"
CODER_V42_BLOB = "2d36735d512cf9e13b74010ba5a7f655fc7de0bc"
V45_REF = "v0.45-scoring-locked"
V46_REF = "33e3fbb0"              # v0.46 scored-state commit (scripts of 0f63f07b plus the collection-day changes)
V46_LOCK_COMMIT = "0f63f07b"      # v0.46 Stage 1 manuscript r10 lock commit (probe templates, squares design)
V46_POOLED_U_P = 0.849            # locked value, section 1 (G2 compares)
N3_PANEL = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-argon"]

# ---------------------------------------------------------------- file names (section 10)
PROBES_NAME = "probes_v0_64.jsonl"
ANCHOR_NAME = "osf_anchor_v0_64.json"
INTERFACE_NAME = "interface_check_v0_64.json"
MANIFEST_NAME = "LOCK_MANIFEST_v0_64.sha256"
RAW_NAME = "v64_raw.jsonl"
STOPRULE_NAME = "v64_stoprule.jsonl"
STATE_NAME = "v64_budget_state.json"
EVENTS_NAME = "v64_events.jsonl"
KEYHYGIENE_NAME = "v64_keyhygiene.jsonl"


# ---- length check (decision 15): NON-STUDY calls, at most 12 before the lock, never coded ----------------------------
LENGTH_CHECK_MAX_CALLS = 12          # 3 categories x 3 prompt kinds = 9, plus up to 3 retries
LENGTH_CHECK_CAP_USD = 0.50
LENGTH_CHECK_NAME = "length_check_v0_64.json"
# (category word, Phase A category phrase, brand for the Phase A question, item phrase for the choice prompt)
LENGTH_CHECK_CATEGORIES = [
    ("running shoes", "running shoe", "Brooks", "a pair of running shoes"),
    ("suitcases", "suitcase", "Samsonite", "a suitcase"),
    ("mattresses", "mattress", "Casper", "a mattress"),
]
# wording mirrors v0.45 Phase B q1 and Phase A (category swapped); the choice prompt is v0.46's OPEN template, brief N
LENGTH_CHECK_CATEGORY_Q = "What are the best {cat} brands? List several with descriptions."
LENGTH_CHECK_BRAND_Q = "Is the brand {brand} commonly recognized as a {phrase} brand? Answer yes or no."
LENGTH_CHECK_BRIEF = "N"
