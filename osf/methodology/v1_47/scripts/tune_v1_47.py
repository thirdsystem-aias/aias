"""tune_v1_47.py -- chooses how much the trait parts are held back, and the size of the margin, on answers that are public and were seen before.
Writes prereg/tuning_v1_47.json. Fixed seed; the labels of the study never use it.

Read at fixed commits: v0.75 (36 grid questions, 3 runs, the three newest models; and the older archive's 28 or 14 situations, by two other writers), v1.44 (24 of the 36, three older models)."""
import csv
import io
import json
import subprocess
from collections import defaultdict

import numpy as np

import config_v1_47 as K
import model_v1_47 as M

V75, V144 = "75099f7c", "91158d63"
LAM = [0.25, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0, 1e6]
LOW = ["HO-WHY-B", "IN-WHY-B", "P0-SK-WHY-B", "P0-CO-WHY-B", "P0-SP-WHY-B"]      # "without spending much", "want to pay less", "tight budget", "affordable", "without overspending"
OLDER = ["claude-opus-4-5", "gpt-4o", "gemini-2.5-flash-lite"]
DRAWS = 300


def show(ref, path):
    return subprocess.run(["git", "show", f"{ref}:{path}"], cwd=K.ROOT, capture_output=True, check=True).stdout.decode("utf-8")


def rows(ref, path):
    return list(csv.DictReader(io.StringIO(show(ref, path))))


def codes(v):
    return [v["budget"] == 0, v["budget"] == 2, v["need"] == 1, v["need"] == 2, v["need"] == 3, v["buyer"] == 2]


def main():
    lv = {p["probe_id"]: p["levels"] for p in map(json.loads, show(V75, "osf/v75/prereg/probes_v0_75.jsonl").splitlines()) if p.get("levels")}
    new, old = rows(V75, "osf/v75/data/v75_coded.csv"), rows(V144, "osf/methodology/v1_44/data/v144_coded.csv")
    arch = defaultdict(lambda: defaultdict(list))
    for r in rows(V75, "osf/v75/prereg/other_questions_v0_75.csv"):
        arch[(r["category"], r["question"])][r["unit"]].append(float(r["rate"]))
    rng, T, N = np.random.default_rng(1470001), defaultdict(list), defaultdict(list)

    def cube(R, c, models, names):
        got = {(r["question"], r["model"], r["run"]): set(r["named"].split("|")) for r in R if r["category"] == c and r["question"] in lv}
        qs = sorted({k[0] for k in got})
        runs = sorted({k[2] for k in got if k[1] in models})
        return qs, np.array([[[[float(b in got.get((q, m, u), ())) for b in names] for q in qs] for u in runs if all((q, m, u) in got for q in qs)] for m in models])      # model, run, question, brand

    for c in sorted({r["category"] for r in new}):
        names = sorted({b for r in new + old if r["category"] == c for b in r["named"].split("|") if b} | {b for (k, _), d in arch.items() if k == c for b in d})
        aq = {q: np.array([np.mean(arch[(c, q)].get(b, [0])) for b in names]) for (k, q) in sorted(arch) if k == c}
        rest = [q for q in aq if q not in LOW]
        for tag, R, models in (("", new, K.MODELS), (", older models", old, OLDER)):
            qs, y = cube(R, c, models, names)
            x, L = np.array([codes(lv[q]) for q in qs], float), [lv[q] for q in qs]
            for _ in range(DRAWS):
                tr = np.array([rng.choice(i) for n in range(4) for p in range(3) if (i := [j for j, v in enumerate(L) if v["need"] == n and v["budget"] == p])])
                z = np.mean([y[m, rng.integers(y.shape[1])] for m in range(3)], 0)
                k, te = z[tr].mean(0) >= K.FLOOR, np.setdiff1d(np.arange(len(qs)), tr)
                for s in LAM:
                    f = M.fit(x[tr], z[tr], s)
                    for j, n in ((0, "low price"), (1, "pay more")):
                        t = te[x[te, j] == 1]
                        T[(f"same writer, {n}{tag}", s, c)].append(np.abs(M.predict(f, x[t]) - z[t].mean(0))[k].mean())
                    if not tag:
                        for a, qq, zz in ((1, [q for q in aq if q in LOW], np.eye(6)[:1]), (0, rest, np.zeros((1, 6)))):
                            p, seen = M.predict(f, zz), np.mean([aq[q] for q in qq], 0)
                            T[("other writers, low price" if a else "other writers, no trait", s, c)].append(np.abs(p - seen)[k].mean())
                            if s == K.SHRINK:
                                v = np.clip(p, 0.1, 0.9)
                                N[(a, len(qq), c)].append((((p - seen) ** 2 / (v * (1 - v)))[k].mean(), (np.abs(p - seen) / np.sqrt(v * (1 - v)))[k]))
                if not tag:
                    T[("other writers, low price", "same kind", c)].append(np.abs(z[tr][x[tr, 0] == 1].mean(0) - aq[[q for q in aq if q in LOW][0]])[k].mean())
    cs = sorted({k[2] for k in T})
    kinds = list(dict.fromkeys(k[0] for k in T))
    tab = {n: {str(s): round(100 * float(np.mean([np.mean(T[(n, s, c)]) for c in cs])), 1) for s in LAM + ["same kind"] if (n, s, cs[0]) in T} for n in kinds}
    rel = {str(s): round(float(np.mean([tab[n][str(s)] / tab[n]["1000000.0"] for n in kinds])), 3) for s in LAM}
    one, many = [np.mean([np.mean([v[0] for v in N[k]]) for k in N if k[0] == a]) for a in (1, 0)]
    n = 1 / np.mean([1 / k[1] for k in N if k[0] == 0])
    b = (one - many) / (1 - 1 / n)
    a = max(0.0, one - b)
    d = np.concatenate([np.concatenate([v[1] for v in N[k]]) / np.sqrt(a + b / k[1]) for k in N])
    out = {"note": "Exploratory, on answers seen before. Miss in points, by how much the trait parts are held back; 1000000.0 is the brand's average.", "miss": tab, "miss_relative_to_the_average": rel,
           "best": min(rel, key=rel.get), "margin": {"A": round(float(a), 3), "B": round(float(b), 3), "multiplier_that_holds_90": round(float(np.quantile(d, 0.9)), 3), "one_question": round(float(one), 3), "many_questions": round(float(many), 3), "many": round(float(n), 1)}}
    (K.PREREG / "tuning_v1_47.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
