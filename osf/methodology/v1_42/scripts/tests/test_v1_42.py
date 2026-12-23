#!/usr/bin/env python3
"""test_v1_42.py -- made-up readers through the scorer, and checks of the tool and the key. No real reading is used.
Needs the key (AIAS_V142_KEY). The lock check is replaced by a stand-in, so nothing here touches the network."""
import csv, io, json, random, re, sys, tempfile, zlib
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import config_v1_42 as C      # noqa: E402
import lock_v1_42 as LK      # noqa: E402
import score_v1_42 as S      # noqa: E402

REAL_LOCK, S.lock_commit = S.lock_commit, lambda: "test"

K = S.load_key()
HTML, LINKED = C.OFFLINE.read_text(encoding="utf-8"), C.LINKED.read_text(encoding="utf-8")
D = json.loads(re.search(r"^const D=(.*);$", HTML, re.M).group(1))
TMP = Path(tempfile.mkdtemp())


def write(path, marks, unsure=(), total=None, mode="read", ids=None):
    cols = "kit,sum,mode,coder,screen,id,marks,other,none,unsure,note,seconds,changes,saved_at".split(",")
    f = io.StringIO()
    if True:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(cols)
        for n, (i, m) in enumerate(marks.items(), 1):
            w.writerow([K["kit"], total or K["sum"], mode, "T", n, i, "|".join(sorted(x for x in m if mode == "second" or x not in ("OTHER", S.NOBODY))), int(mode == "read" and "OTHER" in m), int(mode == "read" and (S.NOBODY in m or not m)), int(i in unsure), "", 20, 1, ""])
    t = f.getvalue().strip()
    path.write_text("\ufeff" + t + f"\n#end,{len(marks)},{zlib.crc32(t.encode()):08x}\n", encoding="utf-8")
    return path


truth = {i: S.norm(K["items"][i]["codes"]["printed"]) for i in K["items"]}
quiet = lambda *a: S.main([str(x) for x in a] + ["--draws", "1000"])      # noqa: E731
import contextlib, io      # noqa: E402


def run(*a):
    with contextlib.redirect_stdout(io.StringIO()):
        return quiet(*a)


def main():
    # the tool gives nothing away
    pub = json.dumps(D)
    for word in ("v44", "v45", "v69", "v70", "claude-", "gpt-6", "gemini-4", "|S0|", "call_id", "Samsung", "Harman"):
        assert word.lower() not in pub.lower(), word
    assert all(set(i) == {"id", "r", "c", "one", "q", "t"} for i in D["items"])
    assert not re.search(r"samsung|harman|cheil", HTML, re.I) and not re.search(r"(src|href)=[\"']|fetch\(|XMLHttp|@import|url\(|alert\(|confirm\(|prompt\(", HTML + LINKED)
    assert len(D["items"]) == 120 and sum(not k["repeat_of"] for k in K["items"].values()) == 111
    assert {k["study"] for k in K["items"].values()} == {"v44", "v45", "v69", "v70"} and not any("v19" in k["category"] for k in K["items"].values())
    for k in K["items"].values():
        assert set(x for x in k["codes"]["printed"] if x not in ("OTHER", "SAME", "NONE")) <= set(K["lists"][k["category"]])
    # the page for a link: no wrapper tags, its own title and style first, the same answers
    assert LINKED.startswith("<title>") and not re.search(r"<!doctype|<html|<head>|<body|</body|</html", LINKED, re.I)
    E = json.loads(re.search(r"^const D=(.*);$", LINKED, re.M).group(1))
    assert E.pop("page") == 1 and E == D
    # the minimum for each category of the fifth wave
    n5 = [k["category"] for k in K["items"].values() if k["study"] == "v45" and not k["repeat_of"]]
    assert n5.count("v21") == 8 and all(n5.count(c) == 5 for c in ("v20", "v22", "v23"))
    # the kit holds no codes, no local path and no working name
    assert not LK.stray_key() and C.STUDY not in C.KEY.parents
    for p in LK.files() + [C.STUDY / "DEVIATIONS.md"]:
        assert not re.search("/" + r"Users/|\bW\d{3}\b|_runner" + "_tmp", p.read_text(encoding="utf-8")), p.name
    # no two repeats in a row
    seq = [bool(K["items"][i["id"]]["repeat_of"]) for i in D["items"]]
    assert sum(seq) == 9 and not any(x and y for x, y in zip(seq, seq[1:]))
    # weights add up to the frame
    for s in S.STUDY:
        w = sum(k["weight"] for k in K["items"].values() if k["study"] == s and not k["repeat_of"])
        assert abs(w - sum(c["answers_in_frame"] for c in K["strata"] if c["study"] == s)) < 1e-6, s
    # a reader who marks what the program marked
    r = run(write(TMP / "same.csv", truth), "--out", TMP / "a")
    assert r["result"] == "MET" and r["overall"]["kappa"]["est"] == 1 and r["overall"]["identical"] == 111 and all(x.endswith("M2 only") for x in [",".join(v for k, v in d.items() if k == "codes") for d in csv.DictReader(open(TMP / "a/disagreements.csv", encoding="utf-8"))])
    # one brand taken from every tenth mark: the program "added" them
    rng = random.Random(1)
    few = {i: set(m) for i, m in truth.items()}
    gone = 0
    for i, m in few.items():
        if K["items"][i]["study"] != "v69":
            for b in sorted(m):
                if rng.random() < 0.25:
                    m.discard(b)
                    gone += not K["items"][i]["repeat_of"]
    for i, k in K["items"].items():
        if k["repeat_of"]:
            few[i] = few[k["repeat_of"]]
    r = run(write(TMP / "few.csv", few), "--out", TMP / "b")
    assert r["result"] == "NOT MET" and r["overall"]["program_only"] == gone and r["overall"]["missed"]["est"] == 0
    # no error in 21 answers of 6 mentions: the bound is the exact one, 1 - 0.025^(1/21) of the answers with one error each
    z = S.compare([[6, 0, 0, 18]] * 21, [1] * 21, ["a"] * 21, 200)
    assert abs(z["missed"]["hi"] - (1 - .025 ** (1 / 21)) / 6) < 1e-9 and z["missed"]["lo"] == 0 and .9 < z["kappa"]["lo"] < 1
    # hand calculation of kappa and shares on a small table
    m = S.measures(np.array([40, 5, 3, 52]))
    po, pe = .92, (45 * 43 + 55 * 57) / 1e4
    assert abs(m["kappa"] - (po - pe) / (1 - pe)) < 1e-12 and abs(m["missed"] - 5 / 45) < 1e-12 and abs(m["added"] - 3 / 43) < 1e-12
    # unsteady reader, incomplete file, wrong file
    wob = {i: set(m) for i, m in truth.items()}
    for i, k in K["items"].items():
        if k["repeat_of"]:
            wob[i] = set(K["lists"][k["category"]][:6]) if k["study"] != "v69" else {"OTHER"} ^ truth[i] or {S.NOBODY}
    assert run(write(TMP / "wob.csv", wob), "--out", TMP / "c")["result"] == "UNSTEADY"
    assert run(write(TMP / "half.csv", dict(list(truth.items())[:60])), "--out", TMP / "d")["result"] == "INCOMPLETE"
    for bad in (write(TMP / "bad.csv", truth, total="0" * 12),):
        try:
            run(bad, "--out", TMP / "e")
            raise AssertionError("a file of another kit was accepted")
        except SystemExit:
            pass
    # a pasted text counts like the file, and a cut or changed one is refused
    whole = (TMP / "few.csv").read_text(encoding="utf-8")
    good = S.read_marks(TMP / "few.csv", "read", K["sum"])
    (TMP / "p.txt").write_text("Here you go!\n\n```\n" + whole.replace("\ufeff", "").replace("\n", "  \r\n") + "```\nthanks", encoding="utf-8")
    assert S.read_marks(TMP / "p.txt", "read", K["sum"]) == good
    L = whole.strip().split("\n")
    for cut in ("\n".join(L[:70]), "\n".join(L[:-1]), "\n".join(L[:50] + L[51:]), whole.replace("|", "/", 1), "nothing here"):
        (TMP / "cut.txt").write_text(cut, encoding="utf-8")
        try:
            S.read_marks(TMP / "cut.txt", "read", K["sum"])
            raise AssertionError("a cut text was accepted")
        except SystemExit:
            pass
    # marks that the page can't make, two sets in one text, odd line breaks in a note
    refuse = []
    for name, m in (("id", {**truth, "ZZZ": set()}), ("brand", {**truth, next(iter(truth)): {"Nobody's Brand"}})):
        refuse.append([write(TMP / f"no_{name}.csv", m), "--out", TMP / "n"])
    (TMP / "twice.txt").write_text(whole + "\n" + whole, encoding="utf-8")
    refuse += [[TMP / "twice.txt", "--out", TMP / "n"], [TMP / "few.csv", "--out", TMP / "a"], [TMP / "few.csv", "--second", TMP / "few.csv", "--out", TMP / "n2"]]          # /a holds the result of other marks
    for r_ in refuse:
        try:
            run(*r_)
            raise AssertionError(f"accepted: {r_}")
        except SystemExit:
            pass
    body = "kit,sum,mode,coder,screen,id,marks,other,none,unsure,note,seconds,changes,saved_at\nv1.42," + K["sum"] + ",read,T,1,X,,0,1,0,a\u2028b\x0bc,1,1,"
    (TMP / "odd.txt").write_text(body + f"\n#end,1,{zlib.crc32(body.encode()):08x}\n", encoding="utf-8")
    assert S.read_marks(TMP / "odd.txt", "read", K["sum"])["X"]["note"] == "a\u2028b\x0bc"
    # M2 is judged on the codes that it prints: seven known misses count, even for a reader who agrees with the corrected codes
    r = run(TMP / "same.csv", "--out", TMP / "a")
    assert r["papers"]["M2"]["codes"] == "apostrophes" and r["papers"]["M2"]["reader_only"] == 7 and r["papers"]["M3"]["reader_only"] == 0 and r["papers"]["M2"]["result"] == "BETWEEN"
    # second look: three planted disagreements, one of each label, and one in a one-name answer
    pr = [i for i in truth if K["items"][i]["study"] == "v44" and len(truth[i]) > 2 and not K["items"][i]["repeat_of"] and i not in {k["repeat_of"] for k in K["items"].values()}]
    on = next(i for i in truth if K["items"][i]["study"] == "v69" and truth[i] <= set(K["lists"][K["items"][i]["category"]]) and not K["items"][i]["repeat_of"] and i not in {k["repeat_of"] for k in K["items"].values()})
    mk = {i: set(m) for i, m in truth.items()}
    slip, extra, open_ = sorted(truth[pr[0]])[0], next(b for b in K["lists"][K["items"][pr[1]]["category"]] if b not in truth[pr[1]]), sorted(truth[pr[2]])[0]
    mk[pr[0]].discard(slip), mk[pr[1]].add(extra), mk[pr[2]].discard(open_)
    mk[on] = {"OTHER"}
    f = write(TMP / "sec.csv", mk)
    r = run(f, "--out", TMP / "f")
    seven = 7
    assert r["overall"]["program_only"] == 3 and r["overall"]["reader_only"] == 2, r["overall"]
    page = (TMP / "f/second_look.html").read_text(encoding="utf-8")
    Q = json.loads(re.search(r"^const D=(.*);$", page, re.M).group(1))
    ctl = C.CONTROLS + C.CONTROLS_ONE
    assert len(Q["items"]) == 4 + seven + ctl and "reader only" not in page and "program only" not in page
    ans = {}
    for q in Q["items"]:
        src = next(i["id"] for i in D["items"] if i["t"] == q["t"] and i["q"] == q["q"])
        if "pick" in q:
            ans[q["id"]] = {"neither"} if src == on else {next(b for b in q["pick"] if b in truth[src])}
        else:
            ans[q["id"]] = {"unclear"} if (src, q["ask"]) == (pr[2], open_) else {"yes" if q["ask"] in truth[src] or (src, q["ask"]) == (pr[1], extra) else "no"}
    r = run(f, "--second", write(TMP / "ans.csv", ans, total=Q["sum"], mode="second"), "--out", TMP / "f")
    assert r["labels"] == {"reader's slip": 1, "program error": 2, "the rules don't settle it": 1}, r["labels"]
    assert r["agreed_cases"] == {"asked": ctl, "answered_against_both": []} and r["after_second_look"]["program_only"] == 2, (r["agreed_cases"], r["after_second_look"]["program_only"])
    # saying "yes" to everything puts right only what the program had marked and the reader hadn't
    ans = {q["id"]: {"yes"} if "ask" in q else {"unclear"} for q in Q["items"]}
    r2 = run(f, "--second", write(TMP / "yes.csv", ans, total=Q["sum"], mode="second"), "--out", TMP / "f")
    assert r2["labels"] == {"reader's slip": 2, "program error": 1, "the rules don't settle it": 1} and len(r2["agreed_cases"]["answered_against_both"]) == C.CONTROLS // 2 + C.CONTROLS_ONE
    # a reader who sees no brand where the program sees one also gets a question
    mk = {i: set(m) for i, m in truth.items()}
    mk[on] = {S.NOBODY}
    run(write(TMP / "nob.csv", mk), "--out", TMP / "g")
    Q2 = json.loads(re.search(r"^const D=(.*);$", (TMP / "g/second_look.html").read_text(encoding="utf-8"), re.M).group(1))
    assert any(S.NOBODY in q.get("pick", []) for q in Q2["items"])
    # the four paragraphs exist for every outcome
    ex = r["overall"]
    texts = [f"## {p}, {v}\n\n" + S.paragraph(p, r["papers"][p], v, 0.12, uk=p == "M4", second=(r["papers"][p], 5, 2) if v == "NOT MET" else None) for p in S.PAPERS for v in ("MET", "BETWEEN", "NOT MET", "UNSTEADY")]
    texts = [x + ("" if ", UNSTEADY" not in x[:20] else "\n\n## " + x[3:5] + ", INCOMPLETE\n\n" + S.paragraph(x[3:5], {**r["papers"][x[3:5]], "answers": 12}, "INCOMPLETE", 0, of=r["papers"][x[3:5]]["answers"])) for x in texts]
    out = C.PREREG / "manuscript_text_every_outcome_v1_42.md"
    now = out.read_text(encoding="utf-8") if out.exists() else ""
    out.write_text(
        "# Methods text for M1 to M4, under each outcome\n\n**The numbers below are made up.** They come from a test reader who copied the program's codes with four answers changed, so they don't fit the outcomes they stand under. The sentence on the second reading is shown under one outcome and is added under all once that reading exists. The scorer writes the real text to `data/results/manuscript_text.md`.\n\n"
        + "\n\n".join(f"### Where it goes in {p}\n\n{S.WHERE[p]}\n\n" + "\n\n".join(t for t in texts if t.startswith(f"## {p},")).replace("## ", "#### ") for p in S.PAPERS) + "\n", encoding="utf-8")
    assert ex["answers"] == 111
    if "--write" not in sys.argv:
        assert out.read_text(encoding="utf-8") == now, "the manuscript text changed: run with --write before the manifest"
    print("all checks passed;", TMP)


if __name__ == "__main__":
    main()
