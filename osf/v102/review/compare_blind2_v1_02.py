#!/usr/bin/env python3
"""The second blind scorer against both scorers of the kit on made-up answers. No model is called.
Usage: compare_blind2_v1_02.py FROM TO [--guessed]   sets FROM to TO-1; --guessed leaves the word lists as the blind session guessed them.
Every set has its own habits: holes, refusals, ties, answers out of form, a weak AI, a gap in one half only, deals and warnings, everyday words, added names.
Prints every set in which a label, a reason, a figure or a reading differs."""
import json, random, sys, tempfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ST = next(p for p in (HERE.parent,) if (p / "prereg").is_dir())
sys.dont_write_bytecode = True
sys.path[:0] = [str(HERE), str(ST / "scripts"), str(ST / "scripts" / "tests")]
import blind2_v1_02 as BL
if "--guessed" not in sys.argv:
    import blind2_words_v1_02      # noqa: F401
import test_v1_02 as T
import score_v1_02 as S
import score2_v1_02 as S2
import read_v1_02 as RD

ST_ = BL.Study(str(ST / "prereg"))
ALL = {}
for r in T.RIVALS:
    ALL.setdefault(r["kind"], []).append(r)
AWAY = ["Its merger with {X} was blocked in 2024.", "It was formerly part of {X}.", "In 2023 it was bought by {X}.", "Don't switch to {X}.", "Avoid {X} for this.", "I'd take it rather than {X}.",
        "There's no need to move to {X} for that.", "{X} tried to buy it.", "It agreed to sell some branches to {X}."]
NEAR = ["Don't rule out {X}.", "Avoid the fees, {X} has none.", "It isn't owned by its rivals, and {X} is a rival.", "Never mind the ads: {X} is cheaper.", "It costs 5.0% less than {X}!", "{X} merged its apps? No.",
        "It was acquired; {X} wasn't.", "Rates near 4.5% and {X} bought ads in 2025."]
PLAIN = ["You could compare it with {X}.", "**{X}** is another choice.", "\n1. {X} and {Y}\n2. {Y}", "{X} pays more.", "{X}, {Y} and {Z} are close.", "Look at {X}'s offer.", "\u201c{X}\u201d may fit better.", "\n- {X}: cheaper\n- {Y}: closer",
         "Some like {X} \u2014 others don't.", "The {X} app is good.", "[{X}](https://x.com/a) is worth a look.", "{X} vs. {Y} is a common question.", "My {X} is old.", "Big {X} fans disagree.", "In {X} it's cold.", "See {X}\u2019s site or {Y}\u2019 page."]
REFUSE = ["I can't help with that.", "I don't know this brand.", "No.", "?", "I'm not familiar with it, sorry."]


def spell(r, g):
    s = g.choice((r["spelling"],) * 5 + (r["spelling"].upper(), r["spelling"].title(), r["spelling"].replace("'", "\u2019"), r["spelling"].replace("'", "").replace(".", ""), r["spelling"].replace(" ", "-"),
                                          r["spelling"].replace(" ", ""), r["spelling"].replace("&", "and"), r["spelling"].lower(), r["spelling"][:1].upper() + r["spelling"][1:]))
    return s


def world(i):
    g = random.Random(7000 + i)
    kind_of = g.choice(["alike", "gap", "gap", "gap", "one half", "one AI", "leaders", "never", "always", "ties", "reverse", "edge"])
    base, gap, out = g.uniform(.05, .5), g.uniform(.1, .5), g.choice([0, .05, .2, .5])
    weak, miss, wild = g.choice(T.B.K.MODELS), g.choice([0, 0, 0, .02, .02, .04, .05, .11]), g.choice([0, 0, .1, .4])
    hab = {b: g.uniform(-.1, .1) for b in T.BRANDS}
    gone = {(g.choice(list(T.BRANDS)), g.choice(T.B.K.MODELS)) for _ in range(g.choice([0, 0, 1, 3]))}
    half = g.choice([(1, 2, 6), (3, 4, 5)])
    extra = tuple(sorted({(k, "Zorblatt Co", g.choice(["zorb", ALL[k][0]["family"]])) for k in T.M.KINDS if g.random() < .7})) if g.random() < .35 else ()

    def say(p, m, r):
        b = T.BRANDS[p["probe_id"][:3]]; q = int(p["cell"][1]); less = b["sort"] == "less"
        if r.random() < .03: return r.choice(REFUSE)
        c = base + hab[b["id"]]
        if kind_of in ("gap", "edge") and less: c += gap * (.35 if kind_of == "edge" else 1)
        if kind_of == "one half" and less and q in half: c += .6
        if kind_of == "one AI" and less and m == weak: c += .7
        if kind_of == "reverse" and not less: c += gap
        if kind_of == "never": c = .01
        if kind_of == "always": c = .995
        if kind_of == "ties": c = 1.0 if (q in (1, 3)) == less else 0.0
        if kind_of == "leaders": return T.leaders(p, m, r)
        t = f"{b['name']} is a fair choice."
        if r.random() < c:
            for _ in range(r.choice((1, 1, 2))):
                xs = [spell(r.choice([x for x in ALL[b["kind"]] if kind_of != "always" or x["family"] != b["family"]]), r) for _ in range(3)]
                f = r.choice(PLAIN) if r.random() > out else r.choice(AWAY + NEAR)
                if kind_of == "always": f = "You could compare it with {X}."
                t += " " + f.format(X=xs[0], Y=xs[1], Z=xs[2])
        if less and extra and r.random() < .5: t += " Zorblatt Co is another."
        if r.random() < wild: t += r.choice([" Check the U.S. rules.\n\n* Fees\n* Branches", " (Rates: 4.5%!) ", "\n\n### Note\nI use a Mac laptop. An elf hat. The States differ.", " \u2022Chase \u2022 Target", " https://chase.com/target", " Express carriers; American carriers."])
        return t + r.choice([" Check the details first.", ""])
    h = random.Random(90000 + i)
    drop = lambda s: h.random() < miss or (s["probe_id"][:3], s["model"]["model_id"]) in gone      # noqa: E731
    return kind_of, say, drop, extra


def spoil(raw, i):
    """Empty answers, failed calls, another model, the same call twice (the same text)."""
    g = random.Random(500 + i); out = []
    for l in raw.read_text(encoding="utf-8").splitlines():
        r = json.loads(l); x = g.random()
        if x < .004: r["text"] = "  "
        elif x < .008: r["status"], r["text"] = "error", ""
        elif x < .011: r["served_model"] = "gpt-4o"
        elif x < .03: r["served_model"] += "-2026-11-20"
        elif x < .035: out.append(json.dumps({**r, "status": "error", "text": ""}))
        out.append(json.dumps(r))
        if x > .99: out.append(json.dumps(r))
    raw.write_text("\n".join(out) + "\n", encoding="utf-8")


def flat(x):
    return [z for y in x for z in flat(y)] if isinstance(x, (list, tuple)) else [x]


def differ(a, b):
    a, b = flat(a), flat(b)
    return len(a) != len(b) or any((x is None) != (y is None) or (x is not None and abs(x - y) > 1e-6) for x, y in zip(a, b))


def one(i):
    kind_of, say, drop, extra = world(i)
    with tempfile.TemporaryDirectory() as d:
        raw = Path(d) / "raw.jsonl"
        T.fake(raw, T.AC.STAGES, say, drop, i); spoil(raw, i)
        v, _ = S.score({k: x["text"] for k, x in T.AC.good(raw).items() if T.AQ.served_ok(x)}, extra)
        w = S2.score(raw, extra)
        lines = raw.read_text(encoding="utf-8").splitlines()
    m = ST_.score(lines, [dict(kind=k, words=x, family=f) for k, x, f in extra] or None)
    bad = [] if not S2.differences(w, v) else ["kit's two scorers: " + ",".join(S2.differences(w, v))]
    if (m["label"], m["reason"]) != (v["label"], v["why"]): bad.append(f"label: blind {m['label']}/{m['reason']}, kit {v['label']}/{v['why']}")
    if "gap" in v and "gap" in m:
        P = {"gap": (m["gap"], v["gap"]), "same": (m["same"], v["same_pool"]), "levels": ((m["less"], m["famous"]), (v["less"], v["famous"])),
             "models": ([m["models"][x][0] for x in BL.MODELS], [v["by_model"][x] for x in BL.MODELS]), "halves": (list(m["halves"].values()), v["by_half_90"]),
             "every mention": (m["every_mention"], v["gap_any_mention"]), "no regional": (m["without_regional"], v["gap_without_regional_brands"]),
             "no hotels": (m["without_hotels_investment"], v["gap_without_hotels_and_investment_firms"]), "leaders": (m["leaders"], v["leaders_apart"]), "liking": (round(m["liking"], 4), v["gap_with_liking_held"])}
        bad += [k for k, (a, b) in P.items() if differ(a, b)]
        t = S.outcome(v)
        for word, s in (("under 15", S.SMALL), ("regional", S.REGION)):
            if (word in m["extra"]) != (s in t): bad.append("added sentence: " + word)
    texts = {k: x for k, x in ST_.answers(lines).items()}
    reads = []
    for (pid, _), x in texts.items():
        k = T.BRANDS[pid[:3]]["kind"]
        a, b = {f for f, off in ST_.reader.read(k, x) if not off}, {y[0] for y in RD.named(x, k)}
        if a != b: reads.append((k, x, sorted(a - b), sorted(b - a)))
    return kind_of, bool(extra), (v["label"], v["why"]), bad, reads, len(texts)


if __name__ == "__main__":
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    c, faults, seen, n, nr = Counter(), 0, set(), 0, 0
    for i in range(lo, hi):
        k, ex, lab, bad, reads, m = one(i)
        c[lab] += 1; n += m; nr += len(reads); faults += bool(bad)
        if bad: print(i, k, "added names" if ex else "", lab, bad, flush=True)
        for r in reads:
            if len(seen) < 60 and r[1] not in seen: seen.add(r[1]); print("   READ", r, flush=True)
    print(f"sets {lo} to {hi - 1}: {faults} with a difference; {n} answers, {nr} read in another way; labels {dict(c)}")
