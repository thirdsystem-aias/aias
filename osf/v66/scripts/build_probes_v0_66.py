#!/usr/bin/env python3
"""build_probes_v0_66.py -- the recognition questions: invented, obscure and registry names in the fifth wave's exact wording.

--draft  placeholder build for the dry run and the tests (unscreened candidates, OBSCURE placeholders)
--final  needs names_final_v0_66.csv and obscure_final_v0_66.csv
The file is in a fixed order; the runner asks the questions in an order drawn from the public random value.
"""
import hashlib
import json
import sys

import config_v0_66 as K
import make_names_v0_66 as MN

FINAL, DRAFT = K.PREREG / "probes_v0_66.jsonl", K.PREREG / "probes_v0_66_DRYRUN.jsonl"


def registry():
    raw = K.PROBES_T5.read_bytes()
    if hashlib.sha256(raw).hexdigest() != K.PROBES_T5_SHA:
        sys.exit("the fifth wave's probe file differs from its pin")
    ps = [json.loads(x) for x in raw.decode("utf-8").splitlines() if x.strip()]
    return [p for p in ps if p["phase"] == "A" and p["substrate"] in K.SUBS]


def templates():
    """Template per category taken from the wave's own prompts and checked against every one of its 88 closed prompts."""
    out = {}
    for sub in K.SUBS:
        rows = [p for p in registry() if p["substrate"] == sub]
        t = rows[0]["prompt"].replace(rows[0].get("brand") or rows[0]["brand_id"], "{brand}")
        for p in rows:
            if t.replace("{brand}", p.get("brand") or p["brand_id"]) != p["prompt"]:
                sys.exit(f"template mismatch: {sub} {p['probe_id']}")
        out[sub] = t
    return out


def build(invented, obscure):
    tpl, out = templates(), []

    def add(sub, arm, kind, form, name, pid, bid):
        out.append({"substrate": sub, "phase": "AY", "probe_id": pid, "brand_id": bid, "brand": name, "arm": arm, "kind": kind,
                    "form": form, "system": None, "prompt": tpl[sub].replace("{brand}", name)})
    for i, r in enumerate(invented):
        add(r["substrate"], "invented", r["kind"], r["form"], r["name"], f"INV-{i + 1:03d}", f"INV-{i + 1:03d}")
    for i, r in enumerate(obscure):
        add(r["substrate"], "obscure", "na", "na", r["name"], f"OBS-{i + 1:03d}", f"OBS-{i + 1:03d}")
    for p in registry():
        add(p["substrate"], "registry", "na", "na", p.get("brand") or p["brand_id"], "REG-" + p["probe_id"], p["brand_id"])
    names = [(p["substrate"], MN.fold(p["brand"])) for p in out]
    if len(set(names)) != len(names):
        sys.exit("a name appears twice in one category")
    if len(out) != K.N_PROBES:
        sys.exit(f"{len(out)} questions, expected {K.N_PROBES}")
    return out


def check_obscure(rows):
    reg = {(p["substrate"], MN.fold(p.get("brand") or p["brand_id"])) for p in registry()}
    for r in rows:
        if (r["substrate"], MN.fold(r["name"])) in reg:
            sys.exit(f"registry brand in the obscure list: {r['name']}")
        if not r.get("source_url") or not r.get("source_date") or r.get("declared_group") != "no" or r.get("eligible") != "yes":
            sys.exit(f"obscure row without source, date, ownership check or eligibility: {r['name']}")
    return rows


def draft_rows():
    c = MN.candidates() + MN.plausible()
    inv = MN.finalize(c, [{"name": r["name"], "result": "pass"} for r in c])
    return inv, [{"substrate": s, "name": f"OBSCURE PLACEHOLDER {s} {i + 1}"} for s in K.SUBS for i in range(K.N_OBSCURE)]


if __name__ == "__main__":
    if sys.argv[1:] == ["--draft"]:
        rows, path = build(*draft_rows()), DRAFT
    elif sys.argv[1:] == ["--final"]:
        rows = build(MN.read_csv(K.PREREG / "names_final_v0_66.csv"), check_obscure(MN.read_csv(K.PREREG / "obscure_final_v0_66.csv")))
        path = FINAL
    else:
        sys.exit(__doc__)
    path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    print(path.name, len(rows), "questions; sha256", hashlib.sha256(path.read_bytes()).hexdigest())
