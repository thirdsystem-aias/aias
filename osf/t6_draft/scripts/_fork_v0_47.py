#!/usr/bin/env python3
"""
_fork_v0_47.py (r3) -- writes the t6 (provisional v0.47) acquisition script and budget module from t5's LOCKED code by
exact, listed text replacements and whole-function replacements (the programme's fork pattern). t5's files are never
touched: the source is read with `git show` at tag v0.45-prereg-r1 (commit f827d9d), not from the working tree.

  acquire_v0_45.py -> acquire_v0_47.py   (pre-registration t6 r2 section 4.4: "only paths, tag, window, batch
                                           request IDs, the panel entries and the price table change", plus the
                                           block order and the block-identity fix named below)
  budget_v0_45.py  -> budget_v0_47.py    (GPT-6.2 Astra and Gemini 4 Carbon added to PROVIDER and TOKEN_PRICES;
                                           every function unchanged)

File names: the number v0.47 is provisional (t6 r1 header). The acquisition file keeps the `acquire_v<digits>.py`
form on purpose: the programme's one-paid-collection guard (PAID_COLLECTION in every acquire_v*.py) only sees a
collection whose script matches `acquire_v[0-9][0-9_.]*\\.py`; a name such as acquire_t6.py would be invisible to
it. If the number changes at the scaffold, rename all three files and re-run this fork.

What changes in acquire (t6 r2 sections 4.2-4.6):
  paths      osf/v47 (t6_raw.jsonl, t6_budget_state.json, t6_batches.jsonl, anchor), tag v0.47-prereg-r1 (provisional)
  panel      N3 = claude-fable-5-2, gpt-6-astra and gemini-4-carbon (Google's slot, r2 section 4.3: gemini-4-argon is
             deprecated and requests to it route to gemini-4-carbon from 2026-12-15); r3 (decision R2-D, 2026-12-12):
             gemini-4-carbon is asked in the S0 blocks only (NO_S1), so blocks 5-7 ask Fable and GPT-6 Astra (60 calls
             each) and the total is 966; EXTRA_ARMS gpt-6.2-astra
             (standard, as GPT-6 Astra) and claude-opus-5-5 (Message Batches, as Claude Fable 5.2); BLOCKS gains
             4x-1..4x-3 (Phase B, S0, runs 1-3, extra arms only) AFTER block 7 (study v1.34's request D6, r2 section
             4.2), so a budget pause cannot cut a search-on run short; 966 calls (r3); run_collection groups over
             ALL_MODELS
  block id   a block is identified by (phase, condition, run, panel tag): block 4x repeats the (phase, condition,
             run) of blocks 1-3, so t5's identity by (phase, condition, run) alone would let a resumed run skip the
             projection rule once 4x sits after block 7 (blocks_started, run_collection)
  guards     window 2027-02-12 06:00 UTC .. 2027-02-15 05:59:59 UTC (72 h from the first call); availability guard
             refuses unless every N3 model is available AND the record shows study v1.34's pre-registration tag on
             origin (v1.34 decision D4), and DROPS (logs) an unavailable extra arm; models re-check
             guard (MODELS_REVERIFIED must be set True at the lock: TODO, vendor re-check planned near 2027-02-05)
  batch IDs  v47- prefix
  dry run    prints the t6 block table (with the extra-arm columns), the r3 cost estimate and the models TODO
NOT changed (tests/test_acquire_v0_47.py checks them against the locked v0.45 source): the call functions, the S1
tool configs, the retry policy, the Message Batches path, the record builder, the budget functions and Ledger.
Usage: python3 _fork_v0_47.py   (run from anywhere inside the worktree; rewrites acquire_v0_47.py and budget_v0_47.py)
"""
import ast
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SRC_TAG = "v0.45-prereg-r1"
SRC_REF = "f827d9d7eff6f756c3a10bfae886d9d624d2f958"   # tag v0.45-prereg-r1: the locked t5 code


def src(name):
    return subprocess.run(["git", "show", f"{SRC_REF}:osf/v45/scripts/{name}"], cwd=ROOT, capture_output=True,
                          text=True, check=True).stdout


def apply(text, reps, label):
    for a, b in reps:
        n = text.count(a)
        if n != 1:
            sys.exit(f"[{label}] replacement source found {n} times (expected 1): {a[:90]!r}")
        text = text.replace(a, b)
    return text


def replace_docstring(text, new):
    i = text.index('"""')
    j = text.index('"""', i + 3) + 3
    return text[:i] + new + text[j:]


def replace_function(text, name, new):
    """Replace the top-level function `name` (its whole source lines) by `new` (which ends without a newline)."""
    nodes = [n for n in ast.parse(text).body if isinstance(n, ast.FunctionDef) and n.name == name]
    if len(nodes) != 1:
        sys.exit(f"[function] {name} found {len(nodes)} times (expected 1)")
    lines = text.split("\n")
    a, b = nodes[0].lineno - 1, nodes[0].end_lineno
    return "\n".join(lines[:a] + new.split("\n") + lines[b:])


ACQ_DOC = '''"""
AIAS v0.47 (provisional number) -- t6 wave acquisition: the t4 wave (v0.42) repeated three months later on the
series panel (Google's slot now Gemini 4 Carbon), plus two extra arms (pre-registration t6, DRAFT r3; NOT LOCKED).

GENERATED by osf/t6_draft/scripts/_fork_v0_47.py from osf/v45/scripts/acquire_v0_45.py at tag v0.45-prereg-r1
(commit f827d9d, t5's locked code, itself generated from t4's code at 58d1891). The call functions, S1 tool configs,
retry policy, Message Batches path, budget guard and raw-record schema are t5's (= t4's), unchanged. Changed: paths
(osf/v47), tag (v0.47-prereg-r1, provisional) and anchor, window, batch custom-ID prefix (v47-), Google's slot
(gemini-4-carbon), the extra arms and block 4x (after block 7), the block identity, the availability guard (extra
arms dropped, not refused), the models re-check guard, the dry run.

Design (t6 r2 section 4.2): N3 = claude-fable-5-2 (Message Batches API), gpt-6-astra, gemini-4-carbon (synchronous);
the 142 probes of osf/v45/prereg/probes_v0_45.jsonl (byte-identical to t4's; SHA-256 7aa246ee...):
blocks 1-3 Phase B x S0 runs 1-3, block 4 Phase A x S0 run 1, blocks 5-7 Phase B x S1 runs 1-3 on Fable and
GPT-6 Astra only (r3: Google's search-on calls are not made), then blocks 4x-1..4x-3 Phase B x S0 runs 1-3 on the
EXTRA ARMS only (gpt-6.2-astra synchronous, claude-opus-5-5 Message Batches) = 786 + 180 = 966 calls, in that order. Provider-default decoding; max output 16,384 tokens.

MODELS TODO: Google's ID and price are as read on Google's own pages on 2026-12-12 (r2 section 4.3); every other model
ID and price in budget_v0_47.py is as read on 2026-11-30 (r1). All are re-verified from the vendors' own pages at
pre-registration (vendor re-check planned near 2027-02-05) and again for the availability record (2027-02-11).
--collect refuses until MODELS_REVERIFIED is set True in the locked revision.

Budget guard (budget_v0_47.py = budget_v0_45.py + the prices of GPT-6.2 Astra and Gemini 4 Carbon): spend from the recorded usage of every
billed request; worst case reserved before every request; hard stop at $100; no new request once spend >= $80 until
approved (--approve-past-80); after block B-S1 run 1, pause if spend + 2 x that block's cost > $100
(--approve-projection). Block 4x (extra arms) comes last: a budget stop cuts the extra arms, never a search-on run.

Window (section 4.6): no request before 2027-02-12 06:00 UTC (Fri Feb 12, 00:00 US Central); no new request after
the earlier of 72 hours from the first recorded call and 2027-02-15 05:59:59 UTC. One paid collection at a time.
Availability (section 4.3): refuses unless osf/v47/data/t6_availability_v0_47.json marks every N3 model (Carbon included)
available and carries study v1.34's pre-registration tag with on_origin true (v1.34 decision D4); an extra arm not
marked available is dropped and logged.

Output (append-only, one JSON line per attempt, resumable): osf/v47/data/t6_raw.jsonl
Budget state (approvals): osf/v47/data/t6_budget_state.json; batch journal: osf/v47/data/t6_batches.jsonl

Modes:
  --dry-run       build specs, print the call matrix and the cost estimate, send nothing
  --collect       refused unless MODELS_REVERIFIED, tag v0.47-prereg-r1 on origin AND osf/v47/anchor/osf_anchor_v0_47.json
                  names that tag's commit, inside the window, with the availability record, and while no other
                  paid collection runs; exit 0 done, 5 paused ($80 or projection), 6 stopped ($100 or window)
  (--feasibility is refused: t6 sends no call before its lock)
"""'''

PANEL_HEAD = '''# MODELS TODO (t6 r2 -> lock): Google's slot (gemini-4-carbon) as read on Google's own pages on 2026-12-12
# (r2, section 4.3); the other IDs as read on the vendors' pages on 2026-11-30 (r1) and, for the N3 pair, in v1.28's
# availability record of 2026-12-06. All are re-verified from vendor docs at pre-registration (vendor re-check
# planned near 2027-02-05); set MODELS_REVERIFIED = True, with the date and pages, only in the revision that locks.
# --collect refuses until then.
MODELS_VERIFIED_ON = {"gemini-4-carbon": "2026-12-12", "others": "2026-11-30"}
MODELS_REVERIFIED = False
MODELS_TODO = ("TODO: model IDs (PANEL, EXTRA_ARMS) and prices (budget_v0_47.py): Google as read 2026-12-12 (r2), the "
               "rest as read 2026-11-30 (r1); re-verify from vendor docs at pre-registration (vendor re-check near "
               "2027-02-05) and for the availability record (2027-02-11)")
PANEL = ['''

EXTRA = '''    {"model_id": "gemini-4-carbon", "provider": "google", "mode": "standard"},   # replaces gemini-4-argon (deprecated)
]
# r3 (decision R2-D, 2026-12-12): models not asked in the S1 (search-on) blocks. Google's slot is asked in S0 only.
NO_S1 = {"gemini-4-carbon"}
# t6 extra arms (section 4.3, D2): never in a stability test; each uses its provider's N3 call mode (section 4.4).
EXTRA_ARMS = [
    {"model_id": "gpt-6.2-astra", "provider": "openai", "mode": "standard"},
    {"model_id": "claude-opus-5-5", "provider": "anthropic", "mode": "batch"},
]
ALL_MODELS = PANEL + EXTRA_ARMS
'''

BLOCKS_NEW = '''BLOCKS = [("B", "S0", 1), ("B", "S0", 2), ("B", "S0", 3), ("A", "S0", 1),
          ("B", "S1", 1), ("B", "S1", 2), ("B", "S1", 3),
          ("B", "S0", 1), ("B", "S0", 2), ("B", "S0", 3)]                    # block 4x: extra arms only, LAST (D6)
BLOCK_PANEL = ["N3", "N3", "N3", "N3", "N3", "N3", "N3", "X", "X", "X"]     # which models each block asks
BLOCK_PANELS = {"N3": PANEL, "X": EXTRA_ARMS}
BLOCK_LABELS = ["1", "2", "3", "4", "5", "6", "7", "4x-1", "4x-2", "4x-3"]
BLOCK_KEYS = [b + (p,) for b, p in zip(BLOCKS, BLOCK_PANEL)]                # block 4x repeats blocks 1-3's (phase, cond, run)
COST_ESTIMATE_PATH = ROOT / "osf" / "t6_draft" / "prereg" / "cost_estimate_t6_r3.json"   # r3 estimate (section 4.5)'''

AVAIL_FN = '''def availability_guard(path=None, log=print):
    """Section 4.3 (MC_Available): refuse unless the availability record (vendor model and deprecation pages read
    the day before the window opens) marks every N3 (PANEL) model as available. An extra arm (EXTRA_ARMS) not marked
    available is dropped and logged, never refused (t6 r1 section 4.3). Returns the dropped extra-arm IDs."""
    path = Path(AVAILABILITY_PATH if path is None else path)
    if not path.exists():
        sys.exit(f"REFUSED: availability record missing: {path}")
    rec = json.loads(path.read_text(encoding="utf-8"))
    models = (rec.get("models") or {})
    bad = [m["model_id"] for m in PANEL if not (models.get(m["model_id"]) or {}).get("available")]
    if bad:
        sys.exit("REFUSED: not recorded as available: " + ", ".join(bad) + " (replacement rule, section 4.3)")
    dep = rec.get("v1_34_prereg") or {}
    if not (dep.get("tag") and dep.get("on_origin") is True):
        sys.exit("REFUSED: availability record lacks study v1.34's pre-registration tag with on_origin true "
                 "(v1.34 decision D4; t6 r3 section 4.3)")
    dropped = [m["model_id"] for m in EXTRA_ARMS if not (models.get(m["model_id"]) or {}).get("available")]
    for d in dropped:
        log(f"extra arm {d} not recorded as available: dropped (section 4.3)")
    return dropped


def models_reverified_guard():
    """MODELS TODO: refuse to collect until the locked revision records the pre-registration vendor re-check."""
    if not MODELS_REVERIFIED:
        sys.exit("REFUSED: " + MODELS_TODO)
    return True'''

BUILD_FN = '''def build_specs(probes, drop=()):
    """t6 matrix in collection order: block (BLOCKS order), then model (that block's panel, in order), then probe
    (file order). Blocks 4x-1..4x-3 ask EXTRA_ARMS only; NO_S1 models (Google's slot, r3 decision R2-D) are not asked
    in the S1 blocks. `drop`: extra arms the availability record does not mark
    available (section 4.3); an N3 model can never be dropped here."""
    n3 = {m["model_id"] for m in PANEL}
    if any(d in n3 for d in drop):
        sys.exit(f"ABORT: an N3 model cannot be dropped (replacement rule, section 4.3): {sorted(set(drop) & n3)}")
    specs = []
    for bi, (phase, cond, run) in enumerate(BLOCKS):
        for m in BLOCK_PANELS[BLOCK_PANEL[bi]]:
            if m["model_id"] in drop or (cond == "S1" and m["model_id"] in NO_S1):
                continue
            for p in probes:
                if p["phase"] != phase:
                    continue
                specs.append({
                    "call_id": call_id(p["substrate"], p["phase"], p["probe_id"], m["model_id"], cond, run),
                    "substrate": p["substrate"], "phase": p["phase"], "probe_id": p["probe_id"],
                    "brand_id": p.get("brand_id"), "frame_id": p.get("frame_id"),
                    "model": m, "condition": cond, "run": run, "block": bi,
                    "system": p.get("system"), "prompt": p["prompt"],
                })
    ids = [s["call_id"] for s in specs]
    if len(set(ids)) != len(ids):
        sys.exit("ABORT: duplicate call_id")
    return specs'''

DRY_FN = '''def dry_run(drop=()):
    probes = load_probes()
    specs = build_specs(probes, drop)
    expected = EXPECTED_TOTAL - 90 * len(drop)
    bad = confirm_no_sampling_params()
    print(f"sampling params in call_anthropic_current / anthropic_params: {bad or 'none (temperature/top_p/top_k not sent)'}")
    print(MODELS_TODO + f" [MODELS_REVERIFIED={MODELS_REVERIFIED}]")
    print(f"{'block':28s} " + " ".join(f"{m['model_id']:>17s}" for m in ALL_MODELS) + "  total")
    for bi, (ph, cond, run) in enumerate(BLOCKS):
        row = [sum(1 for s in specs if s["block"] == bi and s["model"]["model_id"] == m["model_id"]) for m in ALL_MODELS]
        print(f"{BLOCK_LABELS[bi]:>4s}. Phase {ph} {cond} run {run} ({BLOCK_PANEL[bi]:2s})    "
              + " ".join(f"{x:17d}" for x in row) + f"  {sum(row):5d}")
    print(f"\\nTOTAL calls: {len(specs)} (expected {expected}) -> {'OK' if len(specs) == expected else 'MISMATCH'}")
    print("by model:", {m["model_id"]: sum(1 for s in specs if s["model"]["model_id"] == m["model_id"]) for m in ALL_MODELS},
          " modes:", {m["model_id"]: m["mode"] for m in ALL_MODELS})
    print("by condition:", dict(Counter(s["condition"] for s in specs)), " by phase:", dict(Counter(s["phase"] for s in specs)))
    print("\\nworst-case reservation per request (USD; input/output/searches at the practical bounds of budget_v0_47.WORST):")
    for m in ALL_MODELS:
        print(f"  {m['model_id']:17s} {m['mode']:8s} S0 {BG.worst_case(m['model_id'], 'S0', m['mode']):.3f}"
              f"  S1 {BG.worst_case(m['model_id'], 'S1', m['mode']):.3f}")
    print(f"budget: pause at ${BG.PAUSE_AT_USD:.0f}, hard stop at ${BG.BUDGET_CAP_USD:.0f}; judge reserve ${BG.JUDGE_RESERVE_USD:.2f}"
          f"; projection pause after block B-S1 run 1")
    try:
        d = json.loads(COST_ESTIMATE_PATH.read_text(encoding="utf-8"))["designs"]
        k = next(iter(d))
        print(f"cost estimate (r3, cost_t6_r2.py, t6 prices, Carbon S0 only; {k}): central ${d[k]['central']:.2f}, high ${d[k]['high']:.2f}")
    except Exception as e:
        print(f"cost estimate unavailable: {type(e).__name__}: {e}")
    print(f"window: first call not before {WINDOW_START.isoformat()}; no new request after the earlier of "
          f"{WINDOW_HOURS} h from the first call and {WINDOW_HARD_END.isoformat()}")
    print(f"availability record required before --collect: {AVAILABILITY_PATH.relative_to(ROOT)}")
    print("nothing sent.")
    return 0 if len(specs) == expected else 1'''

ACQ_REPS = [
    ("import budget_v0_45 as BG  # noqa: E402", "import budget_v0_47 as BG  # noqa: E402"),
    ('PROBES_PATH = ROOT / "osf" / "v45" / "prereg" / "probes_v0_45.jsonl"',
     'PROBES_PATH = ROOT / "osf" / "v45" / "prereg" / "probes_v0_45.jsonl"   # t6 r1 section 4.1; byte copy to osf/v47 at the scaffold'),
    ('RAW_PATH = ROOT / "osf" / "v45" / "data" / "t5_raw.jsonl"', 'RAW_PATH = ROOT / "osf" / "v47" / "data" / "t6_raw.jsonl"'),
    ('STATE_PATH = ROOT / "osf" / "v45" / "data" / "t5_budget_state.json"',
     'STATE_PATH = ROOT / "osf" / "v47" / "data" / "t6_budget_state.json"'),
    ('FEASIBILITY_PATH = ROOT / "osf" / "v45" / "prereg" / "feasibility_not_run_v0_45.json"',
     'FEASIBILITY_PATH = ROOT / "osf" / "v47" / "prereg" / "feasibility_not_run_v0_47.json"'),
    ('ANCHOR_PATH = ROOT / "osf" / "v45" / "anchor" / "osf_anchor_v0_45.json"',
     'ANCHOR_PATH = ROOT / "osf" / "v47" / "anchor" / "osf_anchor_v0_47.json"'),
    ('PREREG_TAG = "v0.45-prereg-r1"', 'PREREG_TAG = "v0.47-prereg-r1"   # provisional number (t6 r1 header)'),
    ("PANEL = [\n", PANEL_HEAD + "\n"),
    ('    {"model_id": "gemini-4-argon", "provider": "google", "mode": "standard"},\n]\n', EXTRA),
    ('BLOCKS = [("B", "S0", 1), ("B", "S0", 2), ("B", "S0", 3), ("A", "S0", 1), ("B", "S1", 1), ("B", "S1", 2), ("B", "S1", 3)]',
     BLOCKS_NEW),
    ("EXPECTED_TOTAL = 876", "EXPECTED_TOTAL = 966   # 786 N3 (Google S0 only) + 180 extra-arm calls (section 4.2, r3)"),
    ('BATCH_LOG = ROOT / "osf" / "v45" / "data" / "t5_batches.jsonl"',
     'BATCH_LOG = ROOT / "osf" / "v47" / "data" / "t6_batches.jsonl"'),
    ("WINDOW_START = datetime(2026, 12, 3, 6, 0, 0, tzinfo=timezone.utc)        # Thu 2026-12-03 00:00 US Central",
     "WINDOW_START = datetime(2027, 2, 12, 6, 0, 0, tzinfo=timezone.utc)        # Fri 2027-02-12 00:00 US Central"),
    ("WINDOW_HARD_END = datetime(2026, 12, 7, 5, 59, 59, tzinfo=timezone.utc)   # Sun 2026-12-06 23:59:59 US Central",
     "WINDOW_HARD_END = datetime(2027, 2, 15, 5, 59, 59, tzinfo=timezone.utc)   # Sun 2027-02-14 23:59:59 US Central"),
    ('AVAILABILITY_PATH = ROOT / "osf" / "v45" / "data" / "t5_availability_v0_45.json"',
     'AVAILABILITY_PATH = ROOT / "osf" / "v47" / "data" / "t6_availability_v0_47.json"'),
    ('REFUSED: the t5 window opens', 'REFUSED: the t6 window opens'),
    ('REFUSED: the t5 window closed', 'REFUSED: the t6 window closed'),
    ('for budget_v0_45.record_cost (= budget_v0_42.record_cost)', 'for budget_v0_47.record_cost (= budget_v0_42.record_cost)'),
    ('ids = {f"v45-{i:04d}-a{att}"', 'ids = {f"v47-{i:04d}-a{att}"'),
    ('groups = [[s for s in todo if s["model"]["model_id"] == m["model_id"]] for m in PANEL]',
     'groups = [[s for s in todo if s["model"]["model_id"] == m["model_id"]] for m in ALL_MODELS]'),
    ("not (started & set(BLOCKS[bi + 1:]))", "not (started & set(BLOCK_KEYS[bi + 1:]))"),
    ('log(f"block {bi + 1} {block}: {len(todo)} calls to send; {ledger.summary()}")',
     'log(f"block {BLOCK_LABELS[bi]} {block} {BLOCK_PANEL[bi]}: {len(todo)} calls to send; {ledger.summary()}")'),
    ('log(f"HALT ({st}) in block {bi + 1}: {ledger.summary()}")', 'log(f"HALT ({st}) in block {BLOCK_LABELS[bi]}: {ledger.summary()}")'),
    ('log(f"PAUSE (projection) after block {bi + 1}: {ledger.summary()}")',
     'log(f"PAUSE (projection) after block {BLOCK_LABELS[bi]}: {ledger.summary()}")'),
    ('out = {"phase": "v0.45", "purpose"', 'out = {"phase": "v0.47", "purpose"'),
    ("    window_open_guard()\n    availability_guard()\n    commit = prereg_guard()",
     "    models_reverified_guard()\n    window_open_guard()\n    dropped = availability_guard()\n    commit = prereg_guard()"),
    ("    specs = build_specs(load_probes())\n    write = make_writer(RAW_PATH)",
     "    specs = build_specs(load_probes(), drop=dropped)\n    write = make_writer(RAW_PATH)"),
    ('ap = argparse.ArgumentParser(description="AIAS v0.45 t5 acquisition (pre-registration r1)")',
     'ap = argparse.ArgumentParser(description="AIAS v0.47 (provisional) t6 acquisition (pre-registration draft; not locked)")'),
    ('sys.exit("REFUSED: v0.45 sends no feasibility call (pre-registration section 4.3)")',
     'sys.exit("REFUSED: t6 sends no feasibility call before its lock (the free models-list check is separate, section 4.3)")'),
]
STARTED_FN = '''def blocks_started(raw_path):
    """Block key (phase, condition, run, panel tag) of every block with at least one raw line. The panel tag ("X" for
    an extra arm, else "N3") keeps block 4x apart from blocks 1-3, which share its (phase, condition, run)."""
    extra = {m["model_id"] for m in EXTRA_ARMS}
    out = set()
    if raw_path.exists():
        for line in raw_path.read_text(encoding="utf-8").splitlines():
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue
            out.add((r.get("phase"), r.get("condition"), r.get("run"),
                     "X" if (r.get("model_requested") or r.get("model")) in extra else "N3"))
    return out'''

ACQ_FUNCS = [("availability_guard", AVAIL_FN), ("build_specs", BUILD_FN), ("dry_run", DRY_FN),
             ("blocks_started", STARTED_FN)]

BUD_DOC = '''"""
budget_v0_47.py -- AIAS(TM) v0.47 (provisional number; t6 wave, pre-registration DRAFT, not locked): price table, cost
of a call from its ACTUAL recorded usage, and the collection budget guard (pause at $80, hard stop at $100).
GENERATED by osf/t6_draft/scripts/_fork_v0_47.py from osf/v45/scripts/budget_v0_45.py at tag v0.45-prereg-r1 (commit
f827d9d; see that file's docstring for every page and price read for t4 and t5). Changed: this docstring; PROVIDER and
TOKEN_PRICES gain the t6 extra arm GPT-6.2 Astra (gpt-6.2-astra, $8 / $40 standard, $4 / $20 batch; OpenAI pricing
page read 2026-11-30, t6 r1 section 4.5) and Google's slot Gemini 4 Carbon (gemini-4-carbon, $4 / $20 standard, thinking
tokens billed as output like Argon's; Google's pricing page read 2026-12-12, t6 r2 section 4.5); SOURCES_T6 lists the
pages read for t6 r1 and r2. Claude Opus 5.5 (the other extra arm) was already priced in v0.45 ($4 / $20, batch
$2 / $10), unchanged on 2026-11-30. Gemini 4 Argon stays in the table, at its two dated prices, so that t4's records
can still be priced. Every function, the worst case,
the judge reserve ($2.50) and Ledger are unchanged (tests/test_acquire_v0_47.py checks the function sources).

Why this module exists: budget_v0_45.record_cost returns $0.00 for a model missing from PROVIDER, so collecting
gpt-6.2-astra under v0.45's table would leave its spend out of the $80 / $100 guard.

PRICES TODO: every price here is re-read on the vendors' pages at pre-registration (planned near 2027-02-05) and the
section 4.5 estimate re-run from t5's recorded usage [T5-PENDING]; Gemini 4 Argon's 2026-12-01 price change applies,
and Carbon's search-on cost per call is unmeasured until the lock-day checks (r2 section 4.5).
"""'''

BUD_REPS = [
    ('"gpt-6-astra": "openai", "gemini-4-argon": "google"}',
     '"gpt-6-astra": "openai", "gpt-6.2-astra": "openai", "gemini-4-argon": "google",\n            "gemini-4-carbon": "google"}'),
    ('    "gpt-6-astra": {"standard": (10.0, 50.0), "batch": (5.0, 25.0)},\n',
     '    "gpt-6-astra": {"standard": (10.0, 50.0), "batch": (5.0, 25.0)},\n'
     '    "gpt-6.2-astra": {"standard": (8.0, 40.0), "batch": (4.0, 20.0)},   # t6 extra arm (read 2026-11-30; TODO re-read)\n'),
    ('    "gemini-4-argon": {"standard": (2.0, 10.0)},\n',
     '    "gemini-4-argon": {"standard": (2.0, 10.0)},\n'
     '    "gemini-4-carbon": {"standard": (4.0, 20.0)},   # t6 Google slot (read 2026-12-12; TODO re-read); batch not used\n'),
    ('ACCESSED_V45 = "2026-11-10"\n',
     'ACCESSED_V45 = "2026-11-10"\n'
     'ACCESSED_T6 = "2026-11-30"   # t6 r1; TODO: re-read at pre-registration (near 2027-02-05)\n'
     'ACCESSED_T6_GOOGLE = "2026-12-12"   # t6 r2: Google pages below (Gemini 4 Carbon), read 19:22 UTC\n'
     'SOURCES_T6 = {\n'
     '    "openai_pricing": "https://developers.openai.com/api/docs/pricing",\n'
     '    "openai_models": "https://developers.openai.com/api/docs/models",\n'
     '    "openai_gpt_6_2_astra": "https://developers.openai.com/api/docs/models/gpt-6.2-astra.md",\n'
     '    "openai_changelog": "https://developers.openai.com/api/docs/changelog",\n'
     '    "anthropic_pricing": "https://platform.claude.com/docs/about-claude/pricing",\n'
     '    "anthropic_model_deprecations": "https://platform.claude.com/docs/en/about-claude/model-deprecations",\n'
     '    "google_vertex_pricing": "https://cloud.google.com/vertex-ai/generative-ai/pricing",\n'
     '    "google_ai_studio_deprecations": "https://aistudio.google.com/docs/deprecations",\n'
     '    "google_ai_studio_changelog": "https://aistudio.google.com/docs/changelog",\n'
     '    "google_ai_studio_pricing": "https://aistudio.google.com/docs/pricing",\n'
     '    "google_gemini_4_carbon": "https://aistudio.google.com/docs/models/gemini-4-carbon",\n'
     '    "google_whats_new_gemini_4_carbon": "https://aistudio.google.com/docs/whats-new-gemini-4-carbon",\n'
     '}\n'),
]


def build_acquire():
    acq = replace_docstring(src("acquire_v0_45.py"), ACQ_DOC)
    acq = apply(acq, ACQ_REPS, "acquire")
    for name, new in ACQ_FUNCS:
        acq = replace_function(acq, name, new)
    return acq


def build_budget():
    return apply(replace_docstring(src("budget_v0_45.py"), BUD_DOC), BUD_REPS, "budget")


def main():
    acq, bud = build_acquire(), build_budget()
    (HERE / "acquire_v0_47.py").write_text(acq, encoding="utf-8")
    (HERE / "budget_v0_47.py").write_text(bud, encoding="utf-8")
    left = [ln for ln in acq.splitlines() if ("v45" in ln or "0_45" in ln or "t5" in ln)
            and "probes_v0_45" not in ln and "acquire_v0_45.py" not in ln and "v0.45" not in ln]
    print("acquire_v0_47.py and budget_v0_47.py written; remaining v45/t5 references in acquire:", left or "none")
    return 0


if __name__ == "__main__":
    sys.exit(main())
