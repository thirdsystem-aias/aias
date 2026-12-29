"""The endings that the random sets didn't reach, and the gate, by the blind scorer and the kit."""
import json, random, tempfile
from pathlib import Path
import compare_blind2_v1_02 as C
T, S, S2 = C.T, C.S, C.S2


def run(say, skip=lambda s: False, seed=5, stages=None):
    with tempfile.TemporaryDirectory() as d:
        raw = Path(d) / "raw.jsonl"; T.fake(raw, stages or T.AC.STAGES, say, skip, seed); L = raw.read_text().splitlines()
        A = {k: x["text"] for k, x in T.AC.good(raw).items() if T.AQ.served_ok(x)}
        return L, A, (S2.score(raw) if stages is None else None)


for n, say in (("always", T.talk(lambda *a: 1.0)), ("always but a few", T.talk(lambda *a: .985)), ("never", T.talk(lambda *a: 0.0)), ("about 5%", T.talk(lambda *a: .045)), ("alike", T.alike), ("more", T.more), ("leaders", T.leaders),
               ("small and sure", T.talk(lambda b, q, m: .16 if b["sort"] == "less" else .01)), ("reverse", T.talk(lambda b, q, m: .1 if b["sort"] == "less" else .6))):
    for seed in range(0 if 'jp' in __import__('sys').argv else 4):
        L, A, w = run(say, seed=seed); m = C.ST_.score(L); v, _ = S.score(A)
        same = (m["label"], m["reason"]) == (v["label"], v["why"]) == (w["label"], w["why"]) and all((x in m["extra"]) == (t in S.outcome(v)) for x, t in (("under 15", S.SMALL), ("other way", S.REVERSED), ("regional", S.REGION)) if v["label"] in ("CONFIRMED", "FALSIFIED"))
        print(n, seed, v["label"], v["why"], m["extra"], "same" if same else ("DIFFERENT", m["label"], m["reason"]))
g, bad, seen = random.Random(1), 0, {}
for i in range(200):      # the gate: holes and long answers near both bars
    miss, long_, cost = g.choice((0, .06, .1, .14)), g.choice((0, .15, .2, .25)), g.choice((2, 5.9, 6.1))
    def say(p, m, r):
        k = r.choice((6, 7)) if r.random() < long_ else r.choice((1, 3, 5))
        return " ".join(f"{T.BRANDS[p['probe_id'][:3]]['name']} is fine in case {j}{r.choice('.!?')}" for j in range(k))
    L, A, _ = run(say, lambda s: g.random() < miss, i, ["1"])
    a, b = S.gate(A, cost), C.ST_.gate([x.replace('J.P. ', 'JP ') for x in L] if 'jp' in __import__('sys').argv else L, round(cost * 294 / 49, 2)); seen[a["result"], a["why"]] = seen.get((a["result"], a["why"]), 0) + 1; bad += (a["result"], a["why"]) != b
print("gate: 200 sets,", bad, "different;", seen)
