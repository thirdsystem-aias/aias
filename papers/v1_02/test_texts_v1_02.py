#!/usr/bin/env python3
"""test_texts_v1_02.py -- the paper, the report and the site entry for every ending, on made-up answers. No model is called.
Usage: test_texts_v1_02.py KIT [--many N] [--pdf DIR]     KIT: a checkout with the program's report layout. N random made-up AIs beside the named ones (30). --pdf: builds the report of every one in DIR.
VOICE_CHECK: the path of the program's voice check, if there is one."""
import contextlib
import io
import os
import random
import re
import sys
import tempfile
import unittest.mock as mock
from pathlib import Path

os.environ["TS_KIT"] = str(Path(sys.argv[1]).resolve())
import made_up_texts_v1_02 as Q  # noqa: E402
import texts_kit as T  # noqa: E402
import texts_v1_02 as X  # noqa: E402

S, K = X.S, X.K
flat = lambda t: re.sub(r"\s+", " ", t.replace("**", "").replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"'))      # noqa: E731
quotes = lambda s: flat(s).replace('"', "'")      # noqa: E731
reg = flat(X.REG)
faults, n, seen = [], 0, set()
COI = ("I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some may be in this study. My employer had no role in this research.")


def check(ok, what):
    global n
    n += 1
    if not ok:
        faults.append(what)


def one(name, d):
    r = X.Result(d)
    seen.add(r.key), seen.update(k for k in ("small", "reversed", "region") if getattr(r, k))
    try:
        t, bad = T.look(X, r)
    except (SystemExit, AssertionError) as e:
        return check(False, f"{name}: {e!r}")
    check(not bad, f"{name}: {bad[:4]}")
    has = lambda s, where=("paper", "report", "site"): all(quotes(s) in quotes(t[w]) for w in where)      # noqa: E731
    check(has(r.registered), f"{name}: the registered sentence")
    check(has(S.LIMIT, ("report", "site")) and has(X.P_LIMIT, ("paper",)), f"{name}: the closing passage")
    check(COI in t["paper"] and "consumer-electronics company" in t["report"] and "consumer-electronics company" in t["site"], f"{name}: the conflict statement")
    check(all("MADE-UP" in x and "DRAFT" in x for x in t.values()), f"{name}: isn't marked as made up")
    check("in batch" in t["report"] and "batch services" in t["paper"] and "did not test whether answers in batch are like live ones" in t["paper"], f"{name}: Gemini in batch isn't stated")
    check(has(" ".join(X.advice(r)), ("site",)) and all(has(x, ("report",)) for x in X.advice(r)), f"{name}: the registered advice")
    check(not any(re.search(p, x, re.I) for x in t.values() for p in (r"because (people|they) know", r"fame is the (cause|reason)(?<!doesn't show that fame is the cause)", r"(lose|cost)s? (you |them )?(sales|customers)", r"punish")), f"{name}: a reason or a sale is claimed")
    first = t["report"].index("What to do on Monday")
    check(first < t["report"].index(quotes(flat(T.fill(X.line(r), r))).replace("'", "'")[:30]) and t["site"].index("For your brand.") < t["site"].index("In short"), f"{name}: the advice isn't first")
    body = [T.fill(x, r) for x in X.todo(r)] + [T.fill(X.SO_WHAT[X.kind_of(r)], r)]
    check(all(len(s.split()) <= 20 for x in body for s in re.split(r"(?<=[.?!]) ", x)), f"{name}: a long sentence in the advice: {max((len(s.split()), s) for x in body for s in re.split(r'(?<=[.?!]) ', x))}")
    check(all("GPT-6.3 Astra" in x for x in t.values()) and not re.search(r"(?<!OpenAI's )(?<!the )(newest|latest)|current (AI )?models|today's models|newest models", " ".join(t.values())), f"{name}: which model is the newest")
    check(not re.search(r"before (any|the first) answer(?! to)", t["report"].split("## Disclosures")[1] + t["site"]), f"{name}: says that the words were written before any answer")
    if r.key in X.STOPS:
        check("No result" in t["site"] and "stays open" in t["report"] and "stays open" in t["paper"] and "figs/" not in t["paper"], f"{name}: a stop has no result and no chart")
        check(not re.search(r"competitor came up in \d", " ".join(t.values())), f"{name}: a stop gives a figure")
        check("were written down" not in t["paper"] and "We left out mentions" not in t["report"], f"{name}: tells a step that never came")
        if r.early:
            check("We set out to ask" in t["report"] and "294 questions to" not in t["report"], f"{name}: says that all was asked")
        return
    check("By luck alone" in t["report"] and "Chance alone also leaves two groups" in t["paper"] and (r.key == "list" or "By luck alone" in " ".join(X.site(r)["figure"](lambda s: s)["note"].split())), f"{name}: what chance alone gives")
    labels, off = r.others()
    check(labels == [(r.v["label"], r.v["why"])] * 2 and max(off or [0]) <= 1e-3 and "Both gave the same label" in t["paper"], f"{name}: the other scorers: {labels}, {max(off or [0])}")
    check(has(S.NOTE), f"{name}: the note on what a less known brand is")
    out = quotes((Path(d) / "outcome_v1_02.md").read_text(encoding="utf-8"))      # what the scorer adds, the texts add
    for s in (S.SMALL, S.REVERSED, S.REGION):
        check(all((quotes(s) in out) == (quotes(s) in quotes(x)) for w, x in t.items() if w != "report" or s != S.SMALL) and (quotes(s) in out) <= (quotes(s) in quotes(t["report"])), f"{name}: {s}")
    body = t["report"].split("## The numbers")[1]
    check(body.index("The gap.") < body.index("The result: "), f"{name}: the figure doesn't come first")
    check(f"The result: {r.v['label']}." in t["report"], f"{name}: the label in the report")
    shown = X.VERDICT.get(r.key, ("", "Undetermined"))[1]
    check(f"**{shown}.**" in (T.site_page(X, T.site(X, r))), f"{name}: the label on the site")
    if r.key == "somewhere":
        for w in (*r.apart[0], *r.apart[1]):
            check(w in t["report"] and w in t["paper"] and w in t["site"], f"{name}: {w} isn't named")
    if r.key == "list":
        check("don't use the gap" in t["report"].lower() and "should not be used" in t["paper"], f"{name}: the gap is put forward")
        lab = r.locked[0].lower()
        check(lab in t["paper"], f"{name}: the label by the locked list")
    if r.reversed:
        check("could still be" not in t["report"].split("## The numbers")[0] and "smaller one is still possible" not in t["report"], f"{name}: room for a gap that is ruled out")
    if r.key == "falsified" and not r.reversed:
        check("A smaller" in t["report"].split("## The numbers")[0], f"{name}: page 1 hides that a smaller gap is possible")


many = int(sys.argv[sys.argv.index("--many") + 1]) if "--many" in sys.argv else 30
pdf = Path(sys.argv[sys.argv.index("--pdf") + 1]) if "--pdf" in sys.argv else None


def build(name, d):
    """The report's pages, if a folder is given for them."""
    if pdf:
        out = io.StringIO()
        with mock.patch.object(sys, "argv", ["x", "--data", str(d), "--out", str(pdf / name), "--layout", os.environ["TS_KIT"], "--no-paper-pdf"]), contextlib.redirect_stdout(out):
            try:
                T.run(X)
            except BaseException as e:      # noqa: BLE001
                print(repr(e))
        check("report: 3 pages" in out.getvalue(), f"{name}: the report doesn't have 3 pages: {out.getvalue()[-200:]}")
        check("pre-flight PASS" in out.getvalue(), f"{name}: {out.getvalue()[-300:]}")


for k, s in {**S.TEXT, "small": S.SMALL, "reversed": S.REVERSED, "region": S.REGION, "note": S.NOTE, "limit": S.LIMIT}.items():
    check(flat(s) in reg, f"the registration doesn't have: {k}")
check(COI in reg and set(X.WHY.values()) | {"confirmed", "falsified"} == set(X.LINE) - {"falsified_other"} == set(X.FOUND) - {"falsified_other"}, "an ending without a title line")
check(len({(r["kind"], r["company"]) for r in X.B.read("rivals_v1_02.csv")}) == 557 and "557 companies" in reg, "the number of companies")
check(sum(b["sort"] == "famous" for b in X.B.brands()) == 25 and len(X.B.brands()) == 49, "the brands")

with tempfile.TemporaryDirectory() as tmp:
    for name, (want, more, kw, skip, tokens) in Q.WORLDS.items():
        d = Q.make(Path(tmp) / name, Q.person(**kw), skip, tokens)
        r = X.Result(d)
        check(r.key == want and all(getattr(r, a) == b for a, b in more.items()), f"{name}: ended as {r.ending}")
        one(name, d)
        build(name, d)
    g = random.Random(102)
    for i in range(many):
        kw = dict(less=g.choice((g.uniform(0, 1), g.uniform(0, .3))), famous=g.choice((g.uniform(0, 1), g.uniform(0, .3))), by_kind=g.choice((0, g.uniform(0, .4))), by_model={Q.GEM: g.choice((0, g.uniform(-.4, .4)))}, by_half={True: g.choice((0, g.uniform(-.4, .4)))},
                  leader=g.choice((0, 0, g.uniform(0, .8))), new=g.choice((0, 0, g.uniform(0, .5))), aside=g.choice((0, .1)), brand=g.choice((0, .6)), seed=i, spread=g.choice((2, 8, 20)))
        d = Path(tmp) / f"r{i}"
        Q.make(d, Q.person(**kw), (lambda q, m, i=i: random.Random(f"{q['probe_id']}{m}{i}").random() < .06) if i % 4 == 0 else None, seed=1000 + i)
        one(f"random {i}", d)
        build(f"r{i}", d)

check(seen >= set(X.LINE) - {"falsified_other"} | {"small", "reversed", "region"}, f"not seen: {set(X.LINE) - seen}")
for why in T.NOT_RUN_WHY:
    x = T.not_run(X, why, "December 28, 2026")
    check("{" not in x and "This study wasn't run" in x, why)
# every figure that the template of the paper takes from the registration is in the registration
tpl = flat((X.HERE / "v1_02_paper_template.md").read_text(encoding="utf-8"))
for s in ("8.2%", "177 questions", "86%", "5.9", "4.8", "3.5", "4.3", "10 of the 24", "557 companies", "in 66% to 94%", "41% to 74%", "1.6%", "about 21 points", "1,000 worlds", "2020 and 2024"):
    check(s in reg and (s in tpl or s in ("1,000 worlds", "557 companies")), f"the paper and the registration on {s}")
log = flat((X.K.PREREG.parent / "DEVIATIONS.md").read_text(encoding="utf-8"))
check("GPT-6.3 Astra on December 11, 2026" in log, "the log on the newer models")
r0, off0 = type("R", (), {})(), None      # a small difference between the scorers, and another label, in words that fit
for lab, off, want in (([("CONFIRMED", "")] * 2, [0, 2e-4], "2 figures compared, 1 differs, by 0.0002 at most"), ([("CONFIRMED", "")] * 2, [0, 2e-5, 3e-5], "3 figures compared, 2 differ, by less than 0.0001"), ([("CONFIRMED", ""), ("UNDETERMINED", "leaders")], [], 'the second gave the label "undetermined, leaders"'), ([("CONFIRMED", "")] * 2, [0, 0], "the same to six decimals")):
    r0.v, r0.others = {"label": "CONFIRMED", "why": ""}, lambda lab=lab, off=off: (lab, off)
    check(want in X.scorers(r0), f"the other scorers: {want}: {X.scorers(r0)}")
check(X.WINDOW in reg and "never pass $36" in reg and X.CAP == "$36", "the last day and the limit")
check([T.pct(x, 0, .15) for x in (.1499, .1501, .15, -.004, 0)] == ["14.99", "15.01", "15", "\u22120.4", "0"], "rounding at a bar")
print(f"{len(Q.WORLDS)} named and {many} random made-up results, {n} checks, {len(faults)} faults")
print("\n".join(faults[:40]))
sys.exit(bool(faults))
