"""build_text_v1_09.py: writes prereg/PRE_REGISTRATION_v1_09.md from prereg/PRE_REGISTRATION_v1_09.template.md.

python3 build_text_v1_09.py SENTENCES.md [TEMPLATE OUT]      with TEMPLATE and OUT: another text with the same names in it (the one-page design)

Every figure in the text comes from a file, through this program: the design from prereg/facts_v1_09.json, the fixed choices from config_v1_09.py,
the made-up results from prereg/madeup/, and the two published figures from the pinned result files of v0.93 and v0.95.
SENTENCES.md: the sentences of a scoring run on made-up answers (tests/make_files_v1_09.py, seed 1), or their form with [n] for the figures.
The text shows them with [n] for every figure and without a brand's name. The program stops at a name it doesn't know.
"""
import json
import re
import sys
from pathlib import Path

import config_v1_09 as K
import inputs_v1_09 as I
import madeup_v1_09 as M
import score_v1_09 as S

FORMATS = {"int": lambda x: f"{int(x):,}", "p0": M.p0, "p1": M.p1, "pt": M.pt, "pt2": lambda x: f"{(round(x, 2) or 0.0):+.2f}", "f1": lambda x: f"{x:.1f}", "f2": M.f2, "words": lambda x: ", ".join(f'"{w}"' for w in x), None: str}


KEEP = ("November 2026", "December 2026", "v0.93", "v0.95", "1 is a draw by share and 0 is no regard to size", "1 is a draw by share")


def form(sentence):
    """A sentence of a made-up run with [n] for every figure and no brand's name, so that no made-up figure stands beside a real brand."""
    s = re.sub(r": (.+?) is the largest of the", ": [its name] is the largest of the", sentence)
    for i, k in enumerate(KEEP):
        s = s.replace(k, f"\x00{chr(65 + i)}\x00")
    s = re.sub(r"[+-]?\d+(?:\.\d+)?", "[n]", s)
    for i, k in enumerate(KEEP):
        s = s.replace(f"\x00{chr(65 + i)}\x00", k)
    return s


def data(sentences):
    mu = K.PREREG / "madeup"
    a, r, li, w = (json.loads((mu / f"{n}_v1_09.json").read_text()) for n in ("arithmetic", "runs", "lists", "worlds"))
    if list(w["rows"]) != [n for n, _, _ in M.WORLDS]:
        sys.exit("REFUSED: the file of made-up AIs doesn't hold every line of the table")
    lists = {}
    for key, ai in (("share", "draws by share"), ("fame", "draws by fame")):
        rows = [x for x in li["rows"] if x["made_up_ai"] == ai]
        lists[key] = {"lists": len(rows), "cover_min": min(x["list_holds_of_ai_names"] for x in rows), "cover_max": max(x["list_holds_of_ai_names"] for x in rows),
                      "raw_min": min(x["largest_listed_part_of_listed_mentions"] for x in rows), "raw_max": max(x["largest_listed_part_of_listed_mentions"] for x in rows),
                      "raw_under": sum(x["largest_listed_part_of_listed_mentions"] < x["largest_listed_part_of_list_sales"] for x in rows),
                      "gap_min": min(x["gap_points"] for x in rows), "gap_max": max(x["gap_points"] for x in rows), "gap_under": sum(x["gap_points"] < 0 for x in rows),
                      "exp_min": min(x["exponent"] for x in rows), "exp_max": max(x["exponent"] for x in rows), "without_the_leader": sum(x["markets_largest_is_listed"] == 0 for x in rows)}
    c = S.context({"v93_counts": I.public("v93_counts"), "v95_result": I.public("v95_result")})
    said = [x for x in Path(sentences).read_text(encoding="utf-8").split("\n\n")[1:] if x.strip()]
    return {"v": json.loads((K.STUDY / "review" / "blind_comparison_v1_09.json").read_text()), "f": json.loads((K.PREREG / "facts_v1_09.json").read_text()), "k": {n: getattr(K, n) for n in dir(K) if n.isupper()},
            "a": {str(i): {str(x["names_an_answer"]): x for x in d["rows"]} for i, d in enumerate(a["lists"].values())},
            "r": {str(i): x for i, x in enumerate(r["rows"])}, "l": lists, "w": {str(i): dict(w["rows"][n], name=n) for i, (n, _, _) in enumerate(M.WORLDS)},
            "c": {"v93": c["v0.93"], "v95": c["v0.95"]}, "table": M.tables(mu), "sentences": "\n>\n".join("> " + form(x.strip()) for x in said)}


def fill(template, d):
    def one(m):
        name, fmt = (m.group(1).split("|") + [None])[:2]
        x = d
        for part in name.split("."):
            if isinstance(x, dict) and part in x:
                x = x[part]
            elif isinstance(x, (list, tuple)) and part.isdigit() and int(part) < len(x):
                x = x[int(part)]
            else:
                sys.exit(f"REFUSED: the template asks for {name}, and no file has it")
        if x is None:
            sys.exit(f"REFUSED: {name} has no value")
        return FORMATS[fmt](x)
    return re.sub(r"\{\{([^{}]+)\}\}", one, template)


if __name__ == "__main__":
    if len(sys.argv) not in (2, 4):
        sys.exit(__doc__)
    template, out = (Path(sys.argv[2]), Path(sys.argv[3])) if len(sys.argv) == 4 else (K.PREREG / "PRE_REGISTRATION_v1_09.template.md", K.PREREG / "PRE_REGISTRATION_v1_09.md")
    text = fill(template.read_text(encoding="utf-8"), data(sys.argv[1]))
    out.write_text(text, encoding="utf-8")
    print(f"written: {out.name}, {len(text.split())} words")
