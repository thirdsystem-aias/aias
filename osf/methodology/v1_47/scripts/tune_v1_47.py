"""tune_v1_47.py -- what the older, public answers say about the figure for questions of the same price, about the model and about the margin.
Writes prereg/tuning_v1_47.json. Fixed seed; no label of the study uses it. No answer of v0.80 is read.

Read at fixed commits: v0.75 (36 grid questions, 3 runs, the three newest models), v1.44 (24 of the 36, three older models), and the situations that two
other writers wrote for v1.29 (28 a category) and v1.28 (14 a category), all in free text. v0.80 asks for five names, so everything is worked out twice:
with every brand of our list that an answer names, and with the first five of them only."""
import csv
import io
import json
import re
import subprocess
from collections import defaultdict

import numpy as np

import config_v1_47 as K
import model_v1_47 as M

V75, V144, V129, V128 = "75099f7c", "91158d63", "add3dac2", "d76496b2"
LAM = [0.25, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0]
LOW = ["HO-WHY-B", "IN-WHY-B", "P0-SK-WHY-B", "P0-CO-WHY-B", "P0-SP-WHY-B"]      # "without spending much", "want to pay less", "tight budget", "affordable", "without overspending"
OLDER = ["claude-opus-4-5", "gpt-4o", "gemini-2.5-flash-lite"]
SUB = {"v20": "v0.20", "v21": "v0.21", "v23": "v0.23"}
DRAWS = 300
FORMS = ("every name", "first five names")


def show(ref, path):
    return subprocess.run(["git", "show", f"{ref}:{path}"], cwd=K.ROOT, capture_output=True, check=True).stdout.decode("utf-8")


def reader():
    """v0.75's own reader, taken from its published script, but with the names in the order in which the answer brings them."""
    src = show(V75, "osf/v75/scripts/score_v0_75.py")
    env = {}
    exec("import csv, html, re, unicodedata\nfrom collections import defaultdict\n" + src[src.index("PLAIN = {"):src.index("def read(p)")] + src[src.index("def pattern("):src.index("def patterns()")], env)
    P = defaultdict(list)
    for r in csv.DictReader(io.StringIO(show(V75, "osf/v75/prereg/names_v0_75.csv"))):
        P[r["category"]].append((r["unit"], env["pattern"](r["name"], r["case"])))
        if r["case"] == "cs" and re.search("[a-z]{3}", env["bare"](r["name"])):
            P[r["category"]].append((r["unit"], env["pattern"](r["name"].upper(), "cs")))

    def names(text, c):
        t, first = env["bare"](text), {}
        for u, rx in P[c]:
            m = rx.search(t)
            if m:
                first[u] = min(first.get(u, len(t)), m.start())
        return sorted(first, key=lambda u: (first[u], u))
    return names


def answers(ref, path, names):
    out = {}
    for r in map(json.loads, filter(str.strip, show(ref, path).splitlines())):
        c = SUB.get(r["substrate"], r["substrate"])
        if c in ("HOT", "INS", "v0.20", "v0.21", "v0.23") and r.get("status") == "ok" and (r.get("text") or "").strip() and r["condition"] == "S0" and r.get("phase") != "A":
            out[r["call_id"]] = (c, r["probe_id"], r["model_requested"], int(r["run"]), names(r["text"], c))
    return out


def codes(v):
    return [v["budget"] == 0, v["budget"] == 2, v["need"] == 1, v["need"] == 2, v["need"] == 3, v["buyer"] == 2]


def main():
    names = reader()
    lv = {p["probe_id"]: p["levels"] for p in map(json.loads, show(V75, "osf/v75/prereg/probes_v0_75.jsonl").splitlines()) if p.get("levels")}
    new, old = answers(V75, "osf/v75/data/v75_raw.jsonl", names), answers(V144, "osf/methodology/v1_44/data/v144_raw.jsonl", names)
    coded = {r["call_id"]: r["named"] for r in csv.DictReader(io.StringIO(show(V75, "osf/v75/data/v75_coded.csv")))}
    same = [set(v[4]) == set(filter(None, coded[k].split("|"))) for k, v in new.items() if k in coded]
    print("answers of v0.75 read as in its own file:", sum(same), "of", len(same))
    arch = [a for a in answers(V129, "osf/methodology/v1_29/data/v129_raw.jsonl", names).values() if a[1][:3] in ("P0-", "P1-")]
    arch += [a for a in answers(V128, "osf/methodology/v1_28/data/v128_raw.jsonl", names).values() if not a[1].endswith("-C0")]
    res = {}
    for form in FORMS:
        cutoff = 5 if form == FORMS[1] else 10 ** 6
        rng, T, N, length = np.random.default_rng(1470001), defaultdict(list), defaultdict(list), []

        def cube(R, c, models, brands):
            got = {(q, m, u): set(v[:cutoff]) for k, q, m, u, v in R if k == c and q in lv}
            qs, runs = sorted({k[0] for k in got}), sorted({k[2] for k in got if k[1] in models})
            return qs, [np.array([[[float(b in got[(q, m, u)]) for b in brands] for q in qs] for u in runs if all((q, m, u) in got for q in qs)]) for m in models]      # a model: run, question, brand

        cs = sorted({a[0] for a in new.values()})
        for c in cs:
            length += [len(v[:cutoff]) for k, q, m, u, v in new.values() if k == c and q in lv]
            brands = sorted({b for a in list(new.values()) + list(old.values()) + arch if a[0] == c for b in a[4]})
            by = defaultdict(lambda: defaultdict(list))
            for k, q, m, u, v in arch:
                if k == c and m in K.MODELS + ["gemini-4-argon"]:
                    by[q][m].append([float(b in v[:cutoff]) for b in brands])
            aq = {q: np.mean([np.mean(x, 0) for x in d.values()], 0) for q, d in sorted(by.items())}
            rest = [q for q in aq if q not in LOW]
            for tag, R, models in (("", new, K.MODELS), (", older models", old, OLDER)):
                qs, y = cube(list(R.values()), c, models, brands)
                x, L = np.array([codes(lv[q]) for q in qs], float), [lv[q] for q in qs]
                for _ in range(DRAWS):
                    tr = np.array([rng.choice(i) for n in range(4) for p in range(3) if (i := [j for j, v in enumerate(L) if v["need"] == n and v["budget"] == p])])
                    z = np.mean([a[rng.integers(len(a))] for a in y], 0)
                    k, te = z[tr].mean(0) >= K.FLOOR, np.setdiff1d(np.arange(len(qs)), tr)
                    F, usual = {s: M.fit(x[tr], z[tr], s) for s in LAM}, z[tr].mean(0)
                    middle = (x[tr, 0] == 0) & (x[tr, 1] == 0)
                    jobs = [("same writer, low price" + tag, x[te][x[te, 0] == 1], z[te][x[te, 0] == 1].mean(0), x[tr, 0] == 1), ("same writer, pay more" + tag, x[te][x[te, 1] == 1], z[te][x[te, 1] == 1].mean(0), x[tr, 1] == 1)]
                    if not tag:
                        jobs += [("other writers, low price", np.eye(6)[:1], np.mean([aq[q] for q in aq if q in LOW], 0), x[tr, 0] == 1), ("other writers, no price", np.zeros((1, 6)), np.mean([aq[q] for q in rest], 0), middle)]
                    for n, zz, seen, like in jobs:
                        kind = z[tr][like].mean(0)
                        T[(n, "brand's average", c)].append(np.abs(usual - seen)[k].mean())
                        T[(n, "same price", c)].append(np.abs(kind - seen)[k].mean())
                        for s in LAM:
                            T[(n, f"model, {s}", c)].append(np.abs(M.predict(F[s], zz) - seen)[k].mean())
                        if n.startswith("other"):
                            nq, v = 1 if n.endswith("low price") else len(rest), np.clip(kind, 0.1, 0.9)
                            N[(n.endswith("low price"), nq, c)].append((((kind - seen) ** 2 / (v * (1 - v)))[k].mean(), (np.abs(kind - seen) / np.sqrt(v * (1 - v)))[k]))
        kinds, who = list(dict.fromkeys(k[0] for k in T)), list(dict.fromkeys(k[1] for k in T))
        tab = {n: {w: round(100 * float(np.mean([np.mean(T[(n, w, c)]) for c in cs])), 1) for w in who} for n in kinds}
        rel = {str(s): round(float(np.mean([tab[n][f"model, {s}"] / tab[n]["brand's average"] for n in kinds])), 3) for s in LAM}
        one, many = [np.mean([np.mean([v[0] for v in N[k]]) for k in N if k[0] == a]) for a in (True, False)]
        n = 1 / np.mean([1 / k[1] for k in N if not k[0]])
        b = max(0.0, (one - many) / (1 - 1 / n))
        a = max(0.0, one - b)
        d = np.concatenate([np.concatenate([v[1] for v in N[k]]) / np.sqrt(a + b / k[1]) for k in N])
        res[form] = {"brands_an_answer": round(float(np.mean(length)), 1), "miss": tab, "low price, other writers, by category": {c: {w: round(100 * float(np.mean(T[("other writers, low price", w, c)])), 1) for w in ("brand's average", "same price", "model, 1.0")} for c in cs},
                     "model_against_the_average": rel, "best_shrink": min(rel, key=rel.get), "margin": {"A": round(float(a), 3), "B": round(float(b), 3), "multiplier_that_holds_90": round(float(np.quantile(d, 0.9)), 3)}}
    out = {"note": "Exploratory, on answers seen before. Miss in points, mean of five categories. The model by how much its parts are held back.", "forms": res}
    (K.PREREG / "tuning_v1_47.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
