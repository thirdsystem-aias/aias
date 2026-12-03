#!/usr/bin/env python3
"""
code_v48.py - coder WRAPPER for the Option B legacy round (L5), study v0.48 (pre-registration section 2.4, 10).

Section 10 allows the wrapper exactly three things; this file does only (i) and (ii) ((iii) is score_v48.py):
  (i)  call t3's coder osf/v41/scripts/v41_code_t3.py UNCHANGED (loaded from its file, SHA-256 pinned below), with
       its module globals ROOT and DATA pointed at this worktree and osf/v48/data (the same output-path redirect
       t3's dispatcher used for its runners). It codes v0.19 (deterministic parse -> phase_{a,b}_results.csv) and
       v0.23 (score_v0_23.score_phase_b mentions; score_v0_23.score_phase_a recognition judge ->
       v23_phase_{a,b}_scored.json), exactly as at t3.
  (ii) send the v0.23 open answers (Phase A, 24 x 5 = 120) to claude-sonnet-5-5 with t5's request settings, through
       t5's proxy code_t5_v0_45.SuccessorJudgeClient, imported unchanged (no temperature; thinking between_tools;
       effort low; max_tokens as the locked coder passes it, 10). The swap is made from outside: while the locked
       coder runs, `anthropic.Anthropic` returns a JudgeSwap client (below) wrapping a real client.
JudgeSwap routes the three kinds of request the locked coder makes:
  - its alias-resolution probe (no system prompt; max_tokens 4) -> sent once to claude-sonnet-5-5 with t5's
    settings (the coder halts if the judge does not resolve; that check is kept);
  - recognition requests (system = score_v0_23.JUDGE_SYSTEM_PROMPT) -> SuccessorJudgeClient.create (sent);
  - elaboration requests from score_phase_b (system = ELABORATION_BATCH_SYSTEM) -> NOT sent: section 10(ii) allows
    only the open answers to go to the judge, and t4/t5 skipped this judge too (code_t4_v0_42 runs score_phase_b
    with dry_run=True). The locked function catches the refusal and records 0 for every elaboration; no section-4
    or section-5 statistic reads the elaboration field.
Every request that is sent goes through t3/L5's budget guard and the v48 provenance sidecar
(run_acquisition_v48.install_sdk_wrappers, unchanged), with spend starting from the acquisition's recorded spend
(osf/v48/data/budget_state_v48.json): pause $5, hard stop $10 (section 7). The locked acquisition files are not
modified: the coding step's guard state and sidecars are new files under osf/v48/data/coding/. t3's own provenance
tee (installed by the locked coder) is redirected there too, never to osf/v41/data.

Modes:
  --dry-run   plan only: counts the planned judge calls from the L5 raw files' structure (status and model fields;
              no answer text is read) and prints the cost estimate of section 7. Imports no SDK; sends nothing.
  --code      the coding run (paid, ~$0.35). Refuses unless: both v0.48 tags are on origin; the SHA-256 of this file
              and score_v48.py are recorded in osf/v48/postlock/DEVIATIONS_continued_v48.md; every pinned file
              matches; no other paid collection runs; the acquisition guard is "running"; nothing is coded yet.
              Writes osf/v48/data/coding/coding_record_v48.json.
Tests only: --data-dir and --test-skip-preconditions (fakes; see tests/test_code_score_v48.py).
Python: the system python3 (numpy/scipy, needed by scripts/score_v0_23.py at import; anthropic 0.102.0), as v0.45's
coder and J1 ran; ~/aias/.venv-v41 has no numpy.
"""
import argparse
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
V45 = HERE.parents[1] / "v45" / "scripts"
sys.path.insert(0, str(V45))
import code_t5_v0_45 as K45   # noqa: E402  (t5's proxy; imports v0.42's coder, which bootstraps ROOT / HOME shim)

ROOT = K45.ROOT
sys.path.insert(0, str(HERE))
import guard_v48 as G           # noqa: E402
import v48_provenance as PROV48  # noqa: E402

JUDGE = "claude-sonnet-5-5"
JUDGE_CALL_USD = 0.0028966       # section 7: J1 recorded $0.625662 for 216 calls
PREREG_TAG = "v0.48-prereg-r1"
ACQ_TAG = "v0.48-L5-acquisition-locked"
DATA = ROOT / "osf/v48/data"
POSTLOCK = ROOT / "osf/v48/postlock/DEVIATIONS_continued_v48.md"
EXPECTED_JUDGE_CALLS = 120       # section 2.4: 24 open answers x 5 models; sections 7 and 9
L5_MODELS = ["claude-opus-4-5", "gpt-4o", "gpt-4o-mini", "gemini-2.5-flash", "gemini-2.5-flash-lite"]

# Files the wrapper runs or relies on, unchanged since v0.45-scored f6827c7 / the v0.48 lock (SHA-256).
PINS = {
    "osf/v41/scripts/v41_code_t3.py": "448dc1404df4eb019ea1038c32b3a8c48bffbc8ab4a18e6f8d3080e7adfe3f88",
    "osf/v41/scripts/run_acquisition_v41.py": "c6b07e5bff76e13ec3d3f3fc6c2dfbcec5b26cf914a0c72cac8f1bdc2ba4fb7b",
    "osf/v41/scripts/v41_provenance.py": "6a311141f7c246ae719b04ea1da64746bb6a7080f47127abfa3fda206e5f0eb1",
    "osf/v45/scripts/code_t5_v0_45.py": "4c54fc890b138faa179c70bf9ff6f32b29b4542f34963a4a37da068236b80301",
    "osf/v42/scripts/code_t4_v0_42.py": "d0e4e685b5e3e1d983190726b5e88ef2b841b4589d5802ba67b86e31e4148220",
    "scripts/score_v0_23.py": "ee348a97e670ef0b602f216c6de72b3a648799ed1723b95c59a7e1b680f79d6e",
    "osf/v19/acquire_v0_19.py": "fe95dfed8a791e2e586bb3ecf2e4f2b2a7f1ea3d0727c258bec3c852d128ef44",
    "osf/v48/scripts/guard_v48.py": "1e27ab8188ca8d55908ad32e728ada0e06ba39538fc25e1b3e396d9586e01151",
    "osf/v48/scripts/v48_provenance.py": "268535cb73fa84b7e33209392e451b9ca60447478d9193d68270ef34a7394f91",
    "osf/v48/scripts/run_acquisition_v48.py": "b2afacaeeccbf514fb98a64fc132ef49d2df8164f2990b98d032e9a4de888ba0",
}


class Refused(RuntimeError):
    pass


class ElaborationNotSent(Exception):
    """Raised for score_v0_23's elaboration-judge request; the locked function catches it (elaborations -> 0)."""


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def outputs(data):
    return [data / "v19/phase_a_results.csv", data / "v19/phase_b_results.csv",
            data / "v23/v23_phase_a_scored.json", data / "v23/v23_phase_b_scored.json"]


def coding_dir(data):
    return data / "coding"


# ------------------------------------------------------------------ plan (no SDK, no answer text)
def plan(data=DATA):
    """Planned requests from the raw files' structure: status and model fields only."""
    a = json.load(open(data / "v23/v23_phase_a_raw.json", encoding="utf-8"))
    b = json.load(open(data / "v23/v23_phase_b_raw.json", encoding="utf-8"))
    per_model = {m: 0 for m in L5_MODELS}
    for r in a:
        if r.get("status") == "ok":
            per_model[r.get("model_id")] = per_model.get(r.get("model_id"), 0) + 1
    n_judge = sum(per_model.values())
    n_b_ok = sum(1 for r in b if r.get("status") == "ok")
    state = json.loads((data / "budget_state_v48.json").read_text())
    est = round(n_judge * JUDGE_CALL_USD, 5)
    return {
        "judge": JUDGE, "judge_settings": "t5's (code_t5_v0_45.SuccessorJudgeClient): no temperature, thinking "
                                         "between_tools, effort low, max_tokens 10",
        "recognition_judge_calls_planned": n_judge, "per_model": per_model,
        "expected_section_7": EXPECTED_JUDGE_CALLS, "matches_section_7": n_judge == EXPECTED_JUDGE_CALLS,
        "alias_resolution_probe_calls": 1,
        "elaboration_requests_sent": 0,
        "elaboration_requests_possible_not_sent": n_b_ok,
        "cost_estimate_usd": est, "cost_rule": f"{n_judge} x ${JUDGE_CALL_USD} (section 7)",
        "spend_before_coding_usd": state["spent_usd"], "guard_state_before": state["state"],
        "spend_after_estimate_usd": round(state["spent_usd"] + n_judge * JUDGE_CALL_USD, 8),
        "pause_usd": G.PAUSE_USD, "hard_stop_usd": G.HARD_STOP_USD,
        "network_calls_made_by_dry_run": 0,
    }


# ------------------------------------------------------------------ preconditions
def tags_on_origin():
    r = subprocess.run(["git", "-C", str(ROOT), "ls-remote", "--tags", "origin", PREREG_TAG, ACQ_TAG],
                       capture_output=True, text=True, timeout=60)
    return f"refs/tags/{PREREG_TAG}" in r.stdout and f"refs/tags/{ACQ_TAG}" in r.stdout


def pins_ok():
    bad = {rel: sha256(ROOT / rel) for rel, want in PINS.items() if sha256(ROOT / rel) != want}
    ok45, blob = K45.coder_blob_ok()
    if not ok45:
        bad["osf/v42/scripts/code_t4_v0_42.py (git blob)"] = blob
    return bad


def recorded_in_postlock():
    if not POSTLOCK.exists():
        return False, "postlock DEVIATIONS file missing"
    txt = POSTLOCK.read_text(encoding="utf-8")
    missing = [n for n in ("code_v48.py", "score_v48.py") if sha256(HERE / n) not in txt]
    return not missing, f"SHA-256 not recorded for {missing}" if missing else "ok"


def preconditions(data):
    if not tags_on_origin():
        raise Refused(f"tags {PREREG_TAG} and {ACQ_TAG} must be on origin")
    ok, why = recorded_in_postlock()
    if not ok:
        raise Refused(f"wrapper and scorer not recorded before use: {why}")
    bad = pins_ok()
    if bad:
        raise Refused(f"pinned files changed: {bad}")
    sys.path.insert(0, str(HERE))
    import run_acquisition_v48 as R48
    others = R48.other_paid_collections()
    if others:
        raise Refused("another paid collection is running: " + "; ".join(others))


# ------------------------------------------------------------------ the judge swap
class JudgeSwap:
    """anthropic.Anthropic stand-in handed to the locked coder while it runs (see module docstring)."""

    def __init__(self, inner):
        self.inner = inner
        self.successor = K45.SuccessorJudgeClient(inner, JUDGE)
        self.messages = self
        self.counts = {"probe_sent": 0, "recognition_sent": 0, "elaboration_not_sent": 0}
        self.probe_model = None

    def create(self, **kw):
        sc23 = sys.modules.get("sc23")
        system = kw.get("system")
        if system is None:                                   # the locked coder's alias-resolution probe
            PROV48.set_context("v23", "judge_probe")
            req = self.successor.request(**{**kw, "system": ""})
            req.pop("system")
            self.counts["probe_sent"] += 1
            resp = self.inner.messages.create(**req)
            self.probe_model = getattr(resp, "model", None)
            return resp
        if sc23 is not None and system == sc23.JUDGE_SYSTEM_PROMPT:
            PROV48.set_context("v23", "A_judge")
            self.counts["recognition_sent"] += 1
            return self.successor.create(**kw)
        self.counts["elaboration_not_sent"] += 1
        raise ElaborationNotSent("v0.48 section 10(ii): only the v0.23 open answers go to the judge; not sent")


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


def code(data=DATA, skip_preconditions=False):
    data = Path(data)
    cdir = coding_dir(data)
    done = [str(p) for p in outputs(data) + [cdir] if p.exists()]
    if done:
        raise Refused(f"coded once already (or partial outputs present): {done}")
    if not skip_preconditions:
        preconditions(data)
    state = json.loads((data / "budget_state_v48.json").read_text())
    if state["state"] != "running":
        raise Refused(f"acquisition guard state is {state['state']!r}")
    p = plan(data)
    cdir.mkdir(parents=True)
    record = {"status": "started", "plan": p, "data_dir": str(data), "pins": PINS,
              "wrapper_sha256": sha256(Path(__file__)), "python": sys.executable}
    rec_path = cdir / "coding_record_v48.json"
    rec_path.write_text(json.dumps(record, indent=1))

    # t3's provenance tee: preloaded, its sidecar redirected away from osf/v41/data
    prov41 = _load(ROOT / "osf/v41/scripts/v41_provenance.py", "v41_provenance")
    prov41.SIDECAR = cdir / "v41tee_provenance_coding.csv"
    # L5's guard and sidecar around every SDK call that is sent
    import run_acquisition_v48 as R48
    R48.GUARD = G.Guard(state_path=cdir / "budget_state_coding_v48.json", spent=state["spent_usd"])
    PROV48.set_sidecar(cdir / "v48_provenance_coding.csv")
    PROV48.set_context("v23", "judge_probe")
    R48.install_sdk_wrappers()

    import anthropic
    real = anthropic.Anthropic
    swaps = []

    def factory(*a, **k):
        s = JudgeSwap(real(*a, **k))
        swaps.append(s)
        return s

    m41 = _load(ROOT / "osf/v41/scripts/v41_code_t3.py", "v41_code_t3_locked")
    m41.ROOT, m41.DATA = ROOT, data
    status = "failed"
    try:
        m41.code_v19()
        anthropic.Anthropic = factory
        try:
            m41.code_v23()
        finally:
            anthropic.Anthropic = real
        status = "done"
    except SystemExit as e:
        status = f"halted: {e}"
        raise
    finally:
        counts = {k: sum(s.counts[k] for s in swaps) for k in ("probe_sent", "recognition_sent", "elaboration_not_sent")}
        R48.GUARD._save()
        record.update({"status": status, "requests": counts,
                       "probe_returned_model": next((s.probe_model for s in swaps if s.probe_model), None),
                       "spend_after_usd": round(R48.GUARD.spent, 8),
                       "coding_spend_usd": round(R48.GUARD.spent - state["spent_usd"], 8),
                       "guard_state_after": R48.GUARD.state, "blocked_calls": R48.GUARD.blocked,
                       "outputs_sha256": {str(o.relative_to(data)): sha256(o) for o in outputs(data) if o.exists()}})
        if (data / "v23/v23_phase_a_scored.json").exists():
            levels = {}
            for r in json.load(open(data / "v23/v23_phase_a_scored.json", encoding="utf-8")):
                d = levels.setdefault(r.get("model_id"), {})
                d[r.get("r_level")] = d.get(r.get("r_level"), 0) + 1
            record["r_levels_by_model"] = levels
        rec_path.write_text(json.dumps(record, indent=1))
    print(f"code_v48: {status}; requests {record['requests']}; coding spend ${record['coding_spend_usd']}; "
          f"record -> {rec_path}")
    return record


def main(argv=None):
    ap = argparse.ArgumentParser(description="v0.48 coder wrapper (t3's coder + t5's successor judge)")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--dry-run", action="store_true")
    g.add_argument("--code", action="store_true")
    ap.add_argument("--data-dir", default=None, help="TESTS ONLY (fakes)")
    ap.add_argument("--test-skip-preconditions", action="store_true", help="TESTS ONLY (fakes)")
    ap.add_argument("--out", default=None, help="--dry-run: also write the plan as JSON here")
    a = ap.parse_args(argv)
    data = Path(a.data_dir) if a.data_dir else DATA
    if (a.data_dir or a.test_skip_preconditions) and data.resolve() == DATA.resolve():
        ap.error("--data-dir / --test-skip-preconditions are for fake data only")
    if a.dry_run:
        p = plan(data)
        print(json.dumps(p, indent=1))
        if a.out:
            Path(a.out).write_text(json.dumps(p, indent=1) + "\n")
        return 0
    try:
        code(data, skip_preconditions=a.test_skip_preconditions)
    except Refused as e:
        print(f"[v48] REFUSED: {e}", file=sys.stderr)
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
