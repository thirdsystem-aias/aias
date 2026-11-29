#!/usr/bin/env python3
"""
brief_v0_46_values.py -- every number printed in the AI choice brief (TS-BR-v0.46-r1) and its chart.

Numbers are read by code, never typed, from the v0.46 (#76) Stage 2 report r1 final, branch v0.46-stage2, pinned at
commit 73d4ed5 (read with `git show`, so this branch needs no copy of the study's files):
  * osf/v46/stage2/stage2_numbers_v0_46.json -- the report's numbers ledger (name -> value, shown, source key), filled
    by fill_stage2_v0_46.py from the single scoring run's files (commit 33e3fbb) and DEVIATIONS Entry 10; the brief
    prints the ledger's own "shown" strings, so every printed number is a number the report prints;
  * osf/v46/scripts/score_v0_46.py -- the locked decision lines (U_CONF, U_FALS, ALPHA), read with ast;
  * osf/v46/stage2/stage2_manuscript_r1_final.md -- the AI-use statement (verbatim) and the COI wording checked below.
A "pick" value is one of several ledger entries chosen by code (for example the lowest of the three single-model
values); it is printed as the ledger shows it. write_provenance() writes reports/briefs/v0_46/brief_v0_46_provenance.json.
"""
from __future__ import annotations

import ast
import hashlib
import json
import os
import re
import subprocess
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT") or Path(__file__).resolve().parents[1]).resolve()
COMMIT = "73d4ed5"
SOURCE_COMMIT = "73d4ed5 (branch v0.46-stage2, Stage 2 report r1 final; sources at 3972c64, scoring run 33e3fbb)"
LEDGER_PATH = "osf/v46/stage2/stage2_numbers_v0_46.json"
SCORER_PATH = "osf/v46/scripts/score_v0_46.py"
REPORT_PATH = "osf/v46/stage2/stage2_manuscript_r1_final.md"
SHAS = {LEDGER_PATH: "658907c724ab7dd3534e469f765e9790dbd7a70178a3651a227bfbd8768ec767",
        SCORER_PATH: "a2efd8a6382969a61a6cef7f1e40c3fcba2a0688469c8271e7ac25b655805363",
        REPORT_PATH: "8c00cf4b59d344151cccbe5d96fefbb3b9d69b1b56b1e9c5d754645dbf4629ba"}
# r2 writes its own provenance file; r1's (brief_v0_46_provenance.json, on OSF beside the r1 PDF) is kept as it is
PROV_OUT = ROOT / "reports/briefs/v0_46/brief_v0_46_r2_provenance.json"
MODELS = ("claude-fable-5-2", "gemini-4-carbon", "gpt-6.2-astra")
MNAME = {"claude-fable-5-2": "Claude Fable 5.2", "gemini-4-carbon": "Gemini 4 Carbon", "gpt-6.2-astra": "GPT-6.2 Astra"}
CATS = ("skincare", "cosmetics", "cars", "spirits")


def git_blob(path: str) -> bytes:
    return subprocess.run(["git", "-C", str(ROOT), "show", f"{COMMIT}:{path}"], capture_output=True,
                          check=True).stdout


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def module_constants(text: str) -> dict:
    """top-level NAME = literal (or tuple of literals) assignments of a locked module, read with ast"""
    out = {}
    for node in ast.parse(text).body:
        if isinstance(node, ast.Assign):
            try:
                val = ast.literal_eval(node.value)
            except Exception:
                continue
            for t in node.targets:
                if isinstance(t, ast.Name):
                    out[t.id] = val
                elif isinstance(t, ast.Tuple) and isinstance(val, tuple) and len(val) == len(t.elts):
                    for e, x in zip(t.elts, val):
                        if isinstance(e, ast.Name):
                            out[e.id] = x
    return out


class Values:
    """name -> printed string (vals) and name -> provenance record (prov)."""

    def __init__(self, ledger):
        self.ledger = ledger
        self.vals, self.prov = {}, {}

    def _set(self, name, s, rec):
        if name in self.vals:
            raise KeyError(f"value {name} set twice")
        self.vals[name] = s
        self.prov[name] = dict(rec, formatted=s)
        return s

    def led(self, name, key):
        e = self.ledger[key]
        return self._set(name, e["shown"], {"kind": "ledger", "source": LEDGER_PATH, "key": key,
                                            "raw": e["value"], "ledger_source": e["source"]})

    def pick(self, name, keys, how):
        """the ledger entry among keys with the lowest (how=min) or highest (how=max) raw value, as shown"""
        k = (min if how == "min" else max)(keys, key=lambda x: float(self.ledger[x]["value"]))
        e = self.ledger[k]
        return self._set(name, e["shown"], {"kind": "pick", "source": LEDGER_PATH, "how": how, "among": list(keys),
                                            "key": k, "raw": e["value"]})

    def rule(self, name, const, fmt, consts):
        raw = consts[const]
        return self._set(name, fmt(raw), {"kind": "rule", "source": SCORER_PATH, "constant": const, "raw": raw,
                                          "fmt": fmt.__name__})

    def total(self, name, keys):
        """sum of integer ledger values (the brand units on sale), printed as an integer"""
        raw = sum(int(self.ledger[k]["value"]) for k in keys)
        return self._set(name, f"{raw:,}", {"kind": "sum", "source": LEDGER_PATH, "keys": list(keys), "raw": raw})

    def word(self, name, text, source):
        return self._set(name, text, {"kind": "wording", "source": source, "raw": text, "fmt": "verbatim"})


def two(x):
    return f"{float(x):.2f}"


def load():
    blobs = {p: git_blob(p) for p in SHAS}
    for p, h in SHAS.items():
        if sha(blobs[p]) != h:
            raise SystemExit(f"{p} at {COMMIT} differs from the pinned SHA-256")
    led = json.loads(blobs[LEDGER_PATH].decode("utf-8"))
    k = module_constants(blobs[SCORER_PATH].decode("utf-8"))
    md = blobs[REPORT_PATH].decode("utf-8")
    v = Values(led)
    # decision lines of the locked scorer
    v.rule("BAR", "U_CONF", two, k)
    v.rule("FALS", "U_FALS", two, k)
    v.rule("ALPHA", "ALPHA", two, k)
    # collection
    v.led("CALLS", "raw_lines")
    v.led("CALLS_OK", "raw_ok")
    v.led("PAID", "total_paid_usd")
    v.total("LIVE", [f"rk_units_{c}" for c in CATS])
    v.led("UNITS_CARS", "rk_units_cars")
    # primary: choice from the full list
    for a, b in (("H1_U", "H1_U"), ("H1_LO", "H1_lo"), ("H1_HI", "H1_hi"), ("H1_P", "H1_p"), ("H1_N", "H1_n")):
        v.led(a, b)
    for m in MODELS:
        v.led("H1_" + m.upper().replace("-", "_").replace(".", "_"), f"S-Model-{m}_H1_U")
        v.led("H1_N_" + m.upper().replace("-", "_").replace(".", "_"), f"S-Model-{m}_H1_n")
    v.pick("H1_MODEL_MIN", [f"S-Model-{m}_H1_U" for m in MODELS], "min")
    v.pick("H1_MODEL_MAX", [f"S-Model-{m}_H1_U" for m in MODELS], "max")
    v.pick("H1_LOCO_MIN", [f"S-LOCO-{c}_H1_U" for c in CATS], "min")
    v.led("H1_COI", "S-COI_H1_U")
    v.led("H1_POSA", "SPosa_H1_U")
    v.led("H1_POSA_N", "SPosa_H1_n")
    # free choice (no list)
    for a, b in (("H2_U", "H2_U"), ("H2_N", "H2_n"), ("OPEN_OTHER", "open_other_share"), ("OPEN_OTHER_N", "open_other_n")):
        v.led(a, b)
    # Ranking
    for a, b in (("H3_U", "H3_U"), ("H4_OR", "H4_OR"), ("H4_LO", "H4_ci_lo"), ("H4_HI", "H4_ci_hi"),
                 ("H4_P", "H4_p")):
        v.led(a, b)
    # list position
    for a, b in (("H5_D", "H5_d"), ("H5_NULL", "H5_null"), ("H5_LO", "H5_lo"), ("H5_HI", "H5_hi"),
                 ("H5_POS1", "H5_pos1"), ("H5_MEANL", "H5_meanL"), ("H5_FIRST", "H5_t_first"),
                 ("H5_LAST", "H5_t_last")):
        v.led(a, b)
    # concentration and agreement
    for a, b in (("CONC_CARS", "conc_LIST_cars_distinct"), ("CONC_SKIN", "conc_LIST_skincare_distinct"),
                 ("CONC_COSM", "conc_LIST_cosmetics_distinct"), ("TOP3_CARS", "conc_LIST_cars_top3"),
                 ("TOYOTA_N", "cars_toyota_N_claude-fable-5-2"), ("AGREE_LIST", "agree_LIST"),
                 ("BRIEF_Q", "brief_LIST_Q"), ("BRIEF_N", "brief_LIST_N")):
        v.led(a, b)
    # recall: categories in which recognition did not vary
    v.led("RK_SAME_N", "rk_same_n")
    v.word("AI_USE", ai_use_statement(md), REPORT_PATH)
    check(v, led, md)
    return v, {"ledger": led, "constants": k, "md": md}


def ai_use_statement(md: str) -> str:
    m = re.search(r"## Use of AI tools \{-\}\n\n(.+?)\n", md)
    if not m:
        raise SystemExit("AI-use statement not found in the report's Declarations")
    return m.group(1).strip()


def check(v, led, md):
    """facts the brief's sentences rely on, checked against the ledger and the report"""
    for t in ("H1", "H2", "H3", "H4"):
        if led[f"{t}_v"]["value"] != "CONFIRMED":
            raise SystemExit(f"{t} is not CONFIRMED; the brief's wording does not apply")
    if led["H5_label"]["value"] != "order-sensitive":
        raise SystemExit("H5 label changed")
    for m in MODELS:
        if led[f"S-Model-{m}_H1_verdict"]["value"] != "CONFIRMED" or led[f"S-Model-{m}_H4_verdict"]["value"] != "MARGINAL":
            raise SystemExit("the single-model sentences no longer apply")
    for c in CATS:
        if led[f"S-LOCO-{c}_H1_verdict"]["value"] != "CONFIRMED":
            raise SystemExit("a leave-one-category-out H1 is not CONFIRMED")
    if int(led["h4_marg_loco"]["value"]) != 3 or int(led["h4_marg_model"]["value"]) != 3:
        raise SystemExit("H4 sensitivity counts changed")
    if any(led[f"cars_toyota_{b}_{m}"]["value"] != led["cars_toyota_N_claude-fable-5-2"]["value"]
           for b in ("N", "V") for m in MODELS):
        raise SystemExit("Toyota was not chosen in every N and V cars LIST call by every model")
    if not (float(led["H5_PR1_lo"]["value"]) <= 1.0 <= float(led["H5_PR1_hi"]["value"])):
        raise SystemExit("the primacy interval excludes 1; 'first position not favoured' does not apply")
    if led["SPosa_H1_v"]["value"] != "CONFIRMED" or led["S-COI_H1_verdict"]["value"] != "CONFIRMED":
        raise SystemExit("position or COI sensitivity of H1 changed")
    if int(led["samsung_n"]["value"]) != 0:
        raise SystemExit("an OPEN choice was flagged for the employer's group")
    dec = md[md.index("### Conflict of interest"):md.index("### Funding")]
    for need in ("headphones", "tier-2/3", "Tesla", "Hyundai", "Cheil Worldwide", "Iris", "Chevrolet", "BMW",
                 "Bentley", "Jack Daniel's", "Eucerin", "S-COI"):
        if need not in dec:
            raise SystemExit(f"the report's COI no longer says {need!r}; re-check the brief's Disclosures")
    if "mostly a test of recall" not in md:
        raise SystemExit("the report no longer says H1 is mostly a test of recall")


def chart_data(v):
    """chosen-brand Presence AUC from the full list: all three models (with the 90% interval) and each model"""
    L = v.ledger
    rows = [{"key": "H1_U", "label": "All three models", "u": float(L["H1_U"]["value"]),
             "ci": [float(L["H1_lo"]["value"]), float(L["H1_hi"]["value"])], "n": L["H1_n"]["shown"]}]
    for m in MODELS:
        rows.append({"key": "H1_" + m.upper().replace("-", "_").replace(".", "_"), "label": MNAME[m],
                     "u": float(L[f"S-Model-{m}_H1_U"]["value"]), "ci": None,
                     "n": L[f"S-Model-{m}_H1_n"]["shown"]})
    return rows


def write_provenance(v, extra=None):
    PROV_OUT.parent.mkdir(parents=True, exist_ok=True)
    out = {"_note": "Every number printed in TS-BR-v0.46-r1 and its chart: name -> ledger key (or locked constant), raw "
                    "value, printed string. Sources read with git show at " + SOURCE_COMMIT + ".",
           "sources_sha256": dict(SHAS),
           "values": v.prov}
    if extra:
        out.update(extra)
    PROV_OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False, default=str) + "\n", encoding="utf-8")
    return PROV_OUT


if __name__ == "__main__":
    v, _ = load()
    for n, s in v.vals.items():
        print(f"{n:<16} {s if len(s) < 90 else s[:90] + '...'}")
