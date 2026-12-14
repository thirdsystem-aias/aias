"""The E[J|sizes] alternatives of the 5 December audit (as described there),
recomputed with my own code for the published coding and for the combined run (apostrophe re-code;
ranks with exact ties). Question: does each variant that keeps the locked 74-brand domain stay above
the 0.70 ceiling in the combined run?
  main : mean over pairs with a non-empty union; hypergeometric E over the same pairs
  V0   : all 15 pairs, a pair of two empty sets scored 0 (E = 0)
  V1   : all 15 pairs, a pair of two empty sets scored 1 (E = 1)   [equals main algebraically]
  PP   : per-pair chance correction (j - e)/(1 - e) averaged over non-empty-union pairs; e = 1 skipped
  D84  : fork, 84-brand domain: a brand named by one model gets J_adj = 0 (not the locked domain)
"""
import json
import sys
from fractions import Fraction
from itertools import combinations

import os as _os
sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import recio as IO
import v18_rebuild as V18
from recio import PANEL


def variants(mf):
    sets = [frozenset(mf.get(m, ())) for m in PANEL]
    n = sum(1 for s in sets if s)
    if n == 0:
        return None
    jv, ev, n_empty = [], [], 0
    pp = []
    for a, b in combinations(sets, 2):
        u = a | b
        if not u:
            n_empty += 1
            continue
        j = Fraction(len(a & b), len(u))
        e = V18.e_pair(len(a), len(b)) if (a and b) else Fraction(0)
        jv.append(j); ev.append(e)
        if e != 1:
            pp.append((j - e) / (1 - e))
    sj, se, U = sum(jv, Fraction(0)), sum(ev, Fraction(0)), len(jv)
    out = {"n": n}
    if n >= 2:
        J, E = sj / U, se / U
        out["main"] = (J - E) / (1 - E)
        J0, E0 = sj / 15, se / 15
        out["V0"] = (J0 - E0) / (1 - E0)
        J1, E1 = (sj + n_empty) / 15, (se + n_empty) / 15
        out["V1"] = (J1 - E1) / (1 - E1)
        out["PP"] = sum(pp, Fraction(0)) / len(pp)
        out["D84"] = out["main"]
        out["raw"] = {"main": J, "V0": J0, "V1": J1, "PP": J, "D84": J}
    else:
        out["D84"] = Fraction(0)
        out["raw"] = {"D84": Fraction(0)}
    return out


def main():
    res = {}
    for coding, recode in (("published", False), ("recode", True)):
        fr, cnt, od = V18.wave_frames(V18.T1, recode)
        units = []
        for sub in V18.OMNI:
            for b, k in cnt[sub].items():
                phx = V18.phi_exact(k)
                if phx is None:
                    continue
                v = variants(fr[sub].get(b, {}))
                if v is None:
                    continue
                units.append((phx, Fraction(sum(k), 36), v))
        out = {}
        for key in ("main", "V0", "V1", "PP", "D84"):
            us = [(p, m, v[key]) for p, m, v in units if key in v]
            raw = [(m, v["raw"][key]) for p, m, v in units if key in v]
            out[key] = {"n": len(us),
                        "rho_phi_Jadj": V18.rho_exact([p for p, _, _ in us], [x for _, _, x in us]),
                        "rho_Jadj_mu": V18.rho_exact([x for _, _, x in us], [m for _, m, _ in us]),
                        "trigger_rho_J_mu_before_adjusting": V18.rho_exact([j for _, j in raw], [m for m, _ in raw])}
        res[coding] = out
        print(coding, json.dumps(out))
    _od = _os.environ.get("RECOMPUTE_OUT") or _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "results")
    _os.makedirs(_od, exist_ok=True)
    json.dump(res, open(_os.path.join(_od, "v18_E_alternatives.json"), "w"),
              indent=2)


if __name__ == "__main__":
    main()
