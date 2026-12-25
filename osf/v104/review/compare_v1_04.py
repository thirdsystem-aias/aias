#!/usr/bin/env python3
"""compare_v1_04.py -- the third scorer (blind_v1_04.py, frozen before the scripts were opened) against the study's two, on made-up answers:
five names an answer, with holes, refusals (an answer that names nobody), many level names, short answers, names outside the file of spellings.
Opens no answer of v0.80."""
import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
H = Path(__file__).resolve().parent
sys.path[:0] = [str(H), str(H.parent / "scripts")]
import blind_v1_04 as B      # noqa: E402
import config_v1_04 as K      # noqa: E402
import power_v1_04 as P      # noqa: E402
import score2_v1_04 as S2      # noqa: E402
import score_v1_04 as S      # noqa: E402

PICK = {"power's worlds": None, "few brands, level names": "ties", "holes": "holes", "refusals": "refusals", "short answers": "short", "one AI refuses most": "one", "almost nobody named": "empty"}


def made(kind, world, g, n=10):
    R = []
    for c in range(n):
        if kind == "ties":                                      # eight brands, each answer five of them at random: many equal counts
            y = np.zeros((8, 48, 3))
            np.put_along_axis(y, np.argsort(g.random(y.shape), axis=0)[:5], 1, axis=0)
        else:
            y, _ = P.category(g, c, **P.WORLDS[world][1])
        for j in range(48):
            for k, m in enumerate(K.AIS):
                b = [("~" if i % 3 == 0 else "") + f"b{i:02d}" for i in np.flatnonzero(y[:, j, k])]
                u = g.random()
                if kind == "holes" and u < .03:
                    continue
                if (kind == "refusals" and u < .15) or (kind == "one" and k == 1 and u < .7) or (kind == "empty" and u < .93):
                    b = []
                if kind == "short":
                    b = b[:g.integers(0, 6)]
                R.append({"category": f"c{c:02d}", "set": K.SETS[j // 12], "question": f"c{c:02d}-{j:02d}", "model": m, "brands": b})
    return R


def close(a, b):
    return (a is None and b is None) or (a is not None and b is not None and abs(a - b) < 1e-9)


bad = n = 0
for kind_name, kind in PICK.items():
    words = []
    for t in range(12):
        g = np.random.default_rng(10400 + 100 * t + list(PICK).index(kind_name))
        R = made(kind, (t + 7) % len(P.WORLDS), g)
        a, table = S.score(R)
        s2 = S2.same(S2.work({(r["category"], r["set"], r["question"], r["model"]): r["brands"] for r in R}), a)
        b = B.score([(r["category"], r["set"], r["question"], r["model"], r["brands"]) for r in R])
        e, m, x = a["beside"], b["main"], []
        x += [] if a["word"] == b["word"] else ["word"]
        x += [] if a["only_which_ai"] == (b["word"][0] == "Y" and (b["ai"]["lo"] is None or b["ai"]["lo"] <= 1e-9)) else ["only"]
        x += [] if a["categories"] == m["n"] and all(close(p, q) for p, q in ((a["points"], m["mean"]), (a["low"], m["lo"]), (a["high"], m["hi"]))) else ["main"]
        x += [] if a["by_category"].keys() == m["points"].keys() and all(close(a["by_category"][c], m["points"][c]) for c in m["points"]) else ["by category"]
        if e:
            av = lambda d: float(np.mean(list(d.values()))) if d else None
            x += [q for q, p, r in (("won", e["swaps_won"]["mean"], av(m["won"])), ("ai", e["against_each_ais_own_leaderboard_points"]["mean"], b["ai"]["mean"]),
                                    ("differ", e["lists_differ"]["mean"], av(b["differ"])), ("hold", e["own_list_in_the_first_five_there"]["mean"], av(b["hold"])),
                                    ("hold leaders", e["leaderboard_in_the_first_five_there"]["mean"], av(b["hold_lead"]))) if not close(p, r)]
            x += [] if len(table) == sum(z["main"] is not None for v in b["cases"].values() for z in v) else ["cases"]
        n, bad = n + 1, bad + bool(x or s2)
        words.append(a["word"][:4] + "*" * a["only_which_ai"])
        if x or s2:
            print(kind_name, t, "third:", x, "second:", s2)
    print(kind_name, "|", " ".join(words))
print(n, "made-up studies,", bad, "with a difference")
sys.exit(bool(bad))
