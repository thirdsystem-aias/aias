#!/usr/bin/env python3
"""Every registered outcome through the paper's words, on made-up figures: 3 results of H1, of H2 and of the check, the mixed lists apart or not, and too few
categories. test_paper_v0_80.py STUDY SECOND RELEASE [--print]     the three are a made-up study (brands called "Fake ...")"""
import copy
import itertools
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import fill_paper_v0_80 as F  # noqa: E402

RANGE = {"H_NumberOne": {"FALSIFIED": (.4, .23, .57), "CONFIRMED": (.93, .86, .99), "UNDETERMINED": (.74, .6, .88)}, "H_One": {"FALSIFIED": (.2, .1, .3), "CONFIRMED": (.7, .55, .85), "UNDETERMINED": (.42, .25, .58)},
         "check_holds": {"FALSIFIED": (.4, .3, .5), "CONFIRMED": (.91, .79, 1.02), "UNDETERMINED": (.7, .55, .85)}}
JUDGE = re.compile(r"\b(best|better|winn\w+|awards?|leading|leader|favou?rite|trusted|recommend\w*|endorse\w*|beats?|worst|superior)\b", re.I)
base = F.Study(*map(Path, sys.argv[1:4]))
seen, n = {}, 0
for a, b, c in itertools.product(*(RANGE[k] for k in RANGE)):
    for mix, few in (((-.11, -.21, -.01), 0), ((-.05, -.12, .02), 0), ((.1, .02, .18), 0), ((-.05, -.12, .02), 1)):
        if few and {a, b, c} != {"UNDETERMINED"}:
            continue
        s = copy.deepcopy(base)
        for k, lab in zip(RANGE, (a, b, c)):
            s.T[k].update(zip((F.NAME[k], "low", "high"), RANGE[k][lab]), label=lab)
        s.T["mixed_writers"].update(zip(("difference", "low", "high"), mix))
        if few:
            s.use, s.few, s.left = s.use[:13], True, [F.CATS[x].lower() for x in s.use[13:]]
        s.passes = c == "CONFIRMED"
        if not s.passes:
            s.top, s.named = {x: [] for x in s.use}, {}
        s.top = {x: s.top[x] for x in s.use}
        B, n = F.texts(s), n + 1
        assert ("H1 is " + a.lower()) in B["R_MAIN"] and ("H2 is " + b.lower()) in B["R_AI"], (a, b, c)
        assert s.passes or not (B["R_TOPS"] or B["R_TWICE"] or "named most in" in B["A_TOP"]), "a top is mentioned although the check did not pass"
        assert s.passes and base.passes or F.tops_table(s).count("none shown") == len(s.use)
        for k, v in B.items():
            assert not re.search(r"\bnan\b|None|\{|  |\.\.|\ba share of n/a", v), (k, v)
            assert not re.search(r"\w['’](t|s been|re|ve|ll)\b|\bI\b", v), ("contraction or first person", v)
            assert not JUDGE.search(v), ("a word of judgment", v)
            assert "first name" not in v and (not few or "may matter" not in v), ("the first name of an answer, or a reading with too few categories", v)
            for x in re.split(r"(?<=[.?]) (?=[A-Z*])", v):
                seen.setdefault((k, re.sub(r"[-+]?\d[\d.,]*", "#", x)), x)
print(n, "outcomes,", len(seen), "different sentences")
if "--print" in sys.argv:
    print("\n".join(f"{k}: {x}" for (k, _), x in seen.items()))
