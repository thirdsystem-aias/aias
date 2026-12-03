#!/usr/bin/env python3
"""
build_probes_v1_29.py -- AIAS(TM) v1.29 (#32b) probe file, DRAFT r1 kit (forked from build_probes_v1_26.py). No network.

Writes postlock/probes_v1_29.jsonl (145 lines) from Paper A's locked probes (probes_v1_12.jsonl, SHA-256 pinned) and the
frozen parallel set (postlock/parallel_set_v1_29.json, status "complete"):
  P0  Paper A's 70 CEP probes, prompt byte for byte; probe_id "P0-<Paper A ID>", paper_a_probe_id = Paper A's ID
  P1  the 70 S_B CEPs: prompt = S_B sentence + " " + Paper A's question sentence of the category (Paper A's prompt minus
      its situation); probe_id "P1-<S_B CEP ID>", cep_id = "SB-<category>-<W>-<A|B>"
  C0  Paper A's 5 control probes, prompt byte for byte; probe_id "C0-<Paper A ID>", shared by both arms
Then MC_BrandFree (Paper A's brandfree_check: every substrate's certified detector, all registry aliases) on the 145
prompts, which must be 0 (section 4.5). Run after set building, before the set anchor (section 3.1).
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
V129 = ROOT / "osf/methodology/v1_29"
PAPER_A_PROBES = ROOT / "osf/methodology/v1_12/prereg/probes_v1_12.jsonl"
PAPER_A_PROBES_SHA256 = "79fc981b8ce38bb35c05f4cf475adc734c5727f537039f7b3746b3cd23c9349e"
SET_PATH = V129 / "postlock/parallel_set_v1_29.json"
OUT = V129 / "postlock/probes_v1_29.jsonl"
BRANDFREE_OUT = V129 / "postlock/mc_brandfree_v1_29.json"


def paper_a():
    raw = PAPER_A_PROBES.read_bytes()
    if hashlib.sha256(raw).hexdigest() != PAPER_A_PROBES_SHA256:
        sys.exit("ABORT: Paper A's probe file differs from its locked SHA-256")
    return [json.loads(x) for x in raw.decode("utf-8").splitlines() if x.strip()]


def question_of(p):
    sit = p["situation"]
    assert p["prompt"].startswith(sit + " "), p["probe_id"]
    return p["prompt"][len(sit) + 1:]


def build(set_path=SET_PATH, out=OUT):
    pa = paper_a()
    s = json.loads(Path(set_path).read_text(encoding="utf-8"))
    if s.get("status") != "complete" or len(s.get("ceps", [])) != 70:
        sys.exit("ABORT: the parallel set is not complete (70 CEPs); no probe file (section 4.4 (a))")
    q = {}
    for p in pa:
        if p["role"] == "CEP":
            q.setdefault(p["substrate"], question_of(p))
    if any(len(set(question_of(p) for p in pa if p["role"] == "CEP" and p["substrate"] == sub)) != 1 for sub in q):
        sys.exit("ABORT: Paper A's question sentence is not unique within a category")
    cat_name = {p["substrate"]: p["category"] for p in pa}
    lines = []
    for p in pa:
        if p["role"] == "CEP":
            lines.append(dict(p, probe_id="P0-" + p["probe_id"], arm="P0", paper_a_probe_id=p["probe_id"], cep_id=None,
                              question=question_of(p)))
    for c in s["ceps"]:
        if not all(32 <= ord(ch) < 127 for ch in c["sentence"]):
            sys.exit(f"ABORT: {c['cep_id']} is not ASCII (section 3.1)")
        lines.append({"probe_id": "P1-" + c["cep_id"], "substrate": c["substrate"], "category": cat_name[c["substrate"]],
                      "w": c["w"], "half": c["half"], "role": "CEP", "situation": c["sentence"],
                      "prompt": c["sentence"] + " " + q[c["substrate"]], "arm": "P1", "paper_a_probe_id": None,
                      "cep_id": c["cep_id"], "question": q[c["substrate"]]})
    for p in pa:
        if p["role"] != "CEP":
            lines.append(dict(p, probe_id="C0-" + p["probe_id"], arm="C0", paper_a_probe_id=p["probe_id"], cep_id=None,
                              question=p["prompt"]))
    if len(lines) != 145 or len({x["probe_id"] for x in lines}) != 145:
        sys.exit("ABORT: expected 145 unique probes")
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    data = "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in lines)
    Path(out).write_text(data, encoding="utf-8")
    return {"probes": len(lines), "sha256": hashlib.sha256(data.encode("utf-8")).hexdigest(),
            "per_arm": {a: sum(x["arm"] == a for x in lines) for a in ("P0", "P1", "C0")}}


def brandfree(probes_path=OUT, out=BRANDFREE_OUT):
    sys.path.insert(0, str(ROOT / "osf/methodology/v1_12/scripts"))
    import score_v1_12 as A  # noqa: E402
    C = A.load_coder()
    probes = [json.loads(x) for x in Path(probes_path).read_text(encoding="utf-8").splitlines() if x.strip()]
    r = A.brandfree_check(probes, C)
    r["probes_sha256"] = hashlib.sha256(Path(probes_path).read_bytes()).hexdigest()
    r["phase"], r["rule"] = "v1.29", "0 alias matches in all 145 probes; a hit sends no call (section 4.5)"
    r.pop("registry", None)
    Path(out).write_text(json.dumps(r, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--set", default=str(SET_PATH))
    ap.add_argument("--out", default=str(OUT))
    ap.add_argument("--brandfree", action="store_true")
    a = ap.parse_args()
    print(json.dumps(build(a.set, a.out)))
    if a.brandfree:
        r = brandfree(a.out, Path(a.out).with_name(Path(a.out).stem.replace("probes", "mc_brandfree") + ".json"))
        print(json.dumps({k: r[k] for k in ("probes", "detector_runs", "hits", "passed")}))


if __name__ == "__main__":
    main()
