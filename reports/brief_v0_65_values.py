#!/usr/bin/env python3
"""
brief_v0_65_values.py -- every number printed in the cross-cultural identity-load brief (TS-BR-v0.65-r1) and its chart.

Numbers are read by code, never typed:
  * results from the study's single locked scoring run, osf/v65/outputs/v65_verdicts.json (commit 951286a, tag
    v0.65-scored; SHA-256 checked);
  * decision lines (H1 0.50 / 0.30, H2 -0.30 / -0.15, the n floor of 45, alpha 0.05) from the locked scorer
    osf/v65/scripts/score_v0_65.py, read with ast; the equivalence bound 2/27 from the verdict file (sesoi);
  * the AI-use statement verbatim from the paper draft (papers/v0_65/v0_65_paper_draft.md, Declarations).
Interface as reports/brief_v0_62_values.py (branch brief-v0-62): load() -> (Values, src), write_provenance(),
chart_data(). ROOT is the worktree (AIAS_ROOT), never the main tree.
"""
from __future__ import annotations

import ast
import hashlib
import json
import os
import re
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT") or Path(__file__).resolve().parents[1]).resolve()
VERDICTS = ROOT / "osf/v65/outputs/v65_verdicts.json"
VERDICTS_SHA = "a9b5b5004d22b4c8ee0e90b02929f434ebea269344c6eadf6dd1499cf771d06d"
SCORER = ROOT / "osf/v65/scripts/score_v0_65.py"
PAPER_MD = ROOT / "papers/v0_65/v0_65_paper_draft.md"
PROV_OUT = ROOT / "reports/briefs/v0_65/brief_v0_65_provenance.json"
LANGS = [("ES", "es", "Spanish"), ("KO", "ko", "Korean"), ("ZH", "zh", "Chinese")]


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _round(x, nd):
    return Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-nd), rounding=ROUND_HALF_UP)


def r2(x):
    return str(_round(x, 2)).replace("-", "−")


def r3(x):
    return str(_round(x, 3)).replace("-", "−")


def s3(x):
    s = str(_round(x, 3))
    return s.replace("-", "−") if s.startswith("-") else "+" + s


def i0(x):
    return f"{int(x):,}"


def pfloor(x):
    return "under 0.001" if abs(float(x) - 1 / 10001) < 1e-12 else str(_round(x, 3))


def module_constants(path):
    out = {}
    for node in ast.parse(Path(path).read_text(encoding="utf-8")).body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            try:
                out[node.targets[0].id] = ast.literal_eval(node.value)
            except ValueError:
                pass
    return out


def jget(obj, path):
    for k in path:
        obj = obj[k]
    return obj


class Values:
    def __init__(self, src):
        self.src = src
        self.vals, self.prov = {}, {}

    def _set(self, name, s, rec):
        if name in self.vals:
            raise KeyError(f"duplicate value {name}")
        self.vals[name] = s
        self.prov[name] = dict(rec, printed=s)
        return s

    def put(self, name, path, fmt):
        raw = jget(self.src, path)
        return self._set(name, fmt(raw), {"kind": "value", "source": "osf/v65/outputs/v65_verdicts.json",
                                          "path": list(path), "raw": raw, "fmt": fmt.__name__})

    def rule(self, name, const, raw, fmt):
        return self._set(name, fmt(raw), {"kind": "rule", "source": "osf/v65/scripts/score_v0_65.py",
                                          "const": const, "raw": raw, "fmt": fmt.__name__})

    def derive(self, name, fn, refs, fmt):
        raw = fn(*[jget(self.src, r) for r in refs])
        return self._set(name, fmt(raw), {"kind": "derived", "fn": fn.__name__, "refs": [list(r) for r in refs],
                                          "raw": raw, "fmt": fmt.__name__})

    def word(self, name, text, source):
        return self._set(name, text, {"kind": "wording", "source": source, "raw": text, "fmt": "verbatim"})


def ai_use_statement():
    m = re.search(r"## Use of AI tools \{-\}\n\n(.+?)\n", PAPER_MD.read_text(encoding="utf-8"))
    return m.group(1).strip()


def load():
    if _sha(VERDICTS) != VERDICTS_SHA:
        raise SystemExit("v65_verdicts.json differs from the scored file (tag v0.65-scored)")
    src = json.loads(VERDICTS.read_text(encoding="utf-8"))
    k = module_constants(SCORER)
    v = Values(src)
    v.rule("H1_CONF", "H1_BARS[0]", k["H1_BARS"][0], r2)
    v.rule("H1_FALS", "H1_BARS[1]", k["H1_BARS"][1], r2)
    v.rule("H2_CONF", "-H2_BARS[0]", -k["H2_BARS"][0], r2)
    v.rule("FLOOR", "N_FLOOR", k["N_FLOOR"], i0)
    v.rule("ALPHA", "ALPHA", k["ALPHA"], r2)
    v.put("N_TRIO", ("n_trio_units",), i0)
    v.derive("EPS", lambda e: e, [("tests", "H3_IL_Shift_es", "sesoi")], r3)
    for U, l, _ in LANGS:
        t = ("tests", f"H1_IL_Order_{l}")
        v.put(f"H1_{U}", t + ("rho_c",), r3)
        v.put(f"H1_{U}_N", t + ("n",), i0)
        v.put(f"H1_{U}_LO", t + ("ci95_rho_c", 0), r2)
        v.put(f"H1_{U}_HI", t + ("ci95_rho_c", 1), r2)
        v.put(f"H1_{U}_P", t + ("p_perm_one_sided",), pfloor)
        t2 = ("tests", f"H2_IL_Moderates_Language_{l}")
        v.put(f"H2_{U}", t2 + ("rho_partial",), r3)
        v.put(f"H2_{U}_N", t2 + ("n",), i0)
        t3 = ("tests", f"H3_IL_Shift_{l}")
        v.put(f"H3_{U}", t3 + ("delta_IL",), s3)
        s = ("sensitivities", l, "S-COI")
        v.put(f"COI_H2_{U}", s + ("H2", "rho_partial"), r3)
        v.put(f"DRIFT_{U}_N", ("sensitivities", l, "S-Drift", "H1", "n"), i0)
    v.put("COI_UNITS", ("sensitivities", "es", "S-COI", "n_units"), i0)
    v.put("COI_ZH", ("sensitivities", "zh", "S-COI", "H1", "rho_c"), r3)
    v.put("COI_ZH_N", ("sensitivities", "zh", "S-COI", "H1", "n"), i0)
    drift = [("sensitivities", l, "S-Drift", "H1", "rho_c") for _, l, _ in LANGS]
    v.derive("DRIFT_MIN", lambda *x: min(x), drift, r2)
    v.derive("DRIFT_MAX", lambda *x: max(x), drift, r2)
    v.put("D3", ("descriptives", "D3_benchmark_t1_vs_t4_EN", "rho_c"), r2)
    v.word("AI_USE", ai_use_statement(), "papers/v0_65/v0_65_paper_draft.md Declarations, Use of AI tools, verbatim")
    # guards for statements the text makes in words
    assert src["tests"]["H1_IL_Order_ko"]["verdict"] == "UNDETERMINED" and src["tests"]["H1_IL_Order_ko"]["n"] == k["N_FLOOR"] - 1
    assert [src["tests"][f"H1_IL_Order_{l}"]["verdict"] for l in ("es", "zh")] == ["CONFIRMED", "CONFIRMED"]
    assert [src["tests"][f"H2_IL_Moderates_Language_{l}"]["verdict"] for _, l, _ in LANGS] == ["MARGINAL", "MARGINAL", "CONFIRMED"]
    assert [src["sensitivities"][l]["S-COI"]["H2"]["verdict"] for l in ("es", "ko")] == ["FALSIFIED", "CONFIRMED"]
    assert src["tests"]["H3_IL_Shift_es"]["verdict"] == "FALSIFIED"
    assert all(src["sensitivities"][l]["S-Drift"]["H1"]["verdict"] == "UNDETERMINED" for _, l, _ in LANGS)
    for _, l, _ in LANGS:
        cr = src["tests"][f"H3_IL_Shift_{l}"]["channel_rates"]
        up = [cr[ch]["mean_rate_l"] > cr[ch]["mean_rate_en"] for ch in ("cat", "cult")]
        assert up == ([True, True] if l == "es" else [False, False])
    return v, src


def chart_data(src):
    out = []
    for U, l, name in LANGS:
        t = src["tests"][f"H1_IL_Order_{l}"]
        out.append({"key": f"H1_{U}", "label": name, "rho": t["rho_c"], "ci95": t["ci95_rho_c"], "n": t["n"],
                    "verdict": t["verdict"]})
    return out


def write_provenance(v, extra=None):
    PROV_OUT.parent.mkdir(parents=True, exist_ok=True)
    out = {"_note": "Every number printed in TS-BR-v0.65-r1 and its chart: name -> source, JSON path (or locked "
                    "constant), raw value, format. Results: osf/v65/outputs/v65_verdicts.json (tag v0.65-scored); "
                    "decision lines: osf/v65/scripts/score_v0_65.py (locked, tag v0.65-prereg-r1).",
           "sources_sha256": {str(p.relative_to(ROOT)): _sha(p) for p in (VERDICTS, SCORER, PAPER_MD)},
           "values": v.prov}
    if extra:
        out.update(extra)
    PROV_OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False, default=str) + "\n", encoding="utf-8")
    return PROV_OUT


if __name__ == "__main__":
    v, src = load()
    for n, s in v.vals.items():
        print(f"{n:<14} {s if len(s) < 90 else s[:90] + '...'}")
