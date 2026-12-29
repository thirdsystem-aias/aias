#!/usr/bin/env python3
"""The v0.99 plain report (TS-BR-v0.99-r1), rewritten on December 25, 2026, before the lock and before any model was asked: page 1 can be read alone by a brand director.
The employer is never named. The words of people are always called what they are: searches that shoppers typed into Amazon.
Words from papers/v0_99/texts_v0_99.py and from here, numbers from values_v0_99.py, pages from reports/plain/plain_ending.py.
Usage: build_brief_v0_99.py --data DIR --out DIR --layout KIT [--final --date "January 4, 2027"]     KIT: a checkout with reports/ts_layout.py, scripts/ and brand/"""
import argparse
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
a = argparse.ArgumentParser()
a.add_argument("--data", required=True), a.add_argument("--out", type=Path, required=True), a.add_argument("--layout", type=Path, required=True), a.add_argument("--date", default=""), a.add_argument("--final", action="store_true")
a = a.parse_args()
os.environ["TS_KIT"] = str(a.layout.resolve())
sys.dont_write_bytecode = True
sys.path[:0] = [str(ROOT / "reports/plain"), str(ROOT / "papers/v0_99")]
import plain_ending as P  # noqa: E402
import texts_v0_99 as T  # noqa: E402
import values_v0_99 as V  # noqa: E402

res = V.Result(a.data)
assert not (res.madeup and a.final), "made-up answers are never final"
STOP, k = res.key in V.STOPS, res.key
html = lambda s: re.sub(r'"(.+?)"', r"“\1”", re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", res.fill(s).replace("&", "&amp;"))).replace("'", "’")      # noqa: E731
full = {f[0]: f[1] for f in (re.match(r"\*\*(.+?)\*\* ?(.*)", x, re.S).groups() for x in T.findings(res))}      # the paragraphs with every figure go into the box

left = [("We put two lists to AI", ["Our AI scores rest on questions that we write. Do the words of Amazon's shoppers bring up the same brands?",
                                    ("We set out to give" if res.lost else "We gave") + " three AI models {{n_people}} searches that US shoppers typed into Amazon's search box. " + ("They were to get" if res.lost else "They also got") + " 24 questions of ours in each of the same {{n_asked}} categories."])]
if STOP:
    left.append(("What went wrong", ["Only {{n_used}} of the {{n_asked_num}} categories had enough answers from all three models. We needed {{n_need}}."]))
    right = [("The question stays open", ["We don't fill gaps with guesses, and we don't swap in another model. So this says nothing for or against our questions."])]
else:
    left.append(({"yes": "Roughly the same brands", "no": "The two lists part ways", "cant": "The answer isn't clear"}[k], ["The order of the brands agrees at {{order}}. A 1 would be the same order, and a 0 no order at all. The typical brand's share moves by {{move}} points.", "Chance alone would give about {{chance_order}} and {{chance_move}} points."]))
    more = " The answer changes {{odd}}, so take it with care." if res.odd else ""
    right = [{"yes": ("What a yes means here", ["It means roughly and on average, and never the same. One or two categories may differ a lot. In made-up tests with six categories that agree and two that differ as much as the lists in our study v0.75, the answer was still yes in {{mixed_yes}}% of studies." + more]),
              "no": ("What it doesn't show", [T.NO + more]),
              "cant": ("Why we can't tell", ["The order could be {{order_lo}} to {{order_hi}}, and the shares could move by {{move_lo}} to {{move_hi}} points. That fits lists that agree roughly, and lists that don't." + more])}[k]]
first = ("What to do on Monday", ["• " + x.replace("**", "") for x in T.todo(res)])
if res.after:      # Entry 6: what to do stands on top, before the result
    right.insert(0, ("Is it more than chance?", [T.AFTER_REPORT]))
else:
    right.append(first)

asked = ("What we asked.", "{{n_questions}} questions" + (" were planned" if res.lost else "") + " for each of {{models}}, web search off. Asked: {{collected_on}}. Cost: ${{cost}}.")
public = [("The searches.", "Shopping Queries Dataset, published by Amazon in 2022 under the Apache License 2.0. Amazon picked searches that its engine found hard. The file has no dates and no user numbers."), ("Where it's public.", "Rules: github.com/thirdsystem-aias/aias, tag v0.99-prereg-r1. Paper: thirdsystem.ai/studies/v0-99.")]
if STOP:
    numbers = [("The result: NO RESULT.", res.registered()), *[(h, t) for h, t in full.items() if h == "How many could be used."], asked, *public]
else:
    numbers = [("The figures.", "Order {{order}} (95% interval {{order_lo}} to {{order_hi}}). The typical brand's share moves by {{move}} points ({{move_lo}} to {{move_hi}})."), ("The result: " + res.v["label"] + ".", res.registered()),
               ("The rule.", "Yes, if the order is 0.70 or more with a lower end above 0.50, and the typical move is 15 points or less. No, if the upper end of the order is under 0.70, or the lower end of the move is over 15."),
               *([("What a yes can miss.", T.YES)] if k == "yes" else []), *[(h, t) for h, t in full.items() if h in ("What is asked, or who words it?", "Which question set comes closest?")],
               *([("Left out.", "{{lost_names}}, for lack of answers. The study's log says why.")] if res.lost else []), asked, *public]
limits = [("What this study can't tell you", T.cant_show(res)), ("How we worked", [T.how(res).replace("**How it was done.** ", "")])]

X = {"code": "TS-BR-v0.99-r1", "kicker": "BRIEF · WHOSE WORDS", "title": res.fill(T.pick(T.TITLE, res)).replace("'", "’"), "line": html(T.pick(T.LINE, res)), "first": first, "left": left, "right": right, "limits": limits, "numbers": numbers,
     "pointer": "The next page says what this study can't tell you and has the numbers with their ranges." + ("" if STOP else " Every category is in the table after that."),
     "disc": {"conflicts_of_interest": "The author is employed by a consumer-electronics company. Other companies in the corporate group that employs the author, including its ad agencies, work with many brands, and some may be in this study. "
              "The registration of our study v0.80 lists ties with brands in these categories. The group has also invested in or works with makers of the AI models measured here. The author's employer had no role in this research. "
              "Amazon had no part in it either, and sells products under brands of its own in some of these categories. Third System sells brand diagnostics, and a yes would help to sell them.",
              "held_out_brands": "None. No brand is named in this report. The shares of all brands are in the public files.",
              "ai_use": "Two models of Anthropic prepared this study. Claude Opus 5.6 proposed it, read the searches and wrote the rules, the code, the sentences of the third list and this report. Claude Fable 5.2, one of the three models that answered, changed two sentences of the registration and the steps of the lock. The words for every ending were written before any answer to our questions. " + ("A few were corrected after the result, and the study's log quotes them. " if res.after else "") + P.AUTHOR,
              "independence": "Self-funded. No brand was contacted, sponsored the work or saw it before publication. Third System is independent of the School of Visual Arts."}}
X["first"] = (html(first[0]), [html(p) for p in first[1]]) if res.after else None
X["left"], X["right"], X["limits"] = ([(html(h), [html(p) for p in ps]) for h, ps in v] for v in (X["left"], X["right"], X["limits"]))
X["numbers"], X["pointer"], X["disc"] = [(html(h), html(t)) for h, t in X["numbers"]], html(X["pointer"]), {n: html(x) for n, x in X["disc"].items()}
X["must"] = [html(x) for x in (res.registered(), *(res.beside() if not STOP else ()))]
if not STOP:
    X["table"] = {"title": "Every category, and the answer worked out in other ways", "cols": 1, "head": ["", "Order, where 1 is the same", "Typical move, in points", "Answer"], "widths": [.4, .22, .22, .16],
                  "rows": [("cat", "By category"), *(("row", [html(V.K.NAMES[c]), V.dec(x["order"], 2), V.pts(x["move"]), "no test"]) for c, x in res.rows), ("cat", "All categories together"),
                           *(("row", [html(x.strip()) for x in r.strip("|").split("|")]) for r in res.other_rows.split("\n"))],
                  "lead": [html("Only the row \"As registered\" decides the answer. The others show what it hangs on. In brackets is the 95% interval.")]}
a.out.mkdir(parents=True, exist_ok=True)
note = ("MADE-UP TEST. " if res.madeup else "") + "Source: Third System™, AIAS™ v0.99, web search off. "
X["chart"] = []
for i, h in enumerate((2.9, 2.65, 2.4, 2.24)):
    p = a.out / f"figs/report_{i}.pdf"
    p.parent.mkdir(parents=True, exist_ok=True)
    if STOP:
        P.bars(p, "How many categories had enough answers", "Every model had to answer 90% of the main questions", [("Categories we could use", len(res.cats) / len(res.asked), res.val["n_used"] + " of " + res.val["n_asked_num"]), ("What our rule asked for", int(res.val["n_need"]) / len(res.asked), res.val["n_need"] + " of " + res.val["n_asked_num"])], note, height=1.4, colours=[P.IND, P.SOFT])
    else:
        rows = [("All categories", res.v["order"][0], res.val["order"]), *((V.K.NAMES[c].replace("'", "’"), x["order"], V.dec(x["order"], 2)) for c, x in res.rows)]
        P.bars(p, "How far the order of the brands agrees, for the Amazon searches and our questions", "1 is the same order, 0 is none, and a minus is the reverse", [(n, max(0, x), s) for n, x, s in rows], note + "Only the first row has a test.", right=.08, height=h, colours=[P.IND] + [P.SOFT] * (len(rows) - 1))
    X["chart"].append(p)
md = P.markdown(X, a.final, res.madeup)
assert not re.search("Samsung|Harman|Cheil|JBL|SDS", md) and "{{" not in md
assert not (a.final and re.search(r"\[to be|stand-in", md)), "REFUSED: an open [bracket] or a stand-in is left"
(a.out / "REPORT.md").write_text(md, encoding="utf-8")
print(P.build(X, a.out, P.ROOT, a.final, res.madeup, " ".join(a.date.split()[::2]).replace(",", "")))
