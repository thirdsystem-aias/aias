#!/usr/bin/env python3
"""
run_acquisition_v48.py - Option B legacy round (L5), study v0.48. LOGGING SHELL over the
five verbatim t1 runners, forked from osf/v41/scripts/run_acquisition_v41.py (t3).

What is the same as t3: each runner is imported unchanged and its OWN phase functions
are called, in t3's order (v20, v21, v22, v23, v19), with t3's arguments (6 workers);
probe text, frame order, call parameters and output schemas are the runners' own.

What this fork adds (nothing inside a runner is edited):
  1. M2 filter: Claude Sonnet 4.5 (`claude-sonnet-4-5`) is taken out of each runner's
     model list from outside (v20/v21: the registry dict passed in; v22: the registry
     its loader returns; v23: the module's MODELS list; v19: a filtered copy of the
     query batch). 6 x 142 = 852 calls become 5 x 142 = 710.
  2. Budget guard (guard_v48.py) around every SDK call: reservation before the call,
     recorded usage after it; pause at $5, hard stop at $10.
  3. Provenance sidecar (v48_provenance.py) per SDK call: alias, returned model id
     (MC_Served), finish reason, input/output/thinking tokens, cost, cumulative spend.
  4. Probe-hash gate: the eight SHA-256 values of osf/v41/prereg/acquisition_manifest_v41.md
     are checked before any call; a substrate whose files do not match is not run.
  5. One-collection check: refuses to start while another paid collection runs on the
     machine (its own process and its ancestors excluded).
  6. Output to --data-dir (default osf/v48/data); v22 is given the hashed pre-reg module
     path explicitly (--prereg), byte-identical to the file t3 read from the default path.

Usage (real run, on the pre-registered date only):
  AIAS_ROOT=<worktree> python3 osf/v48/scripts/run_acquisition_v48.py --substrate all
"""
import argparse
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT", str(Path.home() / "aias")))
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import v48_provenance as PROV          # noqa: E402
import guard_v48 as G                  # noqa: E402

EXCLUDE = {"claude-sonnet-4-5"}        # slot M2, retired Nov 30, 2026
ORDER = ["v20", "v21", "v22", "v23", "v19"]   # t3's order (run_acquisition_v41 SUBSTRATES)

# acquisition_manifest_v41.md, eight probe-artifact hashes (t3)
MANIFEST = {
    "v19": {"osf/v19/phase_a_queries.jsonl": "276f8f5c16a9b28e813842601b5ecc416b78e6948bfefdf2df7d617b658c687e",
            "osf/v19/phase_b_queries.jsonl": "75e4838dee08d6862118b6d4ef19d3f38b2d061e8059afc402eab88f874c4188",
            "osf/v19/thresholds_v0_19.json": "542fd89b9406d18bb8635baa64d99fa1ce0999cd183f16aa56d3fb023cf6aa61"},
    "v20": {"prereg/v0_20_registry.json": "eb9559eaa6595eaf588dc5ec26c5c742d14c91d4ea93aaedd1e4577e3fa25782"},
    "v21": {"prereg/v0_21_registry.json": "45efbae5db983c24e00ad30d4b66369e685857295e8fd292a0ee0ca73349b5d3"},
    "v22": {"prereg/v0_22_automotive_content.py": "431f919c809c6260815b9a7a10fe14cb915ae2ce67660aaa6ef48227783d66b9",
            "scripts/run_acquisition_v22.py": "59f711b82efb0846f8305e7d84423667571e819aa80ad071edb01c9b1c883cfe"},
    "v23": {"scripts/acquire_v0_23.py": "7056f4fa88a9c2e353421f9a967470375db77f5f4a17603115810681b87152da"},
}

PAID_PATTERNS = ["run_acquisition_v", "acquire_v0_", "collect_v0_", "run_t3_chain",
                 "run_v0_19.py", "arm_kit", "acquire_phase_", "pull_v"]

GUARD = None
FILTER_ON = True


def keep(models):
    return [m for m in models if m not in EXCLUDE] if FILTER_ON else list(models)


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def hash_gate():
    out, ok = {}, True
    for sub, files in MANIFEST.items():
        for rel, want in files.items():
            got = sha256(ROOT / rel) if (ROOT / rel).exists() else None
            out[rel] = {"expected": want, "found": got, "match": got == want}
            ok = ok and got == want
    return ok, out


def other_paid_collections():
    """Processes that look like a paid collection, other than this process and its ancestors."""
    mine, pid = set(), os.getpid()
    rows = subprocess.run(["ps", "-axo", "pid=,ppid=,command="], capture_output=True, text=True).stdout
    table = {}
    for line in rows.splitlines():
        parts = line.strip().split(None, 2)
        if len(parts) == 3:
            table[int(parts[0])] = (int(parts[1]), parts[2])
    while pid in table and pid not in mine:
        mine.add(pid)
        pid = table[pid][0]
    return [f"{p} {c[:120]}" for p, (pp, c) in table.items()
            if p not in mine and any(s in c for s in PAID_PATTERNS)]


# ---------------------------------------------------------------- SDK boundary
def _prompt_chars_msgs(a, k):
    return sum(len(str(m.get("content", ""))) for m in k.get("messages", []))


def _prompt_chars_google(a, k):
    c = a[0] if a else k.get("contents", "")
    return len(str(c))


def _cap_kw(a, k):
    return k.get("max_tokens")


def _cap_google_old(a, k):
    gc = k.get("generation_config")
    if gc is None and len(a) > 1:
        gc = a[1]
    if gc is None:
        return None
    return gc.get("max_output_tokens") if isinstance(gc, dict) else getattr(gc, "max_output_tokens", None)


def _cap_google_new(a, k):
    return getattr(k.get("config"), "max_output_tokens", None)


def _meta(r):
    """finish reason, input, output, thinking tokens; None where not reported."""
    fr = it = ot = tt = None
    try:
        if hasattr(r, "stop_reason"):                      # anthropic
            fr = r.stop_reason
            u = getattr(r, "usage", None)
            it, ot = getattr(u, "input_tokens", None), getattr(u, "output_tokens", None)
        elif hasattr(r, "choices"):                         # openai
            fr = r.choices[0].finish_reason if r.choices else None
            u = getattr(r, "usage", None)
            it, ot = getattr(u, "prompt_tokens", None), getattr(u, "completion_tokens", None)
        else:                                               # google (both SDKs)
            c = getattr(r, "candidates", None) or []
            fr = getattr(c[0], "finish_reason", None) if c else None
            fr = getattr(fr, "name", fr)
            u = getattr(r, "usage_metadata", None)
            it = getattr(u, "prompt_token_count", None)
            ot = getattr(u, "candidates_token_count", None)
            tt = getattr(u, "thoughts_token_count", None)
    except Exception:
        pass
    return fr, it, ot, tt


def _mk(orig, alias_from, id_from, chars_from, cap_from):
    def wrap(self, *a, **k):
        alias = alias_from(self, k)
        cap = cap_from(a, k)
        rid = GUARD.reserve(alias, chars_from(a, k), cap)      # raises GuardBlocked: not sent
        try:
            r = orig(self, *a, **k)
        except Exception:
            GUARD.release(rid)
            raise
        fr, it, ot, tt = _meta(r)
        cost, cum = GUARD.settle(rid, alias, it, ot, tt)
        PROV.record(alias, id_from(r), fr, it, ot, tt, cap, cost, cum)
        return r
    wrap._v48 = True
    return wrap


def install_sdk_wrappers():
    from anthropic.resources.messages import Messages
    if not getattr(Messages.create, "_v48", False):
        Messages.create = _mk(Messages.create, lambda s, k: k.get("model"),
                              lambda r: getattr(r, "model", None), _prompt_chars_msgs, _cap_kw)
    from openai.resources.chat.completions import Completions
    if not getattr(Completions.create, "_v48", False):
        Completions.create = _mk(Completions.create, lambda s, k: k.get("model"),
                                 lambda r: getattr(r, "model", None), _prompt_chars_msgs, _cap_kw)
    import google.generativeai as gga
    if not getattr(gga.GenerativeModel.generate_content, "_v48", False):
        gga.GenerativeModel.generate_content = _mk(
            gga.GenerativeModel.generate_content, lambda s, k: getattr(s, "model_name", None),
            lambda r: getattr(r, "model_version", None), _prompt_chars_google, _cap_google_old)
    from google.genai.models import Models
    if not getattr(Models.generate_content, "_v48", False):
        Models.generate_content = _mk(
            Models.generate_content, lambda s, k: k.get("model"),
            lambda r: getattr(r, "model_version", None), _prompt_chars_google, _cap_google_new)
    print("  wrapped: anthropic, openai, google.generativeai, google.genai (guard + provenance)")


# ---------------------------------------------------------------- runners
def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


def run_v20_like(data, modpath, modname, registry_path, substrate):
    m = _load(str(modpath), modname)
    reg = json.load(open(registry_path))
    reg["reference_panel"] = keep(reg["reference_panel"])
    outdir = data / substrate
    outdir.mkdir(parents=True, exist_ok=True)
    PROV.set_context(substrate, "A")
    m.run_phase_a(reg, outdir / "phase_a_results.csv", 6, False)
    PROV.set_context(substrate, "B")
    m.run_phase_b(reg, outdir / "phase_b_results.csv", 6, False)


def run_v22(data):
    m = _load(str(ROOT / "scripts/run_acquisition_v22.py"), "racq_v22")
    orig = m.load_prereg_module

    def load_filtered(path):
        reg = orig(path)
        reg["reference_panel"] = keep(reg["reference_panel"])
        return reg
    m.load_prereg_module = load_filtered
    outdir = data / "v22"
    outdir.mkdir(parents=True, exist_ok=True)
    for phase, label in [("a", "A"), ("b", "B")]:
        PROV.set_context("v22", label)
        sys.argv = ["racq_v22", "--output-dir", str(outdir), "--phase", phase,
                    "--prereg", str(ROOT / "prereg/v0_22_automotive_content.py")]
        m.main()


def run_v23(data):
    m = _load(str(ROOT / "scripts/acquire_v0_23.py"), "racq_v23")
    m.MODELS = [x for x in m.MODELS if not (FILTER_ON and x["model_id"] in EXCLUDE)]
    outdir = data / "v23"
    outdir.mkdir(parents=True, exist_ok=True)
    m.OUTPUT_DIR = outdir
    for flag, label in [("--phase-a-only", "A"), ("--phase-b-only", "B")]:
        PROV.set_context("v23", label)
        sys.argv = ["racq_v23", flag]
        m.main()


def run_v19(data):
    m = _load(str(ROOT / "osf/v19/run_v0_19.py"), "racq_v19")
    outdir = data / "v19"
    (outdir / "_inputs").mkdir(parents=True, exist_ok=True)
    m.PHASE_A_RESPONSES = outdir / "phase_a_responses.jsonl"
    m.PHASE_B_RESPONSES = outdir / "phase_b_responses.jsonl"
    for src, resp, label in [(m.PHASE_A_QUERIES, m.PHASE_A_RESPONSES, "A"),
                             (m.PHASE_B_QUERIES, m.PHASE_B_RESPONSES, "B")]:
        inp = src
        if FILTER_ON:
            inp = outdir / "_inputs" / (Path(src).stem + "_L5.jsonl")
            with open(src) as fi, open(inp, "w") as fo:
                for line in fi:
                    if line.strip() and json.loads(line)["panel_model"] not in EXCLUDE:
                        fo.write(line)
        PROV.set_context("v19", label)
        m.run_phase(inp, resp, label)


def main():
    global GUARD, FILTER_ON
    ap = argparse.ArgumentParser()
    ap.add_argument("--substrate", required=True, help="v19|v20|v21|v22|v23|all")
    ap.add_argument("--data-dir", default=str(ROOT / "osf/v48/data"))
    ap.add_argument("--no-filter", action="store_true", help="TESTS ONLY: t3's six-model call set")
    ap.add_argument("--skip-overlap-check", action="store_true", help="TESTS ONLY")
    ap.add_argument("--append", action="store_true", help="resume an interrupted run (logged)")
    args = ap.parse_args()
    FILTER_ON = not args.no_filter
    data = Path(args.data_dir)
    data.mkdir(parents=True, exist_ok=True)
    sidecar = data / "v48_provenance.csv"
    if sidecar.exists() and not args.append:
        sys.exit(f"refused: {sidecar} exists (use --append only for a logged resume)")
    ok, hashes = hash_gate()
    (data / "probe_hash_check_v48.json").write_text(json.dumps(hashes, indent=1))
    n_ok = sum(1 for h in hashes.values() if h["match"])
    print(f"probe-hash gate: {n_ok} of {len(hashes)} match")
    if not ok:
        sys.exit("refused: probe-hash gate failed; no call sent")
    if not args.skip_overlap_check:
        others = other_paid_collections()
        if others:
            sys.exit("refused: another paid collection is running: " + "; ".join(others))
    prior = 0.0
    state_path = data / "budget_state_v48.json"
    if args.append and state_path.exists():
        prior = json.loads(state_path.read_text())["spent_usd"]
    GUARD = G.Guard(state_path=state_path, spent=prior)
    PROV.set_sidecar(sidecar)
    install_sdk_wrappers()
    runners = {
        "v20": lambda: run_v20_like(data, ROOT / "scripts/run_acquisition_v20.py", "racq_v20",
                                    ROOT / "prereg/v0_20_registry.json", "v20"),
        "v21": lambda: run_v20_like(data, ROOT / "scripts/run_acquisition_v21.py", "racq_v21",
                                    ROOT / "prereg/v0_21_registry.json", "v21"),
        "v22": lambda: run_v22(data), "v23": lambda: run_v23(data), "v19": lambda: run_v19(data),
    }
    targets = ORDER if args.substrate == "all" else [args.substrate]
    done = []
    for s in targets:
        if GUARD.state != "running":
            print(f"guard {GUARD.state}: {s} and later substrates not started")
            break
        runners[s]()
        done.append(s)
    GUARD._save()
    summary = {"filter_on": FILTER_ON, "substrates_run": done, "guard_state": GUARD.state,
               "spent_usd": round(GUARD.spent, 8), "blocked_calls": GUARD.blocked,
               "max_committed_usd": round(GUARD.max_committed, 8), "hash_gate": f"{n_ok}/{len(hashes)}"}
    (data / "run_summary_v48.json").write_text(json.dumps(summary, indent=1))
    print("run_acquisition_v48:", json.dumps(summary))


if __name__ == "__main__":
    sys.exit(main())
