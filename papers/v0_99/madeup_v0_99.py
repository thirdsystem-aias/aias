#!/usr/bin/env python3
"""madeup_v0_99.py -- made-up answers for every ending of v0.99, scored by the study's own scorer, to test the texts. No model is called.
v0.80 has no score yet, so made-up answers of v0.80 stand in for it, as in the study's own tests. The brand names are only labels here.
Usage: madeup_v0_99.py OUT_DIR [--six] [ending ...]      writes OUT_DIR/<ending>/ with the files that the real study will have, and a file MADE_UP"""
import json
import random
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import values_v0_99 as V  # noqa: E402

K, S = V.K, V.S
SIX = "--six" in sys.argv      # the smaller study: set before the questions are built
if SIX and len(K.CATEGORIES) == 8:
    K.CATEGORIES = K.CATEGORIES[:6]
    K.N_PROBES -= 2 * (K.N_PEOPLE + K.N_TWINS + 3 * K.N_EACH + K.N_BARE)
    K.N_CALLS = K.N_PROBES * len(K.MODELS)
_socket = __import__("socket")
_open = _socket.socket.connect, _socket.create_connection
sys.path.insert(0, str(V.STUDY / "scripts/tests"))
import test_v0_99 as T  # noqa: E402  (blocks the network, which the texts don't need)
_socket.socket.connect, _socket.create_connection = _open

C0, GEM = K.MODELS[0], K.MODELS[2]
FAME, number, five = T.FAME, T.number, T.five
PEOPLE = ("people", "more", "bare")
turned = lambda c: FAME[c][::-1]      # noqa: E731


def mixed(c, seed=3):      # the same brands, half of them in another place
    x = list(FAME[c])
    i = sorted(random.Random(f"{c}{seed}").sample(range(40), 14))
    for a, b in zip(i, random.Random(f"{c}{seed}x").sample(i, len(i))):
        x[a] = FAME[c][b]
    return x


def top(c, g, noise, names=None, slope=9):
    w = [(-i / slope + g.gauss(0, noise), b) for i, b in enumerate(names or FAME[c])]
    return number([b for _, b in sorted(w, reverse=True)[:5]])


def by_set(people, twins, ours):
    return lambda p, g: (people if p["frame_id"] in PEOPLE else twins if p["frame_id"] == "twins" else ours)(p["substrate"], g)


std = lambda c, g: top(c, g, 1)      # noqa: E731
back = lambda c, g: top(c, g, 1, turned(c))      # noqa: E731
near_same = lambda c, g: top(c, g, 1, mixed(c))      # noqa: E731
flat = lambda k: lambda c, g: top(c, g, 1, random.Random(c + k).sample(FAME[c], 40), slope=40)      # noqa: E731


def added(c, g):      # four little-known brands are strong for the shoppers' words
    x = [b for i, b in enumerate(FAME[c]) if not 32 <= i < 36]
    return top(c, g, 1, x[:3] + FAME[c][32:36] + x[3:])


def old(sets):
    """v0.80's made-up answers, with some of its four sets turned around."""
    f = T.v80(cost=0.015 if SIX else 0.0105)
    rows = f["coded"].splitlines()
    out = [rows[0]]
    import csv
    import io
    R = list(csv.DictReader(io.StringIO(f["coded"])))
    for r in R:
        if r["set"] in sets:
            r["brands"] = r["lines"] = "|".join(five(r["category"], T.again(r["question"], r["model"]), names=turned(r["category"])))
    f["coded"] = T.IN.table(R, list(R[0])) if out else ""
    return f


WORLDS = {      # name: (ending, shade, side, near) with None for "anything", the answers, categories without answers of one model, v0.80, seed
    "yes": (("yes", "", None, "none"), by_set(std, std, std), (), None, 1),
    "yes_two_categories_lost": (("yes", "", None, None), by_set(std, std, std), ("cookware", "luggage") if not SIX else ("luggage",), None, 2),
    "no_both_kind": (("no", "both", "kind", None), by_set(std, std, back), (), None, 3),
    "no_both_writer": (("no", "both", "writer", None), by_set(std, back, back), (), None, 4),
    "no_order": (("no", "order", None, None), by_set(flat("p"), flat("p"), flat("o")), (), None, 5),
    "no_move": (("no", "move", None, None), by_set(lambda c, g: top(c, g, .25), lambda c, g: top(c, g, .25), lambda c, g: top(c, g, 3)), (), None, 6),
    "no_nearest_claude": (("no", "both", "kind", "claude"), by_set(std, std, back), (), ("grid", "openai", "google"), 7),
    "no_only_with_the_added_brands": (("no", "order", None, None), by_set(added, added, std), (), None, 11),
    "cant": (("cant", "", None, None), by_set(std, std, near_same), (), None, 8),
    "days_apart": ((None, None, None, "moved"), by_set(std, std, lambda c, g: top(c, g, .4)), (), None, 9),
    "too_few": (("few", "", "", ""), by_set(std, std, std), ("jeans", "makeup", "luggage"), None, 10),
}


def make(name, out):
    want, say, lost, turn, seed = WORLDS[name]
    d = Path(out) / name
    d.mkdir(parents=True, exist_ok=True)
    for f in d.glob("*"):
        f.unlink()
    (d / "MADE_UP").write_text("Made-up answers. Nothing here is a result.\n")
    (d / "made_up_size.json").write_text(json.dumps(list(K.CATEGORIES)) + "\n")
    with T.study(old(turn) if turn else None):
        recs = T.records(say, [(C0, c) for c in lost], seed)
        v = S.verdicts(T.rows(recs), S.old())
        (d / "v99_verdicts.json").write_text(json.dumps(v, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        (d / "outcome_v0_99.md").write_text(S.outcome(v), encoding="utf-8")
    (d / "events_v0_99.json").write_text(json.dumps({"collected_on": "January 6, 2027", "cost": "28.40", "hours": "5.5", "sources": "made up"}) + "\n")
    return V.Result(d)


def right(x, want):
    return all(w is None or w == g for w, g in zip(want, (x.key, x.shade, x.side, x.near)))


if __name__ == "__main__":
    bad, a = 0, [x for x in sys.argv[1:] if x != "--six"]
    for n in a[1:] or WORLDS:
        x, want = make(n, a[0]), WORLDS[n][0]
        bad += not right(x, want)
        print("ok " if right(x, want) else "BAD", n, x.key, x.shade, x.side, x.near, {k: x.val.get(k) for k in ("order", "order_lo", "order_hi", "move", "move_lo", "move_hi", "chance_order", "kw", "day", "n_used", "odd")})
    sys.exit(bad)
