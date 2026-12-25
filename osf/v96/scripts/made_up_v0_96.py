"""made_up_v0_96.py -- what each made-up forecaster would get. Results are drawn at random; no real result is read.

The forecasts and the studies are the real ones (the tests on which the two readings agree). For H_Next the chances are the real ones. 2,000 worlds a row, seed 960001.
"""
import json, random
from collections import Counter
import score_v0_96 as K
R = random.Random(960001); N = 2000
LAB = [K.YES, K.BETWEEN, K.NO, K.CANT]; W = [118, 42, 41, 27]
A = K.main_set(K.joined(K.load(K.S / "prereg/coding_a_v0_96.csv"), K.load(K.S / "prereg/coding_c_v0_96.csv")))

def draw(): return R.choices(LAB, W)[0]

def world(skill_yes, skill_other, clump):
    luck, rows = {}, []
    for r in A:
        ls = r["expected"].split(" or "); s = skill_yes if ls == [K.YES] else skill_other
        if r["study"] not in luck: luck[r["study"]] = draw()
        o = R.choice(ls) if R.random() < s else (luck[r["study"]] if R.random() < clump else draw())
        rows.append({**r, "outcome": o})
    return rows

def share(xs):
    c = Counter(xs); return {k: round(100 * c[k] / len(xs), 1) for k in ("CONFIRMED", "UNDETERMINED", "FALSIFIED")}

def row(name, sy, so, clump=0.0):
    rs = [K.beats_yes(world(sy, so, clump)) for _ in range(N)]
    print(f"| {name} | {sum(r['difference'][0] for r in rs) / N * 100:.0f} | {' / '.join(str(v) for v in share([r['label'] for r in rs]).values())} |")
    return {"difference": sum(r["difference"][0] for r in rs) / N, **share([r["label"] for r in rs])}

F, META = K.forecasts(); T = [k for k in F if META[k] == "test"]

def nxt(kind, shift):
    """Each study has its own surprise: with chance `shift` all its results follow the plain rule and ignore our chances."""
    labs = []; gain = 0
    for _ in range(N):
        odd = {k[0]: R.random() < shift for k in T}; out = {}
        for k in T:
            ls = list(F[k]); b = K.base(ls)
            if kind == "plain" or odd[k[0]]: p = b
            elif kind == "ours": p = F[k]
            elif kind == "surer": p = {l: v**2 for l, v in F[k].items()}
            else: p = {l: v**0.5 for l, v in F[k].items()}
            out[k] = R.choices(ls, [p[l] for l in ls])[0]
        r = K.nxt(out)["H_Next"]; labs.append(r["label"]); gain += r["gain"][0]
    return {"gain": gain / N, **share(labs)}

if __name__ == "__main__":
    out = {"past": {}, "next": {}}
    print("| Made-up forecaster | Lead over always yes, points | Conf. / undet. / fals., % |\n|---|---|---|")
    for n, a in [("knows nothing: results come as in the whole list", (0, 0)), ("the same, and results of one study go together", (0, 0, .5)),
                 ("right a little more often, 1 in 5 known", (.2, .2)), ("1 in 3 known", (.33, .33)), ("half known", (.5, .5)), ("half known, and results of one study go together", (.5, .5, .5)), ("2 in 3 known", (.67, .67)),
                 ("knows when it's a yes, and nothing else", (.5, 0)), ("knows when it isn't a yes, 1 in 3", (0, .33)), ("knows when it isn't a yes, half", (0, .5))]:
        out["past"][n] = row(n, *a)
    print("| Results come | Gain | Conf. / undet. / fals., % |\n|---|---|---|")
    for n, a in [("as our chances say", ("ours", 0)), ("as our chances say, but surer than we are", ("surer", 0)), ("as our chances say, but we're too sure", ("flatter", 0)), ("half of the studies ignore our chances", ("ours", .5)), ("as in the whole list", ("plain", 0))]:
        v = nxt(*a); out["next"][n] = v; print(f"| {n} | {v['gain']:.2f} | {v['CONFIRMED']} / {v['UNDETERMINED']} / {v['FALSIFIED']} |")
    json.dump(out, open(K.S / "prereg/made_up_v0_96.json", "w"), indent=1)
