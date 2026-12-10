#!/usr/bin/env python3
"""code_v0_64.py -- AIAS(TM) v0.64 "Muse Spark" (r2): codes the raw answers (PRE_REGISTRATION_v0_64.md section 5.1).

Nothing new is invented; every coder is a locked one, called unchanged:
  Part 1 mentions / recognition : v0.42's coder code_t4_v0_42.py (git blob 2d36735d, refused if it differs), run as its own
                                  process by code_predictors_v0_46.run_v42_coder (judge OFF, keyless child).
  v0.23 spirits recognition     : the v0.23 judge's rubric through v0.42's coder and v0.45's SuccessorJudgeClient, with the
                                  successor judge that passed J1 (judge_spirits_v0_46.py). Live only after the lock
                                  (`--judge live`); `--judge fake` (a local stand-in) is for rehearsal and is refused on
                                  the real raw file. No `--judge`: the spirits are not coded and their 24 units leave
                                  every test (section 5.1).
  Part 2 choices                : v0.46's code_v0_46.py, deterministic, on the choice line only.
  Predictors (Muse's own)       : predictors_v0_46.compute (v1.14's code at 3129674, unchanged) with the panel [pinned id],
                                  so P = 100 (C_P + 2 pi_hat) / 3 with C_P in {0, 1} (section 2.1).
A raw line whose response carried a search / tool / citation field (status "nosearch", MC_NoSearch) is never coded as an
answer (coded MISSING, reason nosearch); a served-id mismatch is MISSING (reason served_model, as v0.46's coder does).
NO MODEL IS CALLED here except the spirits judge under `--judge live`.

Usage:
  python3 code_v0_64.py --raw RAW.jsonl --out CODED_DIR [--probes PROBES] [--judge fake|live] [--model ID]
"""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "v46" / "scripts"))
import config_v0_64 as CFG  # noqa: E402
import judge_spirits_v0_46 as JS  # noqa: E402  (pure helpers; the judge part imports v0.45/v0.42 on demand)
import code_predictors_v0_46 as CP  # noqa: E402

ROOT = HERE.parents[2]
REAL_DATA = ROOT / "osf" / "v64" / "data"


def read_jsonl(path):
    return [json.loads(ln) for ln in open(path, encoding="utf-8") if ln.strip()]


def final_lines(raw):
    """One line per call_id: the last answered attempt, else the last attempt (= v0.42 dedupe_calls)."""
    best = {}
    for r in raw:
        cid = r.get("call_id")
        ans = r.get("status", "ok") == "ok" and bool((r.get("text") or "").strip()) and not r.get("error")
        if cid not in best or ans or not (best[cid].get("status", "ok") == "ok" and (best[cid].get("text") or "").strip()):
            best[cid] = r
    return list(best.values())


def model_id_of(raw):
    ids = sorted({r.get("model_requested") for r in raw if r.get("model_requested")})
    if len(ids) != 1:
        raise SystemExit(f"[v64] raw file names {len(ids)} requested model ids {ids}; exactly one is expected")
    return ids[0]


SUBS5 = ("v19", "v20", "v21", "v22", "v23")


def run_v42_coder_five(raw_records, out_dir, timeout=900, log=print):
    """code_predictors_v0_46.run_v42_coder with the five omnibus substrates (v0.46 coded four: Part 1 here keeps the
    audiophile headphones). Same child process, same blob check, judge OFF, every API-key variable removed."""
    import os
    import subprocess
    import tempfile
    CP.verify_coder()
    pred = CP.predictor_lines(raw_records)
    if not pred:
        raise CP.CoderHalt("no predictor lines in the raw file")
    bad = sorted({r.get("substrate") for r in pred} - set(SUBS5))
    if bad:
        raise CP.CoderHalt(f"substrates outside the five: {bad}")
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="v64_pred_raw_") as tmp:
        p = Path(tmp) / "v64_predictor_lines.jsonl"
        CP.write_jsonl(pred, p)
        cmd = [CP.PY, str(CP.V42_CODER), "--raw", str(p), "--out", str(out_dir)]
        assert "--judge" not in cmd
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, env=CP.keyless_env(), cwd=str(ROOT))
    if r.returncode != 0:
        raise CP.CoderHalt(f"v0.42 coder exit {r.returncode}: {(r.stderr or r.stdout).strip()[-600:]}")
    log(f"[v64] v0.42 coder: {r.stdout.strip()}")
    return len(pred), r.stdout


def code_choices(raw, probes_path):
    """v0.46's coder on the choice lines (final attempt per call). -> coded records (jsonl-ready)."""
    import code_v0_46 as C46
    probes = C46.choice_probes(probes_path)
    lines = [r for r in final_lines(raw) if r.get("part") == "choice"]
    coded = C46.code_all(lines, probes)
    by_id = {r["call_id"]: r for r in lines}
    for c in coded:
        src = by_id.get(c["call_id"], {})
        if src.get("mc_nosearch"):
            c.update(code="MISSING", reason="nosearch", nosearch=True)
        c["block"] = src.get("block")
    return coded


QUOTE_MAP = {"\u2019": "'", "\u2018": "'"}     # review W36 item 2 (S-Q, v0.45 DEVIATIONS Entry 2): U+2019 and U+2018 -> U+0027
_QT = str.maketrans(QUOTE_MAP)


def normalise(text):
    return text.translate(_QT) if isinstance(text, str) else text


def map_raw(raw):
    """Copies of the raw lines with the ANSWER text mapped (nothing else changes); the raw file itself is never altered."""
    return [dict(r, text=normalise(r["text"])) if isinstance(r.get("text"), str) else dict(r) for r in raw]


def curly_counts(raw):
    """Answered calls whose answer text holds U+2018 or U+2019, per block (reported beside every test)."""
    c = Counter()
    for r in final_lines(raw):
        if r.get("status", "ok") == "ok" and any(ch in (r.get("text") or "") for ch in QUOTE_MAP):
            c[r.get("block")] += 1
    return {b: c.get(b, 0) for b in CFG.BLOCK_ORDER}


def _code_variant(raw, model, out_dir, probes_path, judge, copy_v23_from, log):
    """Code one variant of the raw lines into out_dir: v0.42's coder (Part 1), the v0.23 judge (or the primary variant's v0.23
    Phase A rows copied, as v0.45's S-Q did), v0.46's choice coder, v0.46 predictors. -> (n_choices, judge record)."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    n, _so = run_v42_coder_five(raw, out_dir, log=log)
    judge_rec = None
    if judge:
        if judge == "fake":
            JS._block_network_and_keys()
            JS._v45()
            inner, model_j = JS.FakeJudge(), "claude-sonnet-5-5"
        else:
            import acquire_v0_64 as ACQ
            ACQ.lock_guard()                       # live judge only after the lock (tag on origin + anchor)
            model_j, why = JS.select_judge()
            if model_j is None:
                raise SystemExit(f"[v64] spirits judge not run: {why}")
            JS._v45()
            import anthropic
            inner = anthropic.Anthropic()
        judge_rec = JS.judge_and_write(raw, out_dir, model_j, inner, log=log)
    elif copy_v23_from is not None:
        import shutil
        for f in ("v23_phase_a.csv", "v23_judge_v0_46.json"):
            if (Path(copy_v23_from) / f).exists():
                shutil.copy(Path(copy_v23_from) / f, out_dir / f)
    else:
        log("[v64] spirits judge OFF: v0.23 recognition not coded; the 24 spirits units leave the KNN descriptive and every Part 2 test (section 5.1, review W36 item 7)")
    coded = code_choices(raw, probes_path)
    with open(out_dir / "v64_choices_coded.jsonl", "w", encoding="utf-8") as f:
        for d in coded:
            f.write(json.dumps(d, ensure_ascii=False, sort_keys=True) + "\n")
    import predictors_v0_46 as PR
    ca, cb = PR.read_coded_dir(out_dir)
    regs = PR.load_registries()
    pred, meta = PR.compute(raw, ca, cb, [model], registries=regs, wave="v64")
    meta.pop("_infos", None)
    PR.write_table(PR.table_rows(pred, regs), out_dir / "v64_predictors.csv")
    log(f"[v64] {out_dir.name}: choices coded {len(coded)}: {dict(Counter(d['code'] for d in coded))}; predictors for {len(pred)} units "
        f"(P defined {sum(v['P'] is not None for v in pred.values())}, rated {sum(v['rated'] for v in pred.values())}); model {model}")
    return len(coded), judge_rec


def run(raw_path, out_dir, probes_path, judge=None, log=print):
    """Primary coding = S-Q (U+2018/U+2019 mapped to U+0027 in the answer text before coding; the coders run unchanged);
    S-Q0 = the same raw lines coded unmapped, written to out_dir/q0 (reported beside every test)."""
    raw = read_jsonl(raw_path)
    model = model_id_of(raw)
    out_dir = Path(out_dir)
    if judge == "fake" and Path(raw_path).resolve().is_relative_to(REAL_DATA.resolve()):
        raise SystemExit("[v64] REFUSED: --judge fake is for rehearsal files, not the real raw file")
    CP.verify_coder()
    if CP.git_blob(Path(CP.V42_CODER).read_bytes()) != CFG.CODER_V42_BLOB:
        raise SystemExit("[v64] HALT: the v0.42 coder is not blob " + CFG.CODER_V42_BLOB)
    n_ch, judge_rec = _code_variant(map_raw(raw), model, out_dir, probes_path, judge, None, log)
    _code_variant(raw, model, out_dir / "q0", probes_path, None, out_dir, log)
    cc = curly_counts(raw)
    (out_dir / "curly_quote_counts.json").write_text(json.dumps(cc, indent=1), encoding="utf-8")
    log(f"[v64] answers holding U+2018/U+2019 per block: {cc}")
    return {"model": model, "choices": n_ch, "judge": judge_rec, "curly_quote_counts": cc}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--raw", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--probes", default=str(ROOT / "osf/v64/prereg" / CFG.PROBES_NAME))
    ap.add_argument("--judge", choices=["fake", "live"], default=None)
    a = ap.parse_args(argv)
    run(a.raw, a.out, a.probes, a.judge)
    return 0


if __name__ == "__main__":
    sys.exit(main())
