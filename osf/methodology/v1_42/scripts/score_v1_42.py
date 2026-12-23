#!/usr/bin/env python3
"""score_v1_42.py -- compares the reader's marks with the program's codes, by the rules of the pre-registration.

  python3 score_v1_42.py MARKS                    first pass: results, disagreements and the two pages of the second look
  python3 score_v1_42.py MARKS --second MARKS2    adds the label of every disagreement
  options: --out FOLDER (default data/results), --draws N

MARKS is the saved file or the text pasted from the page, with anything before or after it. Its last line holds the number of
answers and a checksum, so a cut or changed text is refused. Needs the lock tag on origin and the key (data/key_v1_42.json, or
the path in AIAS_V142_KEY), whose fingerprint must be the one that was locked. No model is called.
"""
import argparse, csv, hashlib, io, json, random, re, sys, unicodedata, zlib
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy.stats import beta

import config_v1_42 as C
from build_v1_42 import page
from lock_v1_42 import lock_commit

HERE = C.STUDY
BAR, CEILING, KAPPA_MET, KAPPA_LOW, STEADY, SEED_BOOT, DRAWS = C.BAR, C.CEILING, C.KAPPA_MET, C.KAPPA_LOW, C.STEADY, C.SEED_BOOT, C.DRAWS          # section 5
STUDY = {"v45": "four consumer categories, fifth wave", "v44": "eight service categories", "v69": "one-name answers", "v70": "lists of 50"}
CODES = {"M2": "apostrophes"}          # M2 prints figures on the codes with only the apostrophes corrected; the others on the codes with the clear misses of v1.36 added
PAPERS = {"M1": ("v45", "v44"), "M2": ("v45",), "M3": ("v45",), "M4": ("v45", "v44", "v69")}
NOBODY = "(no brand)"


# ------------------------------------------------------------------ reading
def block_of(text):
    """The table inside a file or a pasted message, once its last line has confirmed that it is whole."""
    L = [x.rstrip() for x in re.split(r"\r?\n", text.replace("\ufeff", "")) if x.strip()]
    if sum(x.startswith("kit,sum,") for x in L) > 1:
        sys.exit("REFUSED: the text holds more than one set of marks; keep only the last one")
    s = next((n for n, x in enumerate(L) if x.startswith("kit,sum,")), None)
    e = next((n for n, x in enumerate(L) if x.startswith("#end,")), None)
    if s is None:
        sys.exit("REFUSED: no marks found in this text")
    if e is None or e < s:
        sys.exit("REFUSED: the text is cut, its last line is missing")
    part, end = L[s:e], L[e].split(",")
    if end[1:] != [str(len(part) - 1), f"{zlib.crc32(chr(10).join(part).encode()):08x}"]:
        sys.exit("REFUSED: the text is cut or was changed on the way")
    return "\n".join(part)


def read_marks(path, mode, total):
    rows = list(csv.DictReader(io.StringIO(block_of(Path(path).read_text(encoding="utf-8")))))
    if not rows or any(r["sum"] != total or r["mode"] != mode for r in rows):
        sys.exit("REFUSED: this file doesn't belong to this kit")
    if len({r["id"] for r in rows}) != len(rows):
        sys.exit("REFUSED: an answer appears twice in the file")
    return {r["id"]: r for r in rows}


def check(rows, allowed):
    """allowed: id -> (marks that exist, most marks an answer can have)"""
    for i, r in rows.items():
        if i not in allowed:
            sys.exit(f"REFUSED: there is no answer {i} in this kit")
        m = [x for x in r["marks"].split("|") if x]
        if set(m) - set(allowed[i][0]) or len(m) > allowed[i][1] or len(set(m)) != len(m) or not {r["other"], r["none"], r["unsure"]} <= {"0", "1"} or (r["none"] == "1" and (m or r["other"] == "1")) or not (m or r["other"] == "1" or r["none"] == "1"):
            sys.exit(f"REFUSED: the marks of answer {i} can't come from the page")
    return rows


def norm(codes):
    return {NOBODY if c in ("SAME", "NONE") else c for c in codes}


def reader_set(row, k):
    m = {x for x in row["marks"].split("|") if x}
    if k["study"] != "v69":
        return m                                  # brands outside the list are counted, and enter no measure here
    if row["other"] == "1" and not m:
        return {"OTHER"}
    return {NOBODY} if not m or m == {k["focal"]} else m


def universe(k, lists):
    u = list(lists[k["category"]])
    return [x for x in u if x != k["focal"]] + ["OTHER", NOBODY] if k["study"] == "v69" else u


def cells(human, prog, uni):
    """both, reader only, program only, neither"""
    a, b, c = len(human & prog), len(human - prog), len(prog - human)
    return [a, b, c, len(uni) - a - b - c]


# ------------------------------------------------------------------ measures
def measures(T, E=None):
    """T: (..., 4) weighted totals -> kappa, share the program left out, share it added."""
    a, b, c, d = np.moveaxis(np.asarray(T, float), -1, 0)
    n = a + b + c + d
    po, pe = (a + d) / n, ((a + b) * (a + c) + (c + d) * (b + d)) / n ** 2
    with np.errstate(all="ignore"):
        return {"kappa": np.where(pe < 1, (po - pe) / (1 - pe), 1.0), "missed": np.where(a + b > 0, b / (a + b), 0.0), "added": np.where(a + c > 0, c / (a + c), 0.0)}


def upper(x, n):
    return 1.0 if x == n else float(beta.ppf(.975, x + 1, n - x))


def compare(X, W, strata, draws=DRAWS, seed=SEED_BOOT):
    """X: answers x 4 cell counts. Intervals draw answers again within each stratum (study, model, level).
    A sample with few or no errors would get an interval that is too narrow, or has no width. So the bad end of each interval is
    at least as bad as the exact binomial bound on the share of answers with an error, times the errors in such an answer
    (one at least), over the mentions in an average answer."""
    X, W, strata = np.asarray(X, float), np.asarray(W, float), np.asarray(strata)
    XW, rng = X * W[:, None], np.random.default_rng(seed)
    est = measures(XW.sum(0))
    tot = np.zeros((draws, 4))
    for s in np.unique(strata):
        i = np.where(strata == s)[0]
        tot += rng.multinomial(len(i), np.full(len(i), 1 / len(i)), size=draws) @ XW[i]
    bs = measures(tot)
    same = int(((X[:, 1] + X[:, 2]) == 0).sum())
    n, mean = len(X), XW.sum(0) / W.sum()
    per = lambda e: upper(int((e > 0).sum()), n) * max(1.0, e.sum() / max(1, (e > 0).sum()))      # noqa: E731
    out = {k: {"est": float(est[k]), "lo": float(np.percentile(bs[k], 2.5)), "hi": float(np.percentile(bs[k], 97.5))} for k in est}
    out["missed"]["hi"] = min(1.0, max(out["missed"]["hi"], per(X[:, 1]) / (mean[0] + mean[1])))
    out["added"]["hi"] = min(1.0, max(out["added"]["hi"], per(X[:, 2]) / (mean[0] + mean[2])))
    e, m = per(X[:, 1] + X[:, 2]), (2 * mean[0] + mean[1] + mean[2]) / 2
    out["kappa"]["lo"] = min(out["kappa"]["lo"], float(measures([max(0.0, m - e / 2), e / 2, e / 2, mean.sum() - m - e / 2])["kappa"]))
    out.update(answers=n, identical=same, identical_lo=0.0 if same == 0 else float(beta.ppf(.025, same, n - same + 1)), identical_hi=upper(same, n),
               marks_reader=int((X[:, 0] + X[:, 1]).sum()), marks_program=int((X[:, 0] + X[:, 2]).sum()), reader_only=int(X[:, 1].sum()), program_only=int(X[:, 2].sum()))
    return out


def verdict(r):
    if r["kappa"]["hi"] < KAPPA_LOW or r["missed"]["lo"] > BAR or r["added"]["lo"] > BAR:
        return "NOT MET"
    if r["kappa"]["lo"] >= KAPPA_MET and all(r[k]["est"] <= BAR and r[k]["hi"] <= CEILING for k in ("missed", "added")):
        return "MET"
    return "BETWEEN"


# ------------------------------------------------------------------ where a name stands in the text
def fold(s):
    s = unicodedata.normalize("NFKD", s.translate({0x2018: "'", 0x2019: "'", 0x2010: "-", 0x2011: "-", 0x2012: "-", 0x2013: "-", 0xa0: " ", 0x202f: " "}))
    return "".join(c for c in s if not unicodedata.combining(c)).lower()


def in_text(name, text):
    """(how the list's own name stands in the answer, the words around it)"""
    if name in ("OTHER", NOBODY):
        return "", text[:90].replace("\n", " ")
    k = text.find(name)
    how = "as listed" if k >= 0 else ""
    if k < 0:
        m = re.search(r"(?<![a-z0-9])" + r"[ \-'.*_/&]{0,4}".join(map(re.escape, re.findall(r"[a-z0-9]+", fold(name)))) + r"(?![a-z0-9])", fold(text))
        if not m:
            return "not as a full name", ""
        how, k = "in another spelling", m.start()
    return how, text[max(0, k - 45):k + len(name) + 45].replace("\n", " ")


# ------------------------------------------------------------------ paragraphs for the four manuscripts
def paragraph(paper, res, result, change, uk=False, second=None, of=None):
    """second: (figures with the reader's slips put right, disagreements looked at, slips among them)"""
    pc = lambda v: f"{100 * v:.1f}"      # noqa: E731
    pct = "per cent" if uk else "percent"
    iv = lambda k: f"95% interval {pc(res[k]['lo'])} to {pc(res[k]['hi'])}"      # noqa: E731
    kap = f"{res['kappa']['est']:.2f} (95% interval {res['kappa']['lo']:.2f} to {res['kappa']['hi']:.2f})"
    what = {"M1": "the fifth wave and the service study", "M2": "the December wave of the newest models", "M3": "a companion study that used the same brand lists and the same matching program",
            "M4": "three studies that used the same brand lists, one of them the second study of this paper"}[paper]
    if result == "INCOMPLETE":
        return (f"A registered check in which the author was to read a sample of answers from {what} was started and not completed ({res['answers']} of {of} answers read). It gives no result. No person's coding supports the matching of brand names.")
    head = (f"In a separate registered check, the author read {res['answers']} answers from {what}. They were drawn at random within groups of answers, " + ("with harder answers drawn more often and weighted back. " if "v44" in PAPERS[paper] else "and weighted by the size of each group. ")
            + "The author marked every listed brand that each answer named" + (" or, where one name had been asked for, the first brand it offered. " if "v69" in PAPERS[paper] else ". ")
            + "The page did not show the names of the models or the program's codes, which were already public. "
            + ("The codes compared are those behind the figures of this paper, so the short names that an earlier check had found missing count as left out. " if CODES.get(paper) == "apostrophes" else
               "The codes compared include the names that an earlier check had found missing" + (" in the consumer categories. " if "v44" in PAPERS[paper] else ". ")))
    nums = (f"The marks and the codes agreed with a kappa of {kap}. The program had left out {pc(res['missed']['est'])} {pct} of the mentions that the author marked ({iv('missed')}) "
            f"and had counted {pc(res['added']['est'])} {pct} that the author did not mark ({iv('added')}). ")
    end = {"MET": f"The result met its registered bar, which asked for shares of at most 5 {pct} with intervals that end by 10. ",
           "BETWEEN": f"The registered bar asked for a kappa whose interval stays at 0.90 or above and for shares of at most 5 {pct} with intervals that end by 10. The result falls between that bar and the line for failure, so the sample does not settle how large the error is. The first reading cannot separate errors of the program from slips of the reader. ",
           "NOT MET": "The check failed its registered bar. The first reading cannot separate errors of the program from slips of the reader. The appendix lists every disagreement, and no result was recomputed from the sample. ",
           "UNSTEADY": f"On the answers that were shown twice, the author's own marks changed by {pc(change)} {pct}, above the registered limit of 10 {pct}. The check therefore supports no conclusion about the program. "}[result]
    if second and second[1]:
        r2, n, slips = second
        end += (f"The author then read the {n} {'disagreement' if n == 1 else 'disagreements'} again, mixed with cases of agreement and without being told which side had marked the brand. Of these, {slips} were put down to slips of the first reading. That step can only bring the two sides closer. "
                f"With those put right, the program had left out {pc(r2['missed']['est'])} {pct} and added {pc(r2['added']['est'])} {pct}. The registered result rests on the first reading. ")
    limit = "The author knew the hypotheses and the earlier results. One reader cannot show how far two people would agree, and no independent reader has coded the sample."
    if paper in ("M2", "M3"):
        limit += " The answers sampled are not those of every test reported here."
    return head + nums + end + limit


WHERE = {"M1": "Section 3.3, in place of \"No person coded a sample.\"; also change \"no person checked a sample of the matches\" in the introduction and \"No answer was coded by hand.\" in the measure section.",
         "M2": "Section 3, \"Known faults in the answers\", in place of \"No person has coded a sample of the answers.\"; also change \"was never checked by a person\" in the limitations.",
         "M3": "Section 3.5, last paragraph, in place of \"No person's coding was used to check any of this.\" The situations and the model's reading of recognition stay unchecked, and the text must go on saying so.",
         "M4": "\"Which brands count as named\", at the end of the first paragraph; keep \"No person checked the list of short names or the code\" in the note on AI models."}


def load_key():
    if not C.KEY.exists():
        sys.exit("REFUSED: the key isn't here; put it at data/key_v1_42.json or name it in AIAS_V142_KEY")
    if hashlib.sha256(C.KEY.read_bytes()).hexdigest() != C.KEY_HASH.read_text().split()[0]:
        sys.exit("REFUSED: this key isn't the one that was locked")
    K = json.loads(C.KEY.read_text(encoding="utf-8"))
    for p in (C.OFFLINE, C.LINKED):
        if hashlib.sha256(p.read_bytes()).hexdigest() != K["page_sha256"][p.name]:
            sys.exit(f"REFUSED: {p.name} differs from the page that the key was made with")
    return K


# ------------------------------------------------------------------ main
def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("marks"), ap.add_argument("--second"), ap.add_argument("--out", default=str(C.DATA / "results")), ap.add_argument("--draws", type=int, default=DRAWS)
    a = ap.parse_args(argv)
    lock_commit()
    K, html = load_key(), C.OFFLINE.read_text(encoding="utf-8")
    D = json.loads(re.search(r"^const D=(.*);$", html, re.M).group(1))
    text, items = {i["id"]: i for i in D["items"]}, K["items"]
    rows = check(read_marks(a.marks, "read", K["sum"]), {i: (K["lists"][k["category"]], 1 if k["study"] == "v69" else 99) for i, k in items.items()})
    out, seal = Path(a.out), hashlib.sha256(block_of(Path(a.marks).read_text(encoding="utf-8")).encode()).hexdigest()
    before = json.loads((out / "results.json").read_text(encoding="utf-8")) if (out / "results.json").exists() else None
    if before and before["marks_sha256"] != seal:
        sys.exit("REFUSED: a first result exists, and it comes from other marks")
    if a.second and not before:
        sys.exit("REFUSED: the first result comes before the second look")
    out.mkdir(parents=True, exist_ok=True)

    first = [i for i, k in items.items() if not k["repeat_of"]]
    got = [i for i in first if i in rows]
    H = {i: reader_set(rows[i], items[i]) for i in rows}
    P = {c: {i: norm(items[i]["codes"].get(c, items[i]["codes"]["registered"])) for i in items} for c in ("printed", "registered", "apostrophes")}
    U = {i: universe(items[i], K["lists"]) for i in items}
    stratum = lambda i: items[i]["stratum"]      # noqa: E731

    def run(ids, coding="printed", weighted=True, by=stratum):
        return compare([cells(H[i], P[coding][i], U[i]) for i in ids], [items[i]["weight"] if weighted else 1 for i in ids], [by(i) for i in ids], a.draws)

    # the reader against himself
    rep = [(i, k["repeat_of"]) for i, k in items.items() if k["repeat_of"] and i in rows and k["repeat_of"] in rows]
    both, diff = sum(len(H[x] & H[y]) for x, y in rep), sum(len(H[x] ^ H[y]) for x, y in rep)
    change = diff / (2 * both + diff) if both + diff else 0.0
    complete = len(got) >= C.MIN_SHARE * len(first) and all(sum(items[i]["study"] == s for i in got) >= C.MIN_STUDY * sum(items[i]["study"] == s for i in first) for s in STUDY) and len(rep) >= C.MIN_REPEATS
    steady = change <= STEADY
    decide = lambda r: "INCOMPLETE" if not complete else "UNSTEADY" if not steady else verdict(r)      # noqa: E731

    L = []
    say = lambda s="": (L.append(s), print(s))      # noqa: E731
    f = lambda r, k, pc=True: (f"{100 * r[k]['est']:.1f}% ({100 * r[k]['lo']:.1f} to {100 * r[k]['hi']:.1f})" if pc else f"{r[k]['est']:.3f} ({r[k]['lo']:.3f} to {r[k]['hi']:.3f})")      # noqa: E731

    def block(title, groups, floor=10, by=stratum):
        say(f"\n## {title}\n")
        say("| Group | Answers | Same marks | Reader's marks | Program left out | Program added | Kappa |")
        say("|---|---|---|---|---|---|---|")
        for g, ids in groups:
            if not ids:
                continue
            r = run(ids, by=by)
            if len(ids) >= floor:
                say(f"| {g} | {r['answers']} | {r['identical']} | {r['marks_reader']} | {f(r, 'missed')} | {f(r, 'added')} | {f(r, 'kappa', False)} |")
            else:
                say(f"| {g} | {r['answers']} | {r['identical']} | {r['marks_reader']} | {r['reader_only']} marks | {r['program_only']} marks | too few |")

    whole = run(got)
    res = {"kit": K["kit"], "sum": K["sum"], "marks_sha256": seal, "draws": a.draws, "answers_read": len(got), "of": len(first), "repeats": len(rep), "marks_changed_on_repeat": change, "result": decide(whole), "overall": whole}
    say(f"# Reading check: {res['result']}\n")
    if a.draws != DRAWS:
        say(f"**{a.draws} draws were used for the intervals, and {DRAWS} are registered: a trial, no result.**\n")
    say(f"{len(got)} of {len(first)} answers read, {len(rep)} of them twice. The reader's own marks changed by {100 * change:.1f}% on the repeats (limit 10%).")
    say(f"Of {len(got)} answers, {whole['identical']} have exactly the same marks ({100 * whole['identical'] / len(got):.0f}%, exact interval {100 * whole['identical_lo']:.0f} to {100 * whole['identical_hi']:.0f}).")
    say("Shares and kappa weigh each answer by how many it stands for. Intervals are 95%. They draw answers again within the strata (in the tables by type and category, within the group), and the bad end never beats an exact binomial bound.")
    block("Overall and by study", [("All", got)] + [(STUDY[s], [i for i in got if items[i]["study"] == s]) for s in STUDY])
    block("By model", [(m, [i for i in got if items[i]["model"] == m]) for m in sorted({k["model"] for k in items.values()})])
    block("By type of case (an answer can have several)", [(t, [i for i in got if t in items[i]["types"]]) for t in sorted({t for k in items.values() for t in k["types"]})], by=lambda i: "")
    block("By category", [(D["labels"][c], [i for i in got if items[i]["category"] == c]) for c in D["labels"]], by=lambda i: "")
    say("\n## Other readings of the same marks (no result attached)\n")
    say("| Version | Program left out | Program added | Kappa |")
    say("|---|---|---|---|")
    sure = [i for i in got if rows[i]["unsure"] != "1"]
    other = {"Every answer counts the same": run(got, weighted=False), "Without the answers marked not sure": run(sure) if sure else whole, "With only the apostrophes corrected (fifth wave)": run(got, "apostrophes"), "Against the codes first registered (fifth wave)": run(got, "registered")}
    for n, r in other.items():
        say(f"| {n} | {f(r, 'missed')} | {f(r, 'added')} | {f(r, 'kappa', False)} |")
    res["other_versions"] = other
    sec = sorted(float(rows[i]["seconds"]) for i in rows)
    say(f"\nTime: {sum(sec) / 60:.0f} minutes in all, {sec[len(sec) // 2]:.0f} seconds for the median answer. Marked not sure: {sum(r['unsure'] == '1' for r in rows.values())}.")

    # ---------------- disagreements and the second look
    dis = []
    for i in got:
        for b in sorted((H[i] ^ P["printed"][i]) | (H[i] ^ P["apostrophes"][i])):
            where = [c for c in ("printed", "apostrophes") if b in H[i] ^ P[c][i]]
            how, ctx = in_text(b, text[i]["t"])
            k = items[i]
            dis.append({"no": len(dis) + 1, "id": i, "study": k["study"], "call_id": k["call_id"], "model": k["model"], "category": D["labels"][k["category"]], "types": "; ".join(k["types"]), "brand": b,
                        "marked_by": "reader only" if b in H[i] else "program only", "codes": "M2 only" if where == ["apostrophes"] else "all but M2" if where == ["printed"] else "all", "name_in_text": how, "around": ctx, "not_sure": rows[i]["unsure"], "note": rows[i]["note"], "second_look": "", "label": ""})
    # a one-name answer gives two lines for one disagreement and gets one question, with both sides' answers in alphabetical order
    rng, Q = random.Random(C.SEED_SECOND), {}
    for d in dis:
        i = d["id"]
        if d["study"] == "v69":
            Q[(i, "")] = {"pick": sorted(H[i] | P["printed"][i])}
        else:
            Q[(i, d["brand"])] = {"ask": d["brand"]}
    # and questions on which both sides agreed, so that a question doesn't give away a disagreement. They enter no figure
    ctrl = {}
    if Q:
        short = [i for i in got if items[i]["study"] != "v69" and len(text[i]["t"].split()) <= 300]
        for true in (True, False):
            pool = [(i, b) for i in short for b in U[i] if (i, b) not in Q and (b in H[i]) == (b in P["printed"][i]) == true]
            for i, b in rng.sample(pool, min(C.CONTROLS // 2, len(pool))):
                ctrl[(i, b)] = {"ask": b, "agreed": "yes" if true else "no"}
        if any(items[i]["study"] == "v69" for i, _ in Q):
            pool = [i for i in got if items[i]["study"] == "v69" and (i, "") not in Q]
            for i in rng.sample(pool, min(C.CONTROLS_ONE, len(pool))):
                b = min(P["printed"][i])
                ctrl[(i, "")] = {"pick": sorted([b, rng.choice([x for x in U[i] if x not in (b, NOBODY)])]), "agreed": b}
    both_q = {**Q, **ctrl}
    sid = {q: f"S{n:03d}" for n, q in enumerate(rng.sample(sorted(both_q), len(both_q)), 1)}
    data = {"kit": K["kit"], "mode": "second", "lists": K["lists"], "labels": D["labels"],
            "items": [{"id": s, "r": 1, "c": text[i]["c"], "one": text[i]["one"], "q": text[i]["q"], "t": text[i]["t"], **{k: v for k, v in both_q[(i, b)].items() if k != "agreed"}} for (i, b), s in sorted(sid.items(), key=lambda x: x[1])]}
    data["sum"] = hashlib.sha256(json.dumps(data, ensure_ascii=False).encode()).hexdigest()[:12]
    if Q:
        (out / "second_look.html").write_text(page(data, False), encoding="utf-8")
        (out / "second_look_page.html").write_text(page(data, True), encoding="utf-8")
    fixed = lambda c: {i: H[i] ^ {d["brand"] for d in dis if d["id"] == i and d["label"] == "reader's slip" and d["brand"] in H[i] ^ P[c][i]} for i in got}      # noqa: E731
    if a.second:
        S = check(read_marks(a.second, "second", data["sum"]), {s: (["unclear"] + (both_q[q]["pick"] + ["neither"] if "pick" in both_q[q] else ["yes", "no"]), 1) for q, s in sid.items()})
        if len(S) != len(sid) or not all(r["marks"] for r in S.values()):
            sys.exit(f"REFUSED: {len(sid) - sum(bool(r['marks']) for r in S.values())} questions of the second look have no answer")
        for d in dis:
            one = d["study"] == "v69"
            m = d["second_look"] = S[sid[(d["id"], "" if one else d["brand"])]]["marks"]
            d["label"] = "the rules don't settle it" if m == "unclear" else "reader's slip" if (m in P["printed"][d["id"]] if one else (m == "yes") == (d["marked_by"] == "program only")) else "program error"
        # slips are put right in the reader's marks, everything else stays
        H2 = {c: fixed(c) for c in ("printed", "apostrophes")}
        r2 = compare([cells(H2["printed"][i], P["printed"][i], U[i]) for i in got], [items[i]["weight"] for i in got], [stratum(i) for i in got], a.draws)
        res["after_second_look"] = r2
        res["agreed_cases"] = {"asked": len(ctrl), "answered_against_both": [[*q, S[sid[q]]["marks"]] for q, v in ctrl.items() if S[sid[q]]["marks"] != v["agreed"]]}
        n = defaultdict(int)
        for q in {(d["id"], "" if d["study"] == "v69" else d["brand"]): d["label"] for d in dis if d["codes"] != "M2 only"}.values():
            n[q] += 1
        res["labels"] = dict(n)
    say(f"\n## Disagreements: {sum(d['codes'] != 'M2 only' for d in dis)}\n")
    if any(d["codes"] == "M2 only" for d in dis):
        say(f"The list has {sum(d['codes'] == 'M2 only' for d in dis)} more that exist only for the codes that M2 prints. A one-name answer has two lines.\n")
    if a.second:
        say("Labels after the second look: " + ", ".join(f"{k} {v}" for k, v in sorted(res["labels"].items())) + ".")
        say(f"With the reader's slips put right, the program left out {f(r2, 'missed')} and added {f(r2, 'added')}; kappa {f(r2, 'kappa', False)}. The result above stays the one from the first pass.")
        say(f"Of {len(ctrl)} questions on which both sides had agreed, {len(res['agreed_cases']['answered_against_both'])} were answered against both. They change no figure.\n")
    elif dis:
        say(f"Open `second_look.html` (or publish `second_look_page.html`) for the {len(sid)} questions of the second look, {len(ctrl)} of them on cases of agreement. It doesn't say who marked what.\n")
    say("| No. | Category | Brand | Marked by | Codes | The list's name in the text | Label |")
    say("|---|---|---|---|---|---|---|")
    for d in dis:
        say(f"| {d['no']} | {d['category']} | {d['brand']} | {d['marked_by']} | {d['codes']} | {d['name_in_text'] or 'one-name answer'} | {d['label']} |")
    if dis:
        with open(out / "disagreements.csv", "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(dis[0]))
            w.writeheader()
            w.writerows(dis)

    # ---------------- the manuscripts
    T = ["# Text for the four manuscripts", "", "Each paper's result comes from the studies it rests on, by the same rule. The sentence that says the check was registered is true only if the tag came before the reading. The marks behind these figures come from one reader, the author.", ""]
    res["papers"] = {}
    for p, ss in PAPERS.items():
        c = CODES.get(p, "printed")
        r = run([i for i in got if items[i]["study"] in ss], c)
        v = decide(r)
        two = None
        if a.second:
            mine = [i for i in got if items[i]["study"] in ss]
            n2 = {(d["id"], d["brand"] if d["study"] != "v69" else ""): d["label"] for d in dis if d["study"] in ss and d["brand"] in H[d["id"]] ^ P[c][d["id"]]}
            two = (compare([cells(H2[c][i], P[c][i], U[i]) for i in mine], [items[i]["weight"] for i in mine], [stratum(i) for i in mine], a.draws), len(n2), sum(x == "reader's slip" for x in n2.values()))
        res["papers"][p] = {"result": v, "studies": ss, "codes": c, **r}
        T += [f"## {p}: {v}", "", f"*Where it goes:* {WHERE[p]}", "", paragraph(p, r, v, change, uk=p == "M4", second=two, of=sum(items[i]["study"] in ss for i in first)), ""]
    (out / "manuscript_text.md").write_text("\n".join(T), encoding="utf-8")
    say("\n## By manuscript\n")
    for p, r in res["papers"].items():
        say(f"- {p} ({', '.join(STUDY[s] for s in r['studies'])}): {r['result']}; left out {f(r, 'missed')}, added {f(r, 'added')}, kappa {f(r, 'kappa', False)}")
    (out / "report.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    (out / "results.json").write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
    return res


if __name__ == "__main__":
    main()
