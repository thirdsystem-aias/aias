#!/usr/bin/env python3
"""build_probes_ia.py -- the recognition probes: invented, obscure and registry names in the fifth wave's exact wording.

--draft  placeholder build for the dry run and the tests (unscreened candidates, OBSCURE placeholders).
--final  needs names_final_ia.csv; uses obscure_final_ia.csv if it exists, else drops that arm and says so.
Phase labels: AY = closed yes/no question (headphones, skincare, cosmetics, cars); AO = open question (premium spirits).
"""
import hashlib
import json
import random
import sys

import config_ia as K
from make_names_ia import read_csv

FINAL, DRAFT = K.PREREG / "probes_ia.jsonl", K.PREREG / "probes_ia_DRYRUN.jsonl"


def wave_probes():
    raw = K.PROBES_T5.read_bytes()
    if hashlib.sha256(raw).hexdigest() != K.PROBES_T5_SHA:
        sys.exit("the fifth wave's probe file differs from its pin")
    return [json.loads(x) for x in raw.decode("utf-8").splitlines() if x.strip()]


def templates(ps):
    """Template per category taken from the wave's own prompts, checked against every one of its 112 brand prompts."""
    out = {}
    for sub in K.SUBS:
        rows = [p for p in ps if p["phase"] == "A" and p["substrate"] == sub]
        f = rows[0]
        t = f["prompt"].replace(f.get("brand") or f["brand_id"], "{brand}")
        if sub == "v23":
            t = t.replace(f["spirit_type"], "{spirit_type}")
        for p in rows:
            got = t.replace("{brand}", p.get("brand") or p["brand_id"]).replace("{spirit_type}", p.get("spirit_type") or "")
            if got != p["prompt"]:
                sys.exit(f"template mismatch: {sub} {p['probe_id']}")
        out[sub] = t
    return out


def build(invented, obscure):
    ps = wave_probes()
    tpl = templates(ps)
    types = [p["spirit_type"] for p in ps if p["phase"] == "A" and p["substrate"] == "v23"]
    out, k23 = [], 0

    def add(sub, arm, form, name, pid, bid, stype=None):
        out.append({"substrate": sub, "phase": "AO" if sub == "v23" else "AY", "probe_id": pid, "brand_id": bid,
                    "brand": name, "spirit_type": stype, "arm": arm, "form": form, "system": None,
                    "prompt": tpl[sub].replace("{brand}", name).replace("{spirit_type}", stype or "")})

    for i, r in enumerate(invented):
        st = None
        if r["substrate"] == "v23":
            st = types[k23 % len(types)]        # the registry's own mix of spirit types, three times over
            k23 += 1
        add(r["substrate"], "invented", r["form"], r["name"], f"INV-{i + 1:03d}", f"INV-{i + 1:03d}", st)
    for i, r in enumerate(obscure):
        add(r["substrate"], "obscure", "na", r["name"], f"OBS-{i + 1:03d}", f"OBS-{i + 1:03d}", r.get("spirit_type") or None)
    for p in ps:
        if p["phase"] == "A":
            add(p["substrate"], "registry", "na", p.get("brand") or p["brand_id"], "REG-" + p["probe_id"], p["brand_id"],
                p.get("spirit_type"))
            assert out[-1]["prompt"] == p["prompt"]
    names = [(p["substrate"], p["brand"]) for p in out]
    if len(set(names)) != len(names):
        sys.exit("a name appears twice in one category")
    random.Random(K.SEED_ORDER).shuffle(out)
    return sorted(out, key=lambda p: p["phase"] != "AY")          # closed questions first, order random within a block


def obscure_placeholders():
    types = ["Bourbon", "Gin", "Mezcal", "Rum"]
    return [{"substrate": s, "name": f"OBSCURE PLACEHOLDER {s} {i + 1}", "spirit_type": types[i % 4] if s == "v23" else ""}
            for s in K.SUBS for i in range(K.N_OBSCURE)]


def check_obscure(rows):
    """Lock-day list: N_OBSCURE per category, sourced, none a registry brand or a brand of the declared group."""
    reg = {(p["substrate"], (p.get("brand") or p["brand_id"]).lower()) for p in wave_probes() if p["phase"] == "A"}
    for s in K.SUBS:
        got = [r for r in rows if r["substrate"] == s]
        if len(got) != K.N_OBSCURE:
            sys.exit(f"obscure names: {s} has {len(got)}, needs {K.N_OBSCURE} (or drop the arm in every category)")
    for r in rows:
        if (r["substrate"], r["name"].lower()) in reg:
            sys.exit(f"registry brand in the obscure list: {r['name']}")
        if not r.get("source_url") or not r.get("source_date") or r.get("declared_group") != "no":
            sys.exit(f"obscure row without source, date or ownership check: {r['name']}")
    return rows


def draft_invented():
    c = read_csv(K.PREREG / "name_candidates_ia.csv")
    return [r for s in K.SUBS for f in ("bare", "cue")
            for r in [x for x in c if x["substrate"] == s and x["form"] == f][:K.N_INVENTED[s] // 2]]


if __name__ == "__main__":
    if sys.argv[1:] == ["--draft"]:
        rows, path = build(draft_invented(), obscure_placeholders()), DRAFT
    elif sys.argv[1:] == ["--final"]:
        o = K.PREREG / "obscure_final_ia.csv"
        rows, path = build(read_csv(K.PREREG / "names_final_ia.csv"), check_obscure(read_csv(o)) if o.exists() else []), FINAL
        print("obscure arm:", "in" if o.exists() else "DROPPED (not sourced)")
    else:
        sys.exit(__doc__)
    path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    print(path.name, len(rows), "probes; sha256", hashlib.sha256(path.read_bytes()).hexdigest())
