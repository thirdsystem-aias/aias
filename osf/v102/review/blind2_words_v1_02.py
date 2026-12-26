#!/usr/bin/env python3
"""blind2_v1_02.py with the three word lists that the registration names only by example, copied from scripts/read_v1_02.py after the blind file
was committed: DEAL, WARNING and MAKE_UP. Nothing else is taken from there. Usage: like blind2_v1_02.py."""
import json
import sys

import blind2_v1_02 as B

B.MAKEUP = ("lipstick|lipsticks|foundation|foundations|concealer|powder|mascara|primer|eyeliner|liner|eyeshadow|blush|bronzer|gloss|brush|brushes|makeup|make|"
            "cosmetics|beauty|shade|shades|range|line|lineup|counter|counters|product|products|brand|palette|formula")
B.DEAL = (r"\b(?:merg(?:e|es|ed|er|ers|ing)|acqui(?:re|res|red|ring|sition|sitions)|buyout|take(?:s|n)?[ -]?over|took over|taking over|owned by(?! (?:its|their))|"
          r"subsidiary|formerly|used to be|spun off|(?:bought|sold) (?:by|to|out|off)|(?:tried|tries|agreed|agrees) to (?:buy|sell)|purchase of|"
          r"(?:bought|sold)\b.*\bin (?:19|20)\d\d)\b")
B.WARN = (r"\b(?:avoid|rather than|instead of|(?:don't|do not|never|wouldn't|would not|shouldn't|should not|no need to|no reason to) (?:just )?"
          r"(?:buy|choose|pick|use|open|switch|move|go|leave|book|fly|bother|recommend|get|try|shop|eat|take|consider|look))\b")
B.LISTS_FROM = "read_v1_02.py"

# A slip of the blind file, found in the comparison and mended here (the blind file stays as committed): its own reading 5 says that a word is a run of
# letters and apostrophes, and its code began a new word behind an apostrophe ("Mcdonald'S"). A word begins at the start and after a space or a hyphen.
B.titled = lambda s: "".join(B.re.sub(r"[A-Za-z0-9]", lambda m: m.group().upper(), w.lower(), count=1) for w in B.re.split("([ -])", s))


def leaders_by_family(self, named):
    """The text says "a famous brand is named" and leaves open if two famous brands of one family weigh once or twice. The kit: once a family."""
    by, out = B.defaultdict(list), []
    for (b, q, m), f in named.items():
        by[b, m].append(f)
    for kind in dict.fromkeys(b["kind"] for b in self.brands.values()):
        ids = [i for i, b in self.brands.items() if b["kind"] == kind]
        ms = []
        for m in B.MODELS:
            d = []
            for fam in {self.brands[i]["family"] for i in ids if self.brands[i]["sort"] == "famous"}:
                a, b = (B.mean(B.mean(1.0 if fam in x else 0.0 for x in by[i, m]) for i in ids if self.brands[i]["sort"] == s and self.brands[i]["family"] != fam and by[i, m]) for s in ("less", "famous"))
                if a is not None and b is not None:
                    d.append(a - b)
            if d:
                ms.append(B.mean(d))
        if ms:
            out.append(B.mean(ms))
    return B.interval(out)


B.Study.leaders = leaders_by_family

# The text said that a point ends a sentence; the kit asks for a space or the end behind it, so "4.5%" ends nothing. Read here as the kit does it, after
# the comparison had shown the difference ("Rates near 4.5% and X bought ads in 2025").
_clean = B.clean
B.clean = lambda t: B.re.sub(r"(?<=\d)\.(?=\d)", "\u2024", _clean(t))

if __name__ == "__main__":
    import csv
    st = B.Study(sys.argv[1])
    add = list(csv.DictReader(open(sys.argv[3], encoding="utf-8"))) if len(sys.argv) > 3 else None
    print(json.dumps(st.score(open(sys.argv[2], encoding="utf-8"), add), indent=1))
