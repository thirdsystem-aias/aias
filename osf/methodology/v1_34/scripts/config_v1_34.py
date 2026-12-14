#!/usr/bin/env python3
"""config_v1_34.py -- AIAS(TM) v1.34 Grounding redesign: every threshold, seed, count, pin and file name in one place.

PRE_REGISTRATION_v1_34.md is authoritative; this file copies its numbers (section 3.7 seeds, section 4 bands, section 5 gate,
section 9.5 worlds, section 9.6 calibration, section 14 files). The tests check each number here against the locked v1.13 and
v1.22 modules it must equal. No model is called. Nothing here reads a path outside the repository: archived data folders are
passed on the command line (or through the environment variables named below).
"""
PHASE_ID = "v1.34"
PREREG_TAG = "v1.34-prereg-r1"                  # set to v1.34-prereg-rN (N = the revision that locks) in the locking commit
BRANCH = "grounding-redesign-prereg"
PHASE_DIR = "osf/methodology/v1_34"

# ----------------------------------------------------------------------------- files (relative to the repository root)
SCRIPTS_DIR = f"{PHASE_DIR}/scripts"
PREREG_DIR = f"{PHASE_DIR}/prereg"
PREREG_FILE = f"{PREREG_DIR}/PRE_REGISTRATION_v1_34.md"
MANIFEST_NAME = "LOCK_MANIFEST_v1_34.sha256"
MANIFEST = f"{PREREG_DIR}/{MANIFEST_NAME}"
DEPENDENCIES_FILE = f"{SCRIPTS_DIR}/dependencies_v1_34.txt"
ANCHOR_NAME = "osf_anchor_v1_34.json"
ANCHOR_DIR = f"{PHASE_DIR}/anchor"
ANCHOR = f"{ANCHOR_DIR}/{ANCHOR_NAME}"
DECISION_FILE = f"{ANCHOR_DIR}/pablo_decision_grounding_redesign.json"
L3_SCRIPT = f"{PREREG_DIR}/l3/l3_archived_counts_v1_34.py"
L3_OUT = f"{PREREG_DIR}/l3/l3_archived_counts_v1_34_out.json"
STAGE0_DIR = f"{PHASE_DIR}/stage0"
STAGE0_REHEARSAL_DIR = f"{PREREG_DIR}/stage0_rehearsal"
STAGE0_NAME = "stage0_t5_gcite_v1_34.json"
STAGE0_SHA_NAME = "stage0_t5_gcite_v1_34.json.sha256"
STAGE1_DIR = f"{PHASE_DIR}/stage1"
STAGE1_NAME = "stage1_v1_34.json"
STAGE0_UNITS_NAME = "stage0_t5_units_v1_34.csv"          # per-unit table at t5 (section 9.1)
STAGE1_UNITS_NAME = "stage1_units_v1_34.csv"            # per-unit table at t6 (section 9.1)
UNIT_TABLE_COLUMNS = ("substrate", "unit", "G_star_cite", "c_b", "o_b", "rated", "P_S0", "P_S1", "Cstar_S0", "Cstar_S1")
DRY_RUN_DIR = f"{PREREG_DIR}/dry_run"
DRY_RUN_RECORD = "dry_run_v1_34.json"
CALIBRATION_RECORD = "calibration_v1_34.json"
CALIBRATION_RECORD_40 = "calibration_40worlds_v1_34.json"   # the first batch (40 worlds per cell), kept on record
POWER_RESTATED = f"{PREREG_DIR}/power_note/power_sim_scorer_v1_34_r2_out.json"   # section 8 as restated at r2
VENDOR_TERMS = f"{PREREG_DIR}/vendor_terms_v1_34.txt"
MODEL_SLOTS = f"{PREREG_DIR}/model_slots_v1_34.txt"        # the model-slot record of section 3.2 (written at lock)
P6_SPEC = f"{SCRIPTS_DIR}/p6_arm_spec_v1_34.txt"
# Archived data folders (never written into a committed file; given by the person running the stage)
ENV_V42, ENV_V45, ENV_V112 = "AIAS_V42_DIR", "AIAS_V45_DIR", "AIAS_V112_DIR"
T5_BRAND_TABLE = "osf/methodology/v1_22/data/t5_brand_table_v1_22.csv"

# ----------------------------------------------------------------------------- providers and panel (section 3.2, 3.3)
PROVIDERS = ("anthropic", "openai")                 # the only providers whose records are ever selected or parsed
NEVER_READ_PROVIDER = "google"                      # named only so that tests can plant a record that raises
ANSWERED_MIN, S1_CALLS_PER_MODEL = 0.90, 90         # v0.42 section 5.4 drop rule (section 2.3 choice 1)
MQ2_DROP, MQC_FLAG = 0.10, 0.25                     # sources share below 0.10 drops a model; citations below 0.25 flags
TWO_MODEL_FRAMES = 6                                # v1.9 / v0.42 F in phi_max = F M / (M - 1)

# ----------------------------------------------------------------------------- thresholds (section 2.2, 4)
FLOOR_C = 6                                         # c_b at least 6 (v1.13 FLOOR_G)
FLOOR_RUN = 3                                       # c_{b,r} at least 3 (v1.13 FLOOR_G_RUN)
FLOOR_SENS = (3, 10)                                # S-Floor3, S-Floor10
UNIT_FLOOR, MIN_PER_CAT = 30, 5
SEP_CONFIRM, SEP_FALSIFY = 0.30, 0.50
RETEST_CONFIRM, RETEST_FALSIFY = 0.50, 0.30
REL3_CONFIRM, REL3_FALSIFY = 0.50, 0.30
ALPHA = 0.05
MQ5_ZERO_SHARE, MQ5_FLAT_CATEGORIES = 0.80, 3
N_PERM = 10_000
N_BOOT_SEP = 2_000                                  # v1.13's report-only bootstrap (its fixed seed 113008)
N_BOOT_RETEST = 10_000                              # v0.45's retest bootstrap
N_PERM_CALIBRATION = 1_000                          # calibration batch (v1.22 section 11.1: 1,000 draws)

# ----------------------------------------------------------------------------- seeds (section 3.7)
SEEDS = {"HG1": 134001, "HG2": 134002, "HG3": 134003, "HG4": 134004, "HG3b": 134005}
SEED_RETEST_T4T6 = 134006                           # r3: the descriptive t4 -> t6 retest (section 4.3), one of the reserved seeds
SEED_RETEST_GSTAR_T4T6 = 134007                     # r4 (decision 3): the descriptive t4 -> t6 retest of G* on `sources`, the like-for-like retest t6 asks for
SEED_BOOTSTRAP = 113008                             # imported from v1.13 (report only)
SEED_POWER_NOTE = 134080
SEED_S2_PARITY = 113009                             # v1.13 S2's seed (RP1, no bootstrap)
SEED_COMPONENT_LEG = 450046                         # v0.45 component_leg's fixed seed (unit test S1)
WORLD_SEEDS = tuple(range(134101, 134114))          # one per dry-run world
CAL_BASE, CAL_STRIDE, CAL_WORLDS, CAL_CELLS = 134200, 40, 40, 8
CAL_TOLERANCE = 0.10
SEED_CAL400 = 134600                               # r2 amended (12:02 CT): the batch at 400 worlds per cell; world seeds are SeedSequence(SEED_CAL400, spawn_key=(c, w)); checked unused in every ref
CAL_WORLDS_FULL = 400
CAL_N_RATED, CAL_N_OVERLAP = 44, 38                 # section 8's headline cell
CAL_RHO_P = (0.0, 0.15, 0.30, 0.40)
CAL_RHO_R = (0.4, 0.7)


def cal_seed(cell, world):
    return CAL_BASE + CAL_STRIDE * cell + world


def cal_cells():
    """Cell c = 2 * (index of rho_p) + (index of rho_r): rho_p in CAL_RHO_P, each crossed with CAL_RHO_R."""
    return [(2 * i + j, rp, rr) for i, rp in enumerate(CAL_RHO_P) for j, rr in enumerate(CAL_RHO_R)]


# ----------------------------------------------------------------------------- verdict and gate labels
C, M, F, U = "CONFIRMED", "MARGINAL", "FALSIFIED", "UNDETERMINED"
PASS, FAIL = "PASS", "FAIL"
NOT_RUN = "NOT RUN"
LABEL_ONE_PROVIDER, LABEL_MODEL_CHANGED = "one provider", "model changed"
LABEL_REDUCED_PANEL, LABEL_P6 = "reduced panel", "P6 arm"
CONSEQUENCE_KEYS = {PASS: "PASS", FAIL: "FAIL, MARGINAL or UNDETERMINED", M: "FAIL, MARGINAL or UNDETERMINED",
                    U: "FAIL, MARGINAL or UNDETERMINED", NOT_RUN: "NOT RUN"}
COVERAGE_COLUMN = "cov_star_N3"
V112_PREREG_TAG = "v1.12-prereg-r1"
V112_SCORER_COMMIT = "49efc473a63f415b9ae3eaa86811ca62fd81b91a"
V112_SCORER_SHA256 = "f7689898fdc68715f207ffc0c1e335a0264aefcce0b2836d1fd5e79624709d20"
V112_TABLE_SHA256 = "06b7875042ee5f5c17676cab604a9d58ffd1a15102f1edc5d5f075bfd16e97b0"
V112_VERDICTS_SHA256 = "0c70bde10c7cbd79209f791e1447e8508d7bae66d911dae3bb12808ffa87c992"

# ----------------------------------------------------------------------------- pins of locked code (git blob and SHA-256)
PINNED_FILES = {
    "osf/methodology/v1_13/scripts/score_v1_13.py": (
        "7ac062d998fb7f3c3c38d8138af7bab041b2ab58",
        "fee2e5530030730ca964bb080840db4ca3b66b68b8c1d1ae3bb988dbd17a8641"),
    "osf/methodology/v1_22/scripts/score_v1_22.py": (
        "223dc68f9b2baef3e9a3377d65770fc234c89b67",
        "f2afe835fc4d731e0c84fc3156d7571bc5785a8d756b983d44c5ac83ff31b8ee"),
    "osf/methodology/v1_13/prereg/source_classes_v1_13.md": (
        "8787a7d2d7014e90c76b801fb453e94e277e4148",
        "dbc8b9efa1a4a4aa39e48a7249f02feccb514d22e48382b2102b551a006dd2c7"),
    "osf/methodology/v1_13/registries/brand_domains_v1_13.csv": (
        "1143a404b00861a215ae848a164d3066658ceccc",
        "38198fdfa92ccff58dbba3fcc2e06930310a8df55d5933c9ca6d77646f9a855a"),
}
PINNED_TAG_BLOBS = {                                # (tag, path): git blob
    ("v0.45-prereg-r1", "osf/v45/scripts/score_v0_45.py"): "d69748ab9c3e33601a2f7c4ad5e955831b03f41a",
    ("v0.42-prereg-r1", "osf/v42/scripts/code_t4_v0_42.py"): "2d36735d512cf9e13b74010ba5a7f655fc7de0bc",
    ("v0.42-prereg-r1", "osf/v42/scripts/score_v0_42.py"): "934f09ae69300cb13bdde56c7964b7b2cc7700b9",
}
V045_COMMIT_PREFIX = "f827d9d7"                     # v0.45-prereg-r1 peeled commit
# v0.64's pattern (code_v0_64.py pins the v0.42 coder blob and refuses if it differs) is the model for these pins.

# ----------------------------------------------------------------------------- t6 guard (section 9.2)
T6_RAW_GLOBS = ("osf/v47/data/*raw*", "osf/t6/data/*raw*", "osf/t6_*/data/*raw*")   # per search root, and per sibling worktree
T6_REF_REGEX = r"^(v0\.47|t6)[-_].*(acquisition|collected|raw|scored)"
T6_STAGE1_TAG_HINT = "acquisition-locked"

# ----------------------------------------------------------------------------- dry run (section 9.5): seed, name, expected GR
WORLDS = (
    (134101, "null", "PASS"),
    (134102, "tied_to_presence", "FAIL"),
    (134103, "tied_to_consistency", "FAIL"),
    (134104, "weak_retest", "FAIL"),
    (134105, "retest_040", "MARGINAL"),
    (134106, "fewer_than_30_rated", "UNDETERMINED"),
    (134107, "mq5_fails", "UNDETERMINED"),
    (134108, "gemini_4_carbon_slot", "PASS"),
    (134109, "openai_slot_replaced", "PASS"),
    (134110, "one_provider", "MARGINAL"),
    (134111, "p6_arm", "PASS"),
    (134112, "hg4_falsified", "MARGINAL"),
    (134113, "hg3b_falsified", "MARGINAL"),
)

# ----------------------------------------------------------------------------- upload content rules (lock manifest --check-upload)
FORBIDDEN_NAME = "DESIGN" + "_NOTES.md"   # built from parts so that no uploaded file carries the name

# ----------------------------------------------------------------------------- frozen archived inputs (git objects; section 3.1, 4.4)
V112_COMMIT = "711d2007aefa4cbc6925037f4312ddfaed1dd0f2"
FROZEN_INPUTS = (
    [("v0.45-acquisition-locked", "osf/v45/data/t5_raw.jsonl")]
    + [("v0.45-scoring-locked", f"osf/v45/data/coded/v{n}_phase_{ph}.csv") for n in (19, 20, 21, 22, 23) for ph in ("a", "b")]
    + [("v0.45-scored", f"osf/v45/sensitivity/out/coded_t5/v{n}_phase_{ph}.csv") for n in (19, 20, 21, 22, 23) for ph in ("a", "b")]
    + [(V112_COMMIT, "osf/methodology/v1_12/v112_unit_table.csv"), (V112_COMMIT, "osf/methodology/v1_12/v112_verdicts.json"),
       ("49efc473a63f415b9ae3eaa86811ca62fd81b91a", "osf/methodology/v1_12/scripts/score_v1_12.py")]    # v1.12's scorer at v1.12-prereg-r1 (read by the L3 file and read_cov)
)
T5_RAW_SHA256 = "457ba68b4918670b2dee9a508c2e83bf5b2dad18477dd638aa0a1037b682a3eb"

# ----------------------------------------------------------------------------- r3: clocks, tags, the P6 arm, schema guard
T6_FIRST_CALL_UTC = "2027-02-12T06:00:00Z"           # t6's window opens; Stage 0 is due before it (section 10)
NEVER_COLLECTED_DATE = "2027-03-31"                  # no t6 acquisition-locked tag on origin by this date: NOT RUN (section 6)
T6_ACQ_TAG = None                                    # t6's acquisition-locked tag name: pinned here at lock (lock-day list)
T6_SCORED_TAG = None                                 # t6's scored tag (its coded tables): pinned here at lock (v0.47-scoring-locked in t6 r5)
T6_LOCK_TAG = None                                   # t6's lock tag: its locked pre-registration joins the manifest as a frozen input (lock order: t6, v1.34, calibration)
T6_PREREG_PATH = "osf/v47/prereg/PRE_REGISTRATION_v0_47.md"     # [VERIFY AT LOCK] against t6's locked text
T6_RAW_PATH = "osf/v47/data/t6_raw.jsonl"            # [VERIFY AT LOCK] t6 r5 section 1.2 item 3: t6's raw file, compared by this path at T6_ACQ_TAG
T6_CODED_DIR = "osf/v47/data/coded"                  # [VERIFY AT LOCK] t6's coded tables, compared by this folder at T6_SCORED_TAG
T6_START_CHECK_PATH = "osf/v47/data/t6_v1_34_start_check_v0_47.json"   # [VERIFY AT LOCK] which t6 ref holds it (read at T6_ACQ_TAG)
P6_ARM_TAG = "v1.34-p6-acquisition-locked"           # the arm's raw file is committed and tagged under this name before coding (outside v1.34-prereg-r*)
P6_ARM_CODED_TAG = "v1.34-p6-coding-locked"          # the arm's coded tables are committed and tagged under this name before Stage 1 (outside v1.34-prereg-r*)
P6_ARM_RAW_PATH = "osf/methodology/v1_34/p6_arm/p6_arm_raw_v1_34.jsonl"
P6_ARM_CODED_DIR = "osf/methodology/v1_34/p6_arm/coded"
CATEGORY_CALLS_PER_RUN = 30                          # 30 category questions per run and model: a run is whole when all 30 were sent
REFUSAL_LOG = f"{PHASE_DIR}/stage1_refusals_v1_34.log"    # one line per refused Stage 1 (outside the stage1 folder, which must stay empty)
LABEL_STAGE0_LATE = "Stage 0 late"
SCHEMA_MIN_RATED_WITH_COMPARATOR = 30                # fewer is a schema failure, never a result (section 5)
CODED_A_COLUMNS = ("call_id", "substrate", "brand", "model", "condition", "run", "recognized")
CODED_B_COLUMNS = ("call_id", "substrate", "brand", "model", "condition", "run", "mentioned")
RAW_COLUMNS = ("call_id", "phase", "model_requested", "provider", "served_model", "condition", "run", "started_utc")
P6_CAP_USD, P6_PAUSE_USD = 100.0, 80.0               # the arm's own cap and pause, on its own spend (section 11)
FROZEN_INPUTS_T4 = (
    [("v0.42-acquisition-locked", "osf/v42/data/t4_raw.jsonl")]
    + [("v0.42-scoring-locked", f"osf/v42/data/coded/v{n}_phase_{ph}.csv") for n in (19, 20, 21, 22, 23) for ph in ("a", "b")]
)

def frozen_inputs_all():
    """FROZEN_INPUTS and FROZEN_INPUTS_T4, plus (once pinned in the locking commit) t6's locked pre-registration as a git object."""
    extra = [(T6_LOCK_TAG, T6_PREREG_PATH)] if T6_LOCK_TAG else []
    return tuple(FROZEN_INPUTS) + tuple(FROZEN_INPUTS_T4) + tuple(extra)


STAGE1_OSF_UNTIL = "2027-02-19"                       # Stage 1 deposit route: OSF ec6wh before, Zenodo on or after (section 14)
