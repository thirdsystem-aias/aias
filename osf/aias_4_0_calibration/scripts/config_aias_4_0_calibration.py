"""config_aias_4_0_calibration.py

AIAS(TM) 4.0 calibration pre-registration: every threshold, pin, file name and label of the text in one place.
No logic here. Edited only by a new revision of the pre-registration.
"""
PREREG_TAG = "aias-4-0-calibration-prereg-r1"
BRANCH = "aias-4-0-calibration-prereg"
PHASE_DIR = "osf/aias_4_0_calibration"
PREREG_DIR = f"{PHASE_DIR}/prereg"
SCRIPTS_DIR = f"{PHASE_DIR}/scripts"
ANCHOR_DIR = f"{PHASE_DIR}/anchor"
OUTPUT_DIR = f"{PHASE_DIR}/outputs"
DRYRUN_DIR = f"{PREREG_DIR}/dry_run"
MANIFEST = f"{PREREG_DIR}/LOCK_MANIFEST_aias_4_0_calibration.sha256"
DEPENDENCIES_FILE = f"{SCRIPTS_DIR}/dependencies_aias_4_0_calibration.txt"
ANCHOR = f"{ANCHOR_DIR}/anchor_aias_4_0_calibration.json"
DECISION_FILE = f"{ANCHOR_DIR}/pablo_decision_aias_4_0_calibration.json"
FORBIDDEN_NAME = "DESIGN" + "_NOTES.md"

# ---- pins of archived inputs (read with git, hash-checked) ----
V113_BLOB = "7ac062d998fb7f3c3c38d8138af7bab041b2ab58"
V113_SHA = "fee2e5530030730ca964bb080840db4ca3b66b68b8c1d1ae3bb988dbd17a8641"
DOMAINS_BLOB = "1143a404b00861a215ae848a164d3066658ceccc"
DOMAINS_SHA = "38198fdfa92ccff58dbba3fcc2e06930310a8df55d5933c9ca6d77646f9a855a"
PROFILE_REF = "9b1bd3b4c15374bfb5fa7e6cd07260197aa857e2"   # commit of tag aias-3-0-data-locked
PROFILE_PATH = "osf/aias_3_0/outputs/aias_3_0_profile.csv"
PROFILE_SHA = "4dfbc915a229ef3a43313577dd111999c28252385d8db50e2f849e09d7fb77af"
V112_REF = "949be61"
V112_PATH = "osf/methodology/v1_12/v112_unit_table.csv"
V112_SHA = "06b7875042ee5f5c17676cab604a9d58ffd1a15102f1edc5d5f075bfd16e97b0"
STAGE0_REF = "96c8d040"
STAGE0_PATH = "osf/methodology/v1_34/prereg/stage0_rehearsal/stage0_t5_gcite_v1_34.json"
STAGE0_SHA = "6ff567525fc66f22bc408236864014c9f6de48626f1de94efe823ab763754832"

# rehearsal copy of the t5 table (v1.34 r3), used by the tests as the end-to-end fixture
REHEARSAL_REF = "4f5d5a16"
REHEARSAL_PATH = "osf/methodology/v1_34/prereg/stage0_rehearsal/stage0_t5_units_v1_34.csv"
REHEARSAL_SHA = "55eabb5bb63dc26a226cc01e687b54aefe61f8efb6fba108c02e0e3272a117dc"

# the values of record of AIAS 3.0's bridge sentence from 2026-12-15 (AIAS 2.0 addendum, recompute table rows F01 and F04,
# column combined); VERIFY AT LOCK: the commit where the corrections are posted
W2_RECOMPUTE_REF = "f46f9fa5"
W2_RECOMPUTE_PATH = "osf/aias_2_0/ADDENDUM_2026-12-15_recompute.csv"
W2_RECOMPUTE_ROWS = {"F01": ("0.827", "112"), "F04": ("0.306", "73")}

PINNED_BLOBS = {
    "v1.13 scorer": V113_BLOB,
    "v1.13 brand_domains": DOMAINS_BLOB,
}
# (ref, path) read from git and hashed into the manifest header (the lock-day inputs of v1.34 and t6 are added below)
FROZEN_INPUTS_BASE = (
    (PROFILE_REF, PROFILE_PATH),
    (V112_REF, V112_PATH),
    (STAGE0_REF, STAGE0_PATH),
    (REHEARSAL_REF, REHEARSAL_PATH),
    (W2_RECOMPUTE_REF, W2_RECOMPUTE_PATH),
)

# ---- v1.34 r3 per-unit table (pre-registration v1.34 section 9.1; config_v1_34 STAGE1_DIR, STAGE1_UNITS_NAME) ----
V134_STAGE1_PATH = "osf/methodology/v1_34/stage1/stage1_v1_34.json"
V134_UNIT_FILE = "osf/methodology/v1_34/stage1/stage1_units_v1_34.csv"
V134_UNIT_COLUMNS = ("substrate", "unit", "G_star_cite", "c_b", "o_b", "rated",
                     "P_S0", "P_S1", "Cstar_S0", "Cstar_S1")
V134_PREREG_TAG = "v1.34-prereg-rN"        # VERIFY AT LOCK: N = the revision that locks (also required on the command line)
V134_LOCK_COMMIT = None                     # VERIFY AT LOCK: the commit that V134_PREREG_TAG names, set in this plan's locking commit
V134_LOCK_MANIFEST = "osf/methodology/v1_34/prereg/LOCK_MANIFEST_v1_34.sha256"
V134_SCORER_PATH = "osf/methodology/v1_34/scripts/score_v1_34.py"
V134_PREREG_PATH = "osf/methodology/v1_34/prereg/PRE_REGISTRATION_v1_34.md"
V134_CONFIG_PATH = "osf/methodology/v1_34/scripts/config_v1_34.py"
T6_LOCK_TAG = None                          # VERIFY AT LOCK: t6's lock tag (v0.47-prereg-rN, the number provisional)
T6_PREREG_PATH = "osf/v47/prereg/PRE_REGISTRATION_v0_47.md"   # VERIFY AT LOCK against t6's locked text
# frozen inputs added on the lock day (lock order t6, v1.34, this plan): v1.34's locked text, config, scorer and lock manifest at
# its lock commit, and t6's locked text at its lock tag (section 12, pins)
FROZEN_INPUTS = FROZEN_INPUTS_BASE + (
    tuple((V134_LOCK_COMMIT, path) for path in (V134_PREREG_PATH, V134_CONFIG_PATH, V134_SCORER_PATH, V134_LOCK_MANIFEST))
    if V134_LOCK_COMMIT else ()) + (((T6_LOCK_TAG, T6_PREREG_PATH),) if T6_LOCK_TAG else ())
V134_LABELS = ("model changed", "one provider", "reduced panel", "P6 arm", "Stage 0 late")
V134_STAGE1_RHO_DP = 4                     # v1.34 writes rho_w rounded to 4 decimals in its JSON
STAGE1_RHO_TOL = 5.0e-5 + 1e-12            # so PG2 compares a recomputed rho_w to the JSON within the rounding
# ---- statistics ----
SUBSTRATE_NAMES = {"v19": "v0.19", "v20": "v0.20", "v21": "v0.21", "v22": "v0.22", "v23": "v0.23"}
UNITS_TOTAL = 112
MIN_C_B = 6
BAND_CONFIRMED = 0.30
BAND_FALSIFIED = 0.50
UNIT_FLOOR = 30
UNITS_PER_CATEGORY_FLOOR = 5
CATEGORY_FLOOR = 3
K1_MAX = 0.50
K2_MAX = 0.95
K3_MARGIN = 5.0
FACTOR_NOT_RATED = 0.5
PARITY_TOL = 1e-9

# ---- outcomes ----
GR_WORDS = ("PASS", "MARGINAL", "FAIL", "UNDETERMINED", "NOT RUN")
V134_NO_TABLE_STATUSES = ("REFUSED", "LOCK SLIP")    # v1.34 section 10: its UNDETERMINED record of a Stage 1 refusal or a lock slip
RELEASE = "AIAS 4.0 released (four components)"
NO_RELEASE = "no AIAS 4.0 release"
CURRENT_VERSION = "AIAS 3.0 stays the current version"
WHERE_RECORDED = {
    "t6_remeasurement": "t6's own paper",
    "grounding_record": "v1.34's paper",
}

HEADLINES = {
    "PCC_CLOSED": ("Grounding passed its one-time test on a third wave of answers but was tied to {part} on the released scores, "
                   "so it is closed as a separate part and reported beside Presence. AIAS 3.0 stays the current version."),
    "PASS": ("On the newest models, AI Availability is measured on four components, Presence, Consistency, Coverage and "
             "Grounding, reported side by side. Grounding is the share of the sources an AI answer cites for a brand that "
             "sit on the brand's own website. It passed a one-time test on a third wave of answers from two providers. "
             "It is a released component, and it isn't validated."),
    "CLOSED": ("Grounding was tested once on a third wave of answers and didn't pass. It is closed as a separate part and "
               "reported beside Presence. AIAS 3.0 stays the current version."),
    "NOT_RUN": "Grounding was not tested. AIAS 3.0 stays the current version.",
    "CLOSED_NOT_SCORED": ("Grounding's one-time test on a third wave of answers was not scored ({cause}, recorded by v1.34), so it "
                          "reads UNDETERMINED. It is closed as a separate part and reported beside Presence. AIAS 3.0 stays the "
                          "current version."),
}
V134_STATUS_CAUSE = {"REFUSED": "a Stage 1 refusal", "LOCK SLIP": "a lock slip"}
W10_SENTENCE = ("Grounding's first gate was MARGINAL and was completed on a redesigned score, tested once on a later wave, by a "
                "rule fixed in advance.")
# C4 (continuity) of the locked AIAS 4.0 text: AIAS 3.0's class, headline (its W11) and bridge sentence (its W2), verbatim as 3.0 publishes
# them (aias-3-0-prereg-r1 section 6.2 and 6.3; aias-3-0-data-locked, osf/aias_3_0/outputs/aias_3_0_values.json: CLASS, HEADLINE, CAL_BRIDGE_SENTENCE)
W11_CLASS = "A"
W11_HEADLINE = ("On the newest models, AI Availability is measured on three separable components — Presence, Consistency and Coverage — reported side by side, from one week of answers.")
W2_BRIDGE_NOTE = ("Note (December 15, 2026): under the corrections of December 15, 2026 (scores equal in exact arithmetic share a rank, and a brand name written with a typographic apostrophe counts as named in both waves), the values of record are ρ = 0.827 for Presence (n = 112) and ρ = 0.306 for Consistency (n = 73). Both verdicts are unchanged, so the sentence's wording stands.")
W2_BRIDGE_SENTENCE = ("AIAS 3.0 publishes its scores on the newest-models panel. On it, Presence keeps the brand order of AIAS 2.0's panel (ρ = 0.828, n = 112; 0.827 with the apostrophe correction), and Consistency keeps it only partly (ρ = 0.310, n = 73; 0.304 corrected); Consistency levels are not comparable with AIAS 2.0's published values, because the scale's maximum depends on the number of models.")
NO_COMPOSITE_SENTENCE = ("No combination of the four scores both adds information to Presence and keeps each part separate, "
                         "so AIAS 4.0 reports four scores side by side.")
CANDIDATE_SENTENCE = ("One combined score ({cand}) passed the calibration's constraints on the release profile (three t\u2084-week "
                      "scores and Grounding from t\u2086); it is reported as a candidate and is not adopted until a wave that "
                      "re-measures every part confirms it.")
CANDIDATE_SENTENCE_TWO = ("Two combined scores ({cand}) passed the calibration's constraints on the release profile (three "
                          "t\u2084-week scores and Grounding from t\u2086); they are reported as candidates and are not adopted "
                          "until a wave that re-measures every part confirms them.")
EXCLUDE_D_S = ("denon", "chevrolet", "bmw", "bentley", "jackdaniels", "eucerin")   # declared relationships, section 11

PCC_PART_NAMES = {"PCC1_P": "Presence", "PCC2_C_star": "Consistency", "PCC3_Cov_star": "Coverage"}
# earlier revisions of the pre-registration: kept in git history, left out of the upload set (N11)
UPLOAD_EXCLUDE = ("PRE_REGISTRATION_aias_4_0_calibration_r0.md", "PRE_REGISTRATION_aias_4_0_calibration_r1.md",
                       "PRE_REGISTRATION_aias_4_0_calibration_r2.md", "PRE_REGISTRATION_aias_4_0_calibration_r3.md",
                       "PRE_REGISTRATION_aias_4_0_calibration_r4.md", "PRE_REGISTRATION_aias_4_0_calibration_r5.md")


# D1 (decided 2026-12-12, 16:42 CT): the fixed caveat printed beside every ADD4 figure. The slot is filled at run time from the
# ADD3 result computed on the same analysis set: ADD3 passes when it meets K2_4 and K3_4.
ADD4_CAVEAT = ("ADD4 averages the parts each brand is rated on, each on its own 0 to 100 scale. Grounding sits far lower on its "
               "scale than the other parts, so a brand rated on Grounding scores lower than an unrated brand with the same other "
               "scores. The same average without Grounding {verdict} these constraints.")
ADD4_CAVEAT_PASSES, ADD4_CAVEAT_FAILS = "passes", "doesn't pass"
