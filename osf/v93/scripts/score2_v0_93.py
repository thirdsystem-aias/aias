"""score2_v0_93.py -- second scorer, in plain Python, from sections 4 and 5 of the registration. Uses none of the first scorer's functions.

It works out the words and figures again from data/v93_coded.csv and stops if one differs. Then it reads the answers a second way, for the
line in section 5: every name of the two dictionaries anywhere in the text, descriptions included (names that are common words are left out).
"""
import csv
import json
import statistics
import subprocess
import sys

from scipy.special import stdtrit

import config_v0_93 as K
import read_v0_93 as R


def share(by_question):
    """[(listed, all)] a question -> share, low, high"""
    q = list(by_question)                                                   # a question without a name stays one of the sample
    total = sum(n for _, n in q)
    if not total or len(q) < 2:
        return None, None, None
    c = sum(a for a, _ in q) / total
    left = [a - c * n for a, n in q]                                        # they add up to zero
    se = statistics.stdev(left) * len(q) ** 0.5 / total
    t = stdtrit(len(q) - 1, 0.975)
    return c, c - t * se, c + t * se


def label(c, lo, hi):
    if c is None:
        return "CAN'T TELL"
    return "COVERS" if lo >= 0.90 else "MISSES" if hi < 0.90 else "CAN'T TELL"


def main():
    res = json.loads((K.DATA / "v93_verdicts.json").read_text(encoding="utf-8"))
    rows = [r for r in csv.DictReader((K.DATA / "v93_coded.csv").read_text(encoding="utf-8").splitlines()) if r["study"] != "v1.44"]
    words, bad = [], []
    for c, v in res["categories"].items():
        d, unk, n = {}, 0, 0
        for r in rows:
            if r["category"] == c:
                a, b, x = ([y for y in r[k].split("|") if y] for k in ("listed", "unlisted", "unknown"))
                p = d.setdefault(r["question"], [0, 0])
                p[0], p[1], unk, n = p[0] + len(a), p[1] + len(a) + len(b), unk + len(x), n + len(a) + len(b)
        s = share(list(d.values()))
        w = label(*s) if unk <= 0.02 * (n + unk) else "CAN'T TELL"
        words += [w] if c not in ("v0.20", "v0.21", "v0.23") else []
        if w != v["word"] or any((x is None) != (y is None) or (x is not None and abs(x - y) > 1e-9) for x, y in zip(s, (v["cover"], v["low"], v["high"]))) or n != v["names"]:
            bad.append((c, w, s, v["word"], v["cover"]))
    study = "CONFIRMED" if words.count("COVERS") >= 6 else "FALSIFIED" if words.count("MISSES") >= 3 else "UNDETERMINED"
    if bad or study != res["verdict"]:
        print("DIFFERENT", study, res["verdict"], bad)
        sys.exit(1)
    print("SAME", study)

    nm, out = R.load(K.PREREG, K.CATEGORIES), {}
    count = {c: {} for c in K.CATEGORIES}
    for s in ("v0.75", "v1.28"):
        commit, path = K.RAW[s]
        for x in subprocess.run(["git", "-C", str(K.ROOT), "show", f"{commit}:{path}"], capture_output=True, check=True).stdout.decode("utf-8").splitlines():
            r = json.loads(x)
            if r["substrate"] in count and r["status"] == "ok" and (r["text"] or "").strip():
                t = R.bare(R.LINK.sub(lambda m: m.group(1) or " ", r["text"].translate(R.PLAIN)))
                hit = {(b, on) for b, on, rx in nm[r["substrate"]].any if rx.search(t)}
                p = count[r["substrate"]].setdefault(r["probe_id"], [0, 0])
                p[0] += sum(on for _, on in hit)
                p[1] += len(hit)
    for c, d in count.items():
        s = share(list(d.values()))
        out[c] = {"cover": s[0], "low": s[1], "high": s[2], "word": label(*s)}
    (K.DATA / "v93_anywhere.json").write_text(json.dumps(out, indent=1) + "\n")
    print("anywhere in the text:", {K.CATEGORIES[c]: round(100 * v["cover"], 1) for c, v in out.items() if v["cover"] is not None})


if __name__ == "__main__":
    main()
