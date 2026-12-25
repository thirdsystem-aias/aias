"""Every outcome that the registration allows gets a paper, a report text and no leftover key. Usage: V71_STUDY=<folder> test_texts_v0_71.py MADE_UP_DIR
Labels are put on a made-up result for this check only: the numbers then don't match the words, and nothing is written."""
import itertools
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path[:0] = [str(ROOT / "papers/v0_71"), str(ROOT / "reports")]
import brief_v0_71_content as C  # noqa: E402
import fill_paper_v0_71 as F  # noqa: E402
import values_v0_71 as V  # noqa: E402

LAB = {"C": "CONFIRMED", "F": "FALSIFIED", "U": "UNDETERMINED"}
r = V.Result(sys.argv[1])
seen, n = set(), 0
notes = [list(x) for k in (1, 2, 3) for x in itertools.combinations(("home", "far", "rival"), k)]
for a, b, c in itertools.product("CFU", repeat=3):
    for kind, why in ([(a, [])] if a != "U" else [("bar", []), ("none", [])] + [("note", w) for w in notes]):
        r.h, r.kind, r.why = (LAB[a], LAB[b], LAB[c]), kind, why
        text, _ = F.paper(r)
        X = C.text(r)
        brief = " ".join([X["title"], X["standfirst"]] + [V.fill(V.expand(p, X["blocks"]), r)[0] for _, ps in X["sections"] for p in ps])
        assert "{{" not in text + brief and "  " not in brief.replace("{N1}", ""), (a, b, c, kind, why)
        abstract = text.split("# Abstract {-}")[1].split("**Keywords")[0]
        for w, k in zip((LAB[a], LAB[b], LAB[c]), (1, 2, 3)):
            assert f"H{k} is {w.lower()}" in abstract and f"H{k} is {w.lower()}" in text.split("# 3. Results")[1], (k, w)
        assert len(abstract.split()) < 330, len(abstract.split())
        seen.add(abstract), seen.add(brief)
        n += 1
print(n, "outcomes; longest abstract", max(len(s.split()) for s in seen if s.lstrip().startswith("When a person")), "words")
