#!/usr/bin/env python3
"""test_texts_v1_56.py -- the paper, the report and the site entry for every ending, on made-up verdicts. No model is called.
Usage: test_texts_v1_56.py KIT [--many N] [--pdf DIR]     KIT: a checkout with the program's report layout. N random made-up worlds beside the named ones (30). --pdf: builds the report of every one in DIR.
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
import made_up_texts_v1_56 as Q  # noqa: E402
import texts_kit as T  # noqa: E402
import texts_v1_56 as X  # noqa: E402

S, K = X.S, X.K
flat = lambda t: re.sub(r"\s+", " ", t.replace("**", "").replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"'))      # noqa: E731
quotes = lambda s: flat(s).replace('"', "'")      # noqa: E731
reg = flat(X.REG)
faults, n, seen = [], 0, set()
COI = re.search(r"Conflict of interest\. (I work for .+? no role in this research\.)", reg)[1]      # the registered words


def check(ok, what):
    global n
    n += 1
    if not ok:
        faults.append(what)


def one(name, d):
    r = X.Result(d)
    seen.add(r.key), seen.update({f"back {r.back}", f"sure {r.sure}"} if r.s else ())
    try:
        t, bad = T.look(X, r)
    except (SystemExit, AssertionError, KeyError, TypeError) as e:
        return check(False, f"{name}: {e!r}")
    check(not bad, f"{name}: {bad[:4]}")
    has = lambda s, where=("paper", "report", "site"): all(quotes(s) in quotes(t[w]) for w in where)      # noqa: E731
    everything = " ".join(t.values())
    check(has(r.registered), f"{name}: the registered sentence")
    check(COI in t["paper"] and "consumer-electronics company" in t["report"] and "consumer-electronics company" in t["site"], f"{name}: the conflict statement")
    check(all("MADE-UP" in x and "DRAFT" in x for x in t.values()), f"{name}: isn't marked as made up")
    check(all(re.search(r"open(ing)? (the brand's|your) page|open it before you act on a flag", x, re.I) for x in (t["paper"], t["report"].split("## The numbers")[0], t["site"].split("## In short")[0])), f"{name}: the rule on flags isn't in sight")
    check("written by a program" in t["paper"] or "a program wrote" in t["paper"], f"{name}: the paper doesn't say who wrote the mistakes")
    check("may be harder to see" in t["paper"] and "may be harder to see" in t["report"].split("## The numbers")[0] and "may be harder to see" in t["site"], f"{name}: planted isn't real")
    first = t["report"].index("What to do on Monday")
    check(first < t["report"].index(quotes(flat(T.fill(X.line(r), r)))[:22].replace("'", "'")) and t["site"].index("For your brand.") < t["site"].index("In short"), f"{name}: the advice isn't first")
    body = [T.fill(x, r) for x in X.TODO[r.key]] + [T.fill(X.SO_WHAT[r.key], r)]
    check(all(len(s.split()) <= 24 for x in body for s in re.split(r"(?<=[.?!]) ", x)), f"{name}: a long sentence in the advice: {max((len(s.split()), s) for x in body for s in re.split(r'(?<=[.?!]) ', x))}")
    check(all("GPT-6.3 Astra" in x and "GPT-6.2 Astra" in x and "Claude Sonnet 5.6" in x for x in t.values()) and not re.search(r"(?<!OpenAI's )(?<!the )(newest|latest)|current (AI )?models|today's models|newest models", everything), f"{name}: which model is the newest")
    check(not re.search(r"words for every ending were written before (any|the first)", everything), f"{name}: says that the words were written before any answer")
    check(f"{X.WORD[r.key]}" in t["paper"] and f"The result: {X.WORD[r.key]}." in t["report"] and X.WORD[r.key] in t["site"], f"{name}: the word of the result")
    check(not any(X.WORD[r.key] != w and f"The result: {w}." in t["report"] for w in X.WORD.values()), f"{name}: another word")
    check(X.ALPHA in t["report"] and X.ALPHA in t["paper"] and X.ALPHA in t["site"] or r.g["same_verdict"]["value"] is None, f"{name}: the sentence on alpha")
    check("no full search of the literature" in t["report"] and "No full search of the literature" in t["paper"], f"{name}: the literature")
    (label, word), _, diff, _ = r.second()
    check((label, word) == (r.v["H1_flags_hold"]["label"], r.v["fact_check"]) and not diff and "are the same to nine decimals" in t["paper"], f"{name}: the second scorer")
    shares = re.search(r"called \d+(\.\d+)?% wrong|both readers called none wrong|not stated \d", everything)
    if r.key == "ready":
        check(shares, f"{name}: no shares after a READY")
        check((X.CANT_SAY in t["report"] and X.CANT_SAY.replace('"', "'") in t["paper"] and X.CANT_SAY in t["site"]) == (not r.sure), f"{name}: the sentence on 100 flags")
        check(("at least " + str(r.least) + " are right" in t["report"]) == r.sure, f"{name}: the figure on 100 flags")
        check("read nothing into it" in t["report"] and "reads nothing into it" in t["paper"], f"{name}: the gap between models")
        check("no figure for brand facts in general" in t["report"], f"{name}: brand facts in general")
        check(all(("We drew one at 75%" in t[w] or "One was drawn at 75%" in t[w]) == (r.back in ("mostly", "often")) for w in t), f"{name}: the line for \"mostly\" isn't marked")
    else:
        check(not shares and "Real answers, by" not in t["report"] and "chart_03" not in t["paper"], f"{name}: a share without a READY: {shares}")
    if r.key in X.NEAR:
        check('A "not shown" doesn\'t mean no' in t["report"] and "may still be good enough" in t["site"], f"{name}: not shown isn't a no")
    if r.key == "few":
        check("figs/" not in t["paper"] and "stays open" in t["report"] and "stays open" in t["paper"] and "stays open" in t["site"], f"{name}: no result")
        return
    check("Two readers that always say" in t["report"] and "always say \"right\" would catch none" in t["paper"] and "blindly" in t["paper"], f"{name}: luck and lazy readers")
    check(f"{r.c['hits']} of {r.c['n']} planted wrong answers" in t["report"] and f"{r.w['hits']} of {r.w['n']} planted right answers" in t["report"], f"{name}: the two counts")
    # what a READY takes: with fewer caught or more accused the exact range alone would miss the bar
    check(X.exact(r.need, r.c["n"])[0] > .8 >= X.exact(r.need - 1, r.c["n"])[0] and X.exact(r.most, r.w["n"])[1] < .05 <= X.exact(r.most + 1, r.w["n"])[1], f"{name}: what a READY takes")
    check(r.key != "ready" or r.c["hits"] >= r.need and r.w["hits"] <= r.most, f"{name}: a READY with less than it takes")
    check(all(("lacks a verdict from a reader" in t[w] or "lack a verdict from a reader" in t[w]) == bool(r.no_verdict) for w in t), f"{name}: a mistake without a verdict")
    check(all(("half of the planted mistakes got past the pair for" in t[w]) == bool(r.kind_slips) for w in t), f"{name}: a kind of fact that mostly got past")
    check(all("can ask for more" in x for x in t.values()), f"{name}: the range over companies")
    # the sums hang together
    v = {k: int(r.val[k]) for k in ("only1", "only2", "past", "missed", "found1", "found2", "either_c", "c_hits", "plain", "hedged")}
    check(v["found1"] == v["c_hits"] + v["only1"] and v["found2"] == v["c_hits"] + v["only2"] and v["missed"] == v["only1"] + v["only2"] + v["past"] and v["either_c"] == v["c_hits"] + v["only1"] + v["only2"] and v["plain"] + v["hedged"] == v["c_hits"], f"{name}: the counts don't add up")
    check(sum(b[0] for b, g in r.kind.values()) == r.c["hits"] and sum(g[0] for b, g in r.kind.values()) == sum(d["flagged"] for d in r.form["right"].values()), f"{name}: the table by kind")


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


check(COI in reg, "the conflict statement and the registration")
check(set(X.LINE) == set(X.TODO) == set(X.SO_WHAT) == set(X.FOUND) == set(X.VERDICT) == set(X.WORD) == set(X.KEYS), "an ending without a text")
check((len(X.FACTS), X.N_BRANDS, X.N_FIRMS) == (117, 51, 46) and "117 facts of 51 brands (46 companies)" in reg, "the list of facts")
check(all(s in reg for s in ("64% of the facts", "above 0.80", "below 0.05", "At least 40 companies", "20 hours")), "figures of the template")
tops = sum(sorted(X.Counter(r["kind"] for r in X.FACTS).values())[-3:])
check(round(100 * tops / 117) == 64, "the three largest kinds")

with tempfile.TemporaryDirectory() as tmp:
    for name, (want, more, kw) in Q.WORLDS.items():
        d = Q.make(Path(tmp) / name, Q.world(**kw))
        r = X.Result(d)
        check(r.key == want and all(getattr(r, a) == b for a, b in more.items()), f"{name}: ended as {r.ending}")
        one(name, d)
        build(name, d)
    g = random.Random(156)
    for i in range(many):
        near = g.random() < .4
        kw = dict(right=g.choice((g.uniform(.3, 1), g.uniform(.85, 1))), find=(g.uniform(.85, 1), g.uniform(.7, 1)), spare=(g.uniform(.95, 1), g.uniform(.8, 1)), change=g.choice((0, .05, .5)), unread=g.choice(((0, 0), (.02, .02), (0, .06), (.09, .09))), seed=i,
                  pass_forms=g.choice(((), (), ("4",), ("5", "6"))), accuse_forms=g.choice(((), (), ("2",))), drop=g.choice((None, None, (g.choice(K.MODELS), g.choice((1, 2)), g.uniform(0, .2)))), exact=(g.randrange(80, 118), g.choice((0, 1, 2, 3, 8, 12, 14))) if near else None)
        d = Path(tmp) / f"r{i}"
        Q.make(d, Q.world(**kw))
        one(f"random {i}", d)
        build(f"r{i}", d)

check(seen >= set(X.KEYS) | {"back none", "back few", "back mostly", "back often", "sure True", "sure False"}, f"not seen: {set(X.KEYS) - seen}")
for why in T.NOT_SCORED_WHY:
    x = T.not_scored(X, why, "December 30, 2026")
    check("{" not in x and "This study has no result" in x and "Open the brand's page" in x, why)
check([T.pct(x, *X.BARS) for x in (.7999, .8001, .8)] == ["79.99", "80.01", "80"] and T.pct(.0499, *X.BARF) == "4.99", "rounding at a bar")
# another label or figure from the second program, in words that fit
r0 = type("R", (), {})()
r0.v = {"H1_flags_hold": {"label": "CONFIRMED"}, "fact_check": "READY"}
for got, want in (((("CONFIRMED", "READY"), 90, ["x"], [0, 2e-4]), "90 labels and figures compared, 1 differs, by 0.0002 at most"), ((("CONFIRMED", "READY"), 90, ["x", "y"], [0, 2e-6]), "2 differ, by less than 0.0001"), ((("UNDETERMINED", "NOT SHOWN READY"), 90, ["x"], []), 'gave the label "undetermined" and the word NOT SHOWN READY'), ((("CONFIRMED", "READY"), 90, [], [0]), "all 90 labels and figures are the same")):
    r0.second = lambda got=got: got
    check(want in X.scorers(r0), f"the second scorer: {want}: {X.scorers(r0)}")
print(f"{len(Q.WORLDS)} named and {many} random made-up results, {n} checks, {len(faults)} faults")
print("\n".join(faults[:40]))
sys.exit(bool(faults))
