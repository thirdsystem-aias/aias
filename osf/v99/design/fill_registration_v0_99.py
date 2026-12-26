#!/usr/bin/env python3
"""fill_registration_v0_99.py -- puts the programs' own numbers and texts into registration_v0_99.txt. --write: prereg/PRE_REGISTRATION_v0_99.md"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
import build_v0_99 as B  # noqa: E402
import config_v0_99 as K  # noqa: E402
import cost_estimate_v0_99 as CE  # noqa: E402
import read_v0_99 as RD  # noqa: E402
import score_v0_99 as S  # noqa: E402


def text():
    c, w = CE.main(), json.loads((K.DESIGN / "made_up_ais_v0_99.json").read_text(encoding="utf-8"))
    read, search = B.rows("searches_read_v0_99.csv"), [r for r in B.rows("searches_v0_99.csv") if r["category"] in K.CATEGORIES]
    row, six = {r["made_up_ai"]: r for r in w["rows"]}, {r["made_up_ai"]: r for r in w["rows_with_six_categories"]}
    found, use = Counter(r["category"] for r in read), Counter(r["category"] for r in read if r["decision"] == "usable")
    main = [r for r in search if int(r["place"]) <= K.N_PEOPLE]
    kinds = Counter(r["kind"] for r in main)
    call = {"feature": "a feature or only the product", "buyer": "a buyer", "occasion": "an occasion", "price": "a price", "best": "\"best\" or \"top rated\"", "popular": "\"popular\""}
    f = lambda x: f"{x:g}"      # noqa: E731  (200 studies a row, so a figure can end in .5)
    none, bigk, bigw = "answers both kinds and both writers alike", "a gap as in v0.75 (0.15), mostly by kind", "a gap as in v0.75 (0.15), mostly by writer"
    done = K.SIZE.exists()
    alone, out = {r["made_up_ai"]: r for r in w["rows_with_v0_80_s_24_alone"]}, "shoppers' words bring up three brands that ours don't"
    six_usd = [x * K.FIRST / len(K.CATEGORIES) for x in c["rows"][0]["usd"]]
    size = json.loads(K.SIZE.read_text(encoding="utf-8")) if done else {}
    ex = [p for p in B.probes() if p["substrate"] == "jackets" and p["probe_id"][-3:] == "007" and p["frame_id"] in ("people", "twins", "ours")]
    mix = json.loads((K.DESIGN / "mixed_categories_v0_99.json").read_text(encoding="utf-8"))
    big = next(r for r in mix["rows"] if r["made_up_ai"].startswith("six categories alike, two with a gap"))
    v = {
        "NSEARCH": str(len(search)), "NUSABLE": str(sum(use[c] for c in K.CATEGORIES)), "NFOUND": f"{len(read):,}", "NPEOPLEALL": str(len(main)), "NPROBES": str(K.N_PROBES), "NCALLS": f"{K.N_CALLS:,}",
        "CATLIST": ", ".join(K.NAMES[c].lower() for c in K.CATEGORIES), "EXPECTED": f"${c['total']['expected']:.2f}", "HIGH": f"${c['total']['high']:.2f}",
        "USABLE_TABLE": "\n".join(["| Category | Searches found | Usable | Asked |", "|---|---|---|---|"] + [f"| {n} | {found[k]} | {use[k]} | 48 |" for k, n in K.NAMES.items()]),
        "KINDS": ", ".join(f"{call[k]} {n}" for k, n in kinds.most_common()), "ASK": K.ASK, "ENDING": K.ENDING,
        "EXAMPLES": "\n\n" + "\n".join(f"- {p['frame_id'].capitalize()}: \"{p['prompt']}\"" for p in ex),
        "BRANDS": "They are in `prereg/brands_v0_99.csv`, in the order of the alphabet, and fixed before our first call." if done else "**Open until v0.80 is scored:** `inputs_v0_99.py` then writes them by this rule, and the lock can't be made without them.",
        "SIZE": "Eight categories if v0.80 paid $0.0145 or less for a call with a short answer (the mean of the three models) and all eight are usable there (90% of each model's answers). Otherwise the first six of the list of usable ones, in this order: skincare, jeans, makeup, outdoor jackets, cookware, luggage, shampoo, mattresses. With fewer than six, the study isn't run. "
                + (f"v0.80 paid ${size['mean_usd_per_call']:.4f}, so there are {len(size['categories'])}." if done else "**Open until v0.80 is scored.** This text shows eight."),
        "STOPWORDS": ", ".join(sorted(RD.SENTENCE)), "CEILING": f"{row[none]['order']:.2f}", "WORLDS": str(w["worlds"]),
        "WORLDS_TABLE": "\n".join(["| Made-up AI | Order | Typical move | Yes / no / can't tell, % | Kind / writer named, % |", "|---|---|---|---|---|"] + [f"| {r['made_up_ai']} | {r['order']:.2f} | {r['move']:.0f} | {f(r['yes'])} / {f(r['no'])} / {f(r['cant_tell'])} | {f(r['kind'])} / {f(r['writer'])} |" for r in w["rows"]]),
        "MIXED_TABLE": "\n".join(["| Made-up AI | Order | Typical move | Yes / no / can't tell, % | Kind / writer named, % |", "|---|---|---|---|---|"] + [f"| {r['made_up_ai']} | {r['order']:.2f} | {r['move']:.0f} | {f(r['yes'])} / {f(r['no'])} / {f(r['cant_tell'])} | {f(r['kind'])} / {f(r['writer'])} |" for r in mix["rows"]]),
        "P_MIXED": f(big["yes"]),
        "P_NONE": f(row[none]["yes"]), "P_BIG": f(min(row[bigk]["no"], row[bigw]["no"])), "P_TENK": f(row["a gap of 0.10, mostly by kind"]["no"]), "P_FIVE": f(max(row["a gap of 0.05, mostly by kind"]["yes"], row["a gap of 0.05, by writer only"]["yes"])),
        "P_FALSE": f(max(row[r]["kind"] + row[r]["writer"] for r in (none, "names the same few brands whatever is asked", "names the leader most, the rest by the question"))),
        "NEAR": " ".join(f"{r['sets'][0].upper() + r['sets'][1:]}: " + (f"one of them is named in {f(r['named_right'] + r['named_another'])}% ({round((r['named_right'] + r['named_another']) * w['worlds'] / 100)} of {w['worlds']} studies)." if i == 0 else f"the right one is named in {f(r['named_right'])}% and a wrong one in {f(r['named_another'])}%.") for i, r in enumerate(w["near"])),
        "OUT_OLD": f(alone[out]["yes"]), "OUT_NEW": f(row[out]["no"]), "OUT_YES": f(row[out]["yes"]), "CEIL_OLD": f"{alone[none]['order']:.2f}", "SIX_EXPECTED": f"${six_usd[1]:.2f}", "SIX_HIGH": f"${six_usd[2]:.2f}",
        "S_NONE": f(six[none]["yes"]), "S_BIGK": f(six[bigk]["no"]), "S_BIGW": f(six[bigw]["no"]), "S_FIVE": f(max(six["a gap of 0.05, mostly by kind"]["yes"], six["a gap of 0.05, by writer only"]["yes"])),
        "T_YES": S.TEXT["YES"], "T_NO": S.TEXT["NO"], "T_CANT": S.TEXT["CAN'T TELL"], "T_FAULT": S.TEXT["fault"], **{"W_" + k.upper(): t for k, t in S.WHY.items()}, "K_KIND": S.KIND["KIND"], "K_WRITER": S.KIND["WRITER"], "K_CANT": S.KIND["CAN'T TELL"],
        "N_CLAIM": S.NEAR["claim"].replace("{w}", "[the writer]"), "N_NONE": S.NEAR["none"], "N_MOVED": S.NEAR["moved"], "WRITERS": ", ".join(S.WRITERS.values()), "LIMIT": S.LIMIT,
        "COST_TABLE": "\n".join(["| Part | Calls | Low | Expected | High |", "|---|---|---|---|---|"] + [f"| {n} | {r['calls']:,} | " + " | ".join(f"${x:.2f}" for x in r["usd"]) + " |" for n, r in zip(("Main sets", "Bare searches"), c["rows"])]
                                + [f"| **All** | {K.N_CALLS:,} | " + " | ".join(f"${c['total'][k]:.2f}" for k in ("low", "expected", "high")) + " |"]),
        "COST_SOURCE": "Expected is what v0.80 paid for a call of the same models with the same form of answer. Low and high come from v0.73 and v0.71." if done else "Until v0.80's bill is known, expected is v0.80's own estimate for a call with the same form of answer. Low and high come from v0.73 and v0.71."}
    t = (HERE / "registration_v0_99.txt").read_text(encoding="utf-8")
    for k in v:
        if "{" + k + "}" not in t:
            sys.exit(f"STOP: no place for {k}")
    return re.sub(r"\{([A-Z_0-9]+)\}", lambda m: v[m.group(1)], t)


if __name__ == "__main__":
    t = text()
    f = K.PREREG / "PRE_REGISTRATION_v0_99.md"
    if sys.argv[1:] == ["--write"]:
        f.write_text(t, encoding="utf-8")
    print(len(t.split()), "words")
