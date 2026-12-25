"""score2_v1_46.py -- the second scorer of v1.46, written from section 4 of the registration in plain Python. It uses none of the first scorer's functions;
only the loader of the answers is shared. Run after score_v1_46.py: prints SAME or DIFFERENT."""
import json
import math
import sys
from pathlib import Path

T975 = {5: 2.5705818366147395, 6: 2.4469118487916806, 7: 2.3646242510102993}      # Student's t, 97.5%, by degrees of freedom


def mean(x):
    x = list(x)
    return math.fsum(x) / len(x)


def sd(x):
    m = mean(x)
    return math.sqrt(math.fsum((v - m) ** 2 for v in x) / (len(x) - 1))


def one(brands, sets):
    s = [[{b: mean(mean(b in run for run in ai) for ai in q) for b in brands} for q in st] for st in sets]      # step 1, by question
    share = [{b: mean(q[b] for q in st) for b in brands} for st in s]
    total = [math.fsum(x.values()) for x in share]                                                          # listed brands an answer
    part = [{b: x[b] / t for b in brands} for x, t in zip(share, total)]                                    # step 2
    keep = [b for b in brands if (share[0][b] + share[1][b]) / 2 >= 0.05 - 1e-9]                             # step 3
    if len(keep) < 5:
        return None

    def move(v):                                                                                            # step 4
        return math.sqrt(mean((v[0][b] - v[1][b]) ** 2 for b in keep) / 2) / sd([(v[0][b] + v[1][b]) / 2 for b in keep])

    def apart(z):                                                                                           # step 6
        hit = n = 0
        for i, a in enumerate(keep):
            for b in keep[:i]:
                d = [q[a] - q[b] for q in z]
                n += 1
                hit += abs(mean(d)) > 1.96 * sd(d) / math.sqrt(len(d)) + 1e-9
        return hit / n
    lin = [{b: part[k][b] + (q[b] - part[k][b] * math.fsum(q.values())) / total[k] for b in brands} for k in (0, 1) for q in s[k]]
    return math.log(move(part) / move(share)), apart(s[0] + s[1]), apart(lin)


def study(data):
    rows = [r for r in (one(b, s) for b, s in data.values()) if r]
    n, m = len(rows), mean(r[0] for r in rows)
    h = T975[n - 1] * sd([r[0] for r in rows]) / math.sqrt(n) if n - 1 in T975 else math.inf
    ratio, lo, hi, a, b = math.exp(m), math.exp(m - h), math.exp(m + h), mean(r[1] for r in rows), mean(r[2] for r in rows)
    w = "UNDETERMINED"
    if n >= 6 and ratio <= 0.90 and hi < 1 and a - b <= 0.03 + 1e-12:
        w = "CONFIRMED"
    elif n >= 6 and lo > 0.90:
        w = "FALSIFIED"
    return {"categories": n, "ratio": ratio, "low": lo, "high": hi, "separates": {"share": a, "mentions": b}, "word": w}


def same(x, y):
    return x["word"] == y["word"] and x["categories"] == y["categories"] and all(abs(x[k] - y[k]) < 1e-9 for k in ("ratio", "low", "high")) and all(abs(x["separates"][k] - y["separates"][k]) < 1e-9 for k in x["separates"])


if __name__ == "__main__":
    from inputs_v1_46 import load
    from lock_v1_46 import guard
    guard()
    first = json.loads((Path(__file__).resolve().parents[1] / "data/v146_verdict.json").read_text())["main"]
    second = study(load()[0])
    ok = same(first, second)
    print("SAME" if ok else f"DIFFERENT {first} {second}")
    sys.exit(not ok)
