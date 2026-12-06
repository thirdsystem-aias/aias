#!/usr/bin/env python3
"""structure_check_v1_28_entry2.py -- structure only (DEVIATIONS Entry 2). For every input the locked scorer's run() reads,
prints the column names or keys, the row count, and for each column the scorer's code accesses on that input one line
"PASS <file> <column>" or "FAIL <file> <column>". No value of any column is printed or used; no statistic is computed;
the scorer's --run is not called. The locked scorer is imported unchanged (its SHA-256 is checked first).

  python3 postlock/structure_check_v1_28_entry2.py [stage folder]   (writes postlock/structure_check_v1_28_entry2.txt)

Accessed columns were read off the consuming functions: raw: score_v1_28.cell_ok / load_new / mc_flags / run (G-P4) and
v0.44's coder dedupe_calls / code_calls; probes: design_of; v0.44 Phase B / A / unit table: il_counts, p_new, gate_p3
(as scripts/score_v1_28_entry2.py passes it); the trio files: score_v1_19.load_real / load_channels and score_v1_12's
read_coded / read_t4_coded / t4_excluded / in_design / probe_design; the pinned S-Q tables: stage_sq's targets.
"""
import csv
import hashlib
import io
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
V = HERE.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(V / "scripts"))
if hashlib.sha256((V / "scripts/score_v1_28.py").read_bytes()).hexdigest() != \
        "582e8f5e594ea367939736518ad66a6fa5a74d45317b53d8bec0fd4b04885a41":
    raise SystemExit("REFUSED: score_v1_28.py is not the locked file")
import score_v1_28 as S   # noqa: E402
B, A = S.B, S.A

LINES = []
COUNT = {"PASS": 0, "FAIL": 0}


def out(s):
    LINES.append(s)
    print(s)


def verdict(label, col, ok):
    k = "PASS" if ok else "FAIL"
    COUNT[k] += 1
    out(f"{k} {label} {col}")


def csv_rows(text):
    rd = csv.DictReader(io.StringIO(text))
    rows = list(rd)
    return rows, list(rd.fieldnames or [])


def jsonl_rows(text):
    rows = [json.loads(x) for x in text.splitlines() if x.strip()]
    keys = []
    for r in rows:
        for k in r:
            if k not in keys:
                keys.append(k)
    return rows, keys


def check_csv(label, text, need=(), alt=()):
    rows, header = csv_rows(text)
    out(f"HEADER {label}: {', '.join(header)}")
    out(f"ROWS {label}: {len(rows)}")
    for c in need:
        verdict(label, c, c in header)
    for group in alt:
        hit = [c for c in group if c in header]
        verdict(label, " or ".join(group) + (f" (present: {hit[0]})" if hit else ""), bool(hit))


def check_jsonl(label, text, need=(), need_any=()):
    rows, keys = jsonl_rows(text)
    out(f"KEYS {label}: {', '.join(keys)}")
    out(f"ROWS {label}: {len(rows)}")
    for c in need:
        verdict(label, c, bool(rows) and all(c in r for r in rows))
    for c in need_any:
        verdict(label, c, any(c in r for r in rows))


def check_json(label, text, path_keys=()):
    d = json.loads(text)
    out(f"KEYS {label}: {', '.join(d) if isinstance(d, dict) else type(d).__name__}")
    for pk in path_keys:
        cur, ok = d, True
        for k in pk.split("."):
            if isinstance(cur, dict) and k in cur:
                cur = cur[k]
            else:
                ok = False
                break
        verdict(label, pk, ok)
    return d


def rd(p):
    return Path(p).read_text(encoding="utf-8")


def rel(p):
    try:
        return str(Path(p).resolve().relative_to(S.ROOT))
    except ValueError:
        return str(p)


def main(stage):
    stage = Path(stage)
    out(f"STAGE {stage} exists={stage.is_dir()}")
    if not stage.is_dir() or not any(stage.iterdir()):
        verdict(str(stage), "staged folder present and not empty", False)
        return
    # --- run()'s own preconditions on files
    for f in ("anchor/osf_anchor_v1_28.json", "data/v128_raw.jsonl", "prereg/probes_v1_28.jsonl"):
        verdict(f"V/{f}", "file exists", (V / f).is_file())
    verdict("V/outputs", "absent or empty", (not S.OUT.exists()) or not any(S.OUT.iterdir()))
    # --- the new raw record and v1.28's probe file
    check_jsonl("V/data/v128_raw.jsonl", rd(V / "data/v128_raw.jsonl"),
                need=("call_id", "probe_id", "substrate", "model_requested", "run", "status", "text", "condition",
                      "started_utc", "served_ok", "settings", "probes_sha256"),
                need_any=("error", "finish_reason"))
    check_jsonl("V/prereg/probes_v1_28.jsonl", rd(V / "prereg/probes_v1_28.jsonl"),
                need=("probe_id", "role", "substrate", "w", "half"))
    # --- v0.44 pinned blobs (SHA-256 checked by blob_pinned)
    p44 = "osf/v44/prereg/probes_v0_44.jsonl"
    check_jsonl(p44, S.blob_pinned(p44), need_any=("phase", "channel", "frame_id", "substrate", "probe_id"))
    check_csv("osf/v44/data/coded/v44_phase_b.csv", S.blob_pinned("osf/v44/data/coded/v44_phase_b.csv"),
              need=("model", "condition", "substrate", "call_id", "run", "probe_id", "brand", "mentioned"))
    check_csv("osf/v44/data/coded/v44_phase_a.csv", S.blob_pinned("osf/v44/data/coded/v44_phase_a.csv"),
              need=("model", "condition", "recognized", "substrate", "brand"))
    check_csv("osf/v44/v44_unit_table.csv", S.blob_pinned("osf/v44/v44_unit_table.csv"), need=("pi_hat",),
              alt=(("substrate", "industry"), ("unit_id", "brand")))
    # --- v0.44's coder and registry (staged from git blobs by build_probes_v1_28.stage_v44, SHA-256 checked)
    coder, reg = S.load_pinned_coder()
    out(f"REGISTRY industries: {', '.join(reg)}")
    out(f"REGISTRY units per industry: " + ", ".join(f"{k}={len(v)}" for k, v in reg.items()))
    out(f"ROWS registry units: {sum(len(v) for v in reg.values())}")
    verdict("registry", "all 8 industry codes", set(S.INDUSTRIES) <= set(reg))
    for key in ("unit_id", "match_rule"):
        verdict("registry units", key, all(key in u for v in reg.values() for u in v))
    verdict("coder", "AUDIT_FIELDS, Matcher, normalize, compile_unit, strip_urls, dedupe_calls, code_calls",
            all(hasattr(coder, n) for n in ("AUDIT_FIELDS", "Matcher", "normalize", "compile_unit", "strip_urls",
                                            "dedupe_calls", "code_calls")))
    # --- v1.26's pinned verdict file (label c)
    c, path, _want = S.V126_PIN
    d = check_json(path, S._git_blob(c, path).decode("utf-8"), path_keys=("verdicts.overall",))
    # --- the trio and Paper A inputs, in the staged folder (v1.19's load_real, read_t4_coded, load_channels)
    paths = {k: Path(str(v).replace(str(B.ROOT), str(stage.resolve()))) if isinstance(v, (str, Path)) else v
             for k, v in B.REAL_PATHS.items()}
    stg = lambda k: paths[k]                                       # noqa: E731
    sr = lambda p: str(Path(p).resolve()).replace(str(stage.resolve()), "<stage>")   # noqa: E731
    for k in ("a_raw", "a_verdicts", "a_unit_table", "a_probes", "roster", "t4_raw", "t4_probes"):
        verdict(sr(stg(k)), "file exists", stg(k).is_file())
    call_need = ("call_id", "model_requested", "probe_id", "run", "substrate", "status", "text", "condition")
    check_jsonl(sr(stg("a_raw")), rd(stg("a_raw")), need=call_need, need_any=("error", "served_model"))
    check_jsonl(sr(stg("a_probes")), rd(stg("a_probes")), need=("probe_id", "substrate", "role", "prompt", "w", "half"))
    check_jsonl(sr(stg("t4_raw")), rd(stg("t4_raw")),
                need=("call_id", "model_requested", "condition", "phase", "run"),
                need_any=("started_utc", "finished_utc", "served_model", "status", "text", "error"))
    check_jsonl(sr(stg("t4_probes")), rd(stg("t4_probes")), need_any=("phase", "channel", "substrate", "probe_id"))
    check_csv(sr(stg("a_unit_table")), rd(stg("a_unit_table")), need=("substrate", "brand", "P_comparator", "cov_star"))
    check_csv(sr(stg("roster")), rd(stg("roster")), need=("substrate", "brand", "recall_floor_flag_F", "defunct_D"))
    check_json(sr(stg("a_verdicts")), rd(stg("a_verdicts")), path_keys=("panels", "primary_panel"))
    cdir = Path(stg("a_coded"))
    check_csv(sr(cdir / "v112_mentions.csv"), rd(cdir / "v112_mentions.csv"),
              need=("call_id", "brand", "mentioned", "run"))
    verdict(sr(cdir / "registry_v1_12.json"), "file exists and is a JSON object",
            isinstance(json.loads(rd(cdir / "registry_v1_12.json")), dict))
    for raw in A.RAW_SUB.values():
        for ph in ("a", "b"):
            f = Path(stg("t4_coded")) / f"{raw}_phase_{ph}.csv"
            if not f.exists():
                verdict(sr(f), "file exists", False)
                continue
            need = ("call_id", "substrate", "brand", "model", "condition", "run", "probe_id") + \
                (("recognized",) if ph == "a" else ("mentioned",))
            check_csv(sr(f), rd(f), need=need)
    # --- the pinned S-Q tables (stage_sq writes them into <stage>/sq; read here by blob, written nowhere)
    for key, (commit, files) in S.SQ_PINS.items():
        for p in files:
            data = S._git_blob(commit, p)
            verdict(p, f"blob at {commit} matches its pinned SHA-256", hashlib.sha256(data).hexdigest() == files[p])
            name = Path(p).name
            if name == "v112_mentions.csv":
                check_csv(p, data.decode("utf-8"), need=("call_id", "brand", "mentioned", "run"))
            elif name.endswith("_unit_table_SQ.csv"):
                check_csv(p, data.decode("utf-8"), need=("substrate", "brand", "P_comparator", "cov_star"))
            elif name.endswith("_verdicts_SQ.json"):
                check_json(p, data.decode("utf-8"), path_keys=("panels", "primary_panel"))
            elif name.endswith("registry_v1_12.json"):
                verdict(p, "JSON object", isinstance(json.loads(data.decode("utf-8")), dict))
            elif "t4_SQ" in p and "_phase_" in name:
                ph = "a" if name.endswith("phase_a.csv") else "b"
                need = ("call_id", "substrate", "brand", "model", "condition", "run", "probe_id") + \
                    (("recognized",) if ph == "a" else ("mentioned",))
                check_csv(p, data.decode("utf-8"), need=need)
    out(f"TOTAL PASS {COUNT['PASS']} FAIL {COUNT['FAIL']}")


if __name__ == "__main__":
    stg = sys.argv[1] if len(sys.argv) > 1 else str(Path.home() / "aias/_worktrees/_runner_tmp/r1206_v128_stage")
    main(stg)
    (HERE / "structure_check_v1_28_entry2.txt").write_text("\n".join(LINES) + "\n", encoding="utf-8")
