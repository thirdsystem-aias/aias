#!/usr/bin/env python3
"""build_v1_42.py -- draws the sample of the reading check by a fixed seed and writes the pages, the public sample and the key.

  python3 build_v1_42.py --key FILE      FILE is outside the kit: it holds the program's codes and stays private until the reading is over

Reads archived files at fixed commits with `git show`. No network, no model.
Writes  tool/answer_check_v1_42.html        the page for a computer: one file, no internet
        tool/answer_check_page_v1_42.html   the same page to be opened from a link: copies text, saves no file
        prereg/sample_v1_42.csv             every screen: answer id, sha256 of the text shown, stratum and weight. No codes
        prereg/strata_v1_42.csv             size of every stratum and how many answers were taken
        prereg/KEY_SHA256.txt               the key's fingerprint
The draw uses the codes only to find answers of hard types. It never looks at whether a code is right.
"""
import csv, hashlib, io, json, random, re, subprocess, sys, unicodedata
from collections import Counter, defaultdict
from pathlib import Path

import config_v1_42 as K

HERE, REPO, SEED = K.STUDY, K.ROOT, K.SEED_DRAW
COMMIT = {"v44": "0af9cb91", "v45": "f6827c71", "v69": "8db71003", "v70": "d6dba20c", "v136": "fc1ea08e"}
# answers taken per study and model: (hard, easy). Fewer long answers of the model that writes 750 words.
# The fifth wave is drawn by category and model instead: at least five answers a category and eight of makeup, where most misses are known.
FIFTH = {"v20": {"claude": 2, "gpt": 2, "gemini": 1}, "v21": {"claude": 3, "gpt": 3, "gemini": 2}, "v22": {"claude": 2, "gpt": 2, "gemini": 1}, "v23": {"claude": 2, "gpt": 2, "gemini": 1}}
TAKE = {"v44": {"claude": (5, 3), "gpt": (4, 2), "gemini": (2, 2)},
        "v70": {"claude": (0, 6), "gpt": (3, 3), "gemini": (3, 3)}, "v69": {"claude": (6, 12), "gpt": (6, 12), "gemini": (8, 8)}}
LABEL = {"v20": "Skincare", "v21": "Makeup", "v22": "Cars", "v23": "Premium spirits", "INS": "Car insurance", "HOT": "Hotels", "GRO": "Grocery stores",
         "QSR": "Fast food", "APR": "Clothing and department stores", "PHA": "Pharmacies", "CVF": "Convenience and gas", "FAS": "Luxury fashion"}
EMPLOYER = re.compile(r"samsung|harman|cheil|\biris\b", re.I)          # such answers leave the frame, so the tool holds no name of the employer's group

# Sister brands and products whose owner is on the list. An answer that names one is a "sub-brand" case. Frozen here.
SUB = {"HOT": "Hampton|Holiday Inn|Comfort Inn|Comfort Suites|Quality Inn|Days Inn|La Quinta|Ritz-Carlton|Courtyard|Residence Inn|Sheraton|Westin|W Hotels|Waldorf Astoria|Embassy Suites|Ramada|Super 8|Kimpton|InterContinental|Crowne Plaza|Home2|Andaz|DoubleTree|Conrad|St. Regis|Fairfield|SpringHill|Staybridge|Candlewood|Cambria|Microtel",
       "APR": "Old Navy|Banana Republic|Athleta|Marshalls|HomeGoods|Bloomingdale's|Nordstrom Rack|Hollister|Aerie|Anthropologie|Free People|Saks Off 5th|Sierra",
       "PHA": "Caremark|Optum|Duane Reade", "GRO": "Safeway|Vons|Jewel-Osco|Ralphs|Fred Meyer|Harris Teeter|King Soopers|Fry's|Smith's|Shaw's|Acme|Bel Air|Nob Hill|Mariano's|Pick 'n Save|QFC|Market District",
       "CVF": "Speedway|Stripes|Allsup's|Kwik Star|GetGo", "INS": "Safeco|National General|The General|Bristol West|21st Century|CSAA|Foremost|Auto Club|Encompass|Infinity|Dairyland",
       "QSR": "Baskin-Robbins", "FAS": "Polo|Purple Label|Off-White", "v20": "Clinique|Vichy|Kiehl's", "v21": "Clinique|Too Faced|Smashbox",
       "v22": "Lexus|Audi|MINI|Genesis|Acura|Lincoln|GMC|Maybach",
       "v23": "Gentleman Jack|Glenfiddich|Tanqueray|Don Julio"}


def git(ref, path):
    return subprocess.run(["git", "-C", str(REPO), "show", f"{COMMIT[ref]}:{path}"], capture_output=True, check=True).stdout


def table(ref, path):
    return list(csv.DictReader(io.StringIO(git(ref, path).decode("utf-8"))))


def records(ref, path):
    b, best = git(ref, path), {}
    for line in b.decode("utf-8").splitlines():
        r = json.loads(line)
        if r["phase"] == "B" and r["status"] == "ok" and (r["text"] or "").strip() and not r.get("error"):
            best[r["call_id"]] = r
    return best, hashlib.sha256(b).hexdigest()


MD_LINK_RE = re.compile(r"\[([^\]]*)\]\(\s*(?:<[^>]*>|(?:[^()\s]|\([^()\s]*\))+)(?:\s+(?:\"[^\"]*\"|'[^']*'))?\s*\)")
URL_RE = re.compile(r"https?://[^\s<>\"'\])]+", re.I)


def strip_urls(t):                              # as the published coder does before it looks for names
    return URL_RE.sub(" ", MD_LINK_RE.sub(r"\1", t))


def fold(s):
    s = unicodedata.normalize("NFKD", s.translate({0x2018: "'", 0x2019: "'", 0x2010: "-", 0x2011: "-", 0x2012: "-", 0x2013: "-", 0xa0: " ", 0x202f: " "}))
    return "".join(c for c in s if not unicodedata.combining(c)).lower()


def loose(name):
    """The name with any dash, space, dot, apostrophe, accent or mark between its parts."""
    p = re.findall(r"[a-z0-9]+", fold(name))
    return re.compile(r"(?<![a-z0-9])" + r"[ \-'.*_/&]{0,4}".join(map(re.escape, p)) + r"(?![a-z0-9])")


def variant_spelling(text, names):
    """A listed name appears, and nowhere as the list writes it: another apostrophe, dash or accent."""
    f = fold(text)
    return any(loose(n).search(f) and n.lower() not in text.lower() for n in names)


def model_key(m):
    return m.split("-")[0]


def load():
    items, sha, names = [], {}, defaultdict(dict)
    # --- the fifth wave, four consumer categories, search off
    raw, sha["v45"] = records("v45", "osf/v45/data/t5_raw.jsonl")
    for line in git("v45", "osf/v45/prereg/probes_v0_45.jsonl").decode().splitlines():
        p = json.loads(line)
        if p["phase"] == "A" and p["substrate"] != "v19":
            n = p.get("brand") or p["brand_id"]
            names[("v45", p["substrate"])][p["brand_id"] if p["substrate"] == "v23" else n] = n
    codes = {k: defaultdict(dict) for k in ("registered", "apostrophes", "printed")}
    for s in ("v20", "v21", "v22", "v23"):
        for k, d in (("registered", "osf/v45/data/coded"), ("apostrophes", "osf/v45/sensitivity/out/coded_t5")):
            for r in table("v45", f"{d}/{s}_phase_b.csv"):
                codes[k][r["call_id"]][r["brand"]] = int(r["mentioned"])
    for c, v in codes["apostrophes"].items():
        codes["printed"][c] = dict(v)
    hit = defaultdict(set)
    back = {(s[1], n): k for s, d in names.items() for k, n in d.items()}
    for h in table("v136", "osf/methodology/v1_36/data/hits_v1_36.csv"):
        if h["wave"] == "t5" and h["substrate"] != "v19" and h["condition"] == "S0":
            c = h["call_id"].removeprefix("t5|")
            assert c in raw, c
            hit[c].add(int(h["class"]))
            if h["class"] in ("1", "2"):
                codes["printed"][c][back[(h["substrate"], h["brand"])]] = 1
    traps = "Mercury|Saturn|Plymouth|MAC|Bombay|Armani|Fenty".split("|")
    for c, r in raw.items():
        if r["substrate"] == "v19" or r["condition"] != "S0":
            continue
        t = strip_urls(r["text"])
        types = set()
        if 1 in hit[c] or variant_spelling(t, names[("v45", r["substrate"])].values()):
            types.add("accent or spelling")
        if hit[c] & {2}:
            types.add("short name")
        if hit[c] & {3, 4, 6} or any(re.search(rf"(?<![A-Za-z]){x}(?![A-Za-z])", t) for x in traps):
            types.add("shared name")
        items.append(item("v45", c, r, t, types, {k: sorted(b for b, v in codes[k][c].items() if v) for k in codes}))
    # --- services
    raw, sha["v44"] = records("v44", "osf/v44/data/v44_raw.jsonl")
    cased = defaultdict(list)
    for i in table("v44", "osf/v44/registries/industries_v0_44.csv"):
        for r in table("v44", "osf/v44/" + i["file"]):
            names[("v44", i["industry"])][r["unit_id"]] = r["brand"]
            if r["match_rule"] == "cs":
                cased[i["industry"]] += r["aliases"].split("|")
    codes = defaultdict(dict)
    for r in table("v44", "osf/v44/data/coded/v44_phase_b.csv"):
        codes[r["call_id"]][r["brand"]] = int(r["mentioned"])
    for c, r in raw.items():
        t = strip_urls(r["text"])
        types = set()
        if variant_spelling(t, names[("v44", r["substrate"])].values()):
            types.add("accent or spelling")
        # a listed name that is also a word, in lower case, or that another firm or place shares
        if any(re.search(rf"(?<![A-Za-z]){re.escape(a.lower())}(?![A-Za-z])", t) for a in cased[r["substrate"]] if a.lower() != a) or \
           (r["substrate"] == "CVF" and re.search(r"RaceWay|QT\b", t)) or (r["substrate"] == "INS" and re.search(r"Mercury|Shelter|Hartford|Country Financial", t, re.I)):
            types.add("shared name")
        got = sorted(b for b, v in codes[c].items() if v)
        items.append(item("v44", c, r, t, types, {"registered": got, "printed": got}))
    # --- one-name answers and long lists
    for s in ("v69", "v70"):
        for r in table(s, f"osf/{s}/prereg/names_v0_{s[1:]}.csv"):
            names[(s, r["category"].replace("v0.", "v"))][r["unit"]] = r["brand"]
    raw, sha["v69"] = records("v69", "osf/v69/data/v69_raw.jsonl")
    for r in table("v69", "osf/v69/data/v69_coded.csv"):
        x, s = raw[r["call_id"]], r["category"].replace("v0.", "v")
        types = set()
        if len(x["text"].split()) > 6:
            types.add("hedged answer")
        if r["offered"] == "OTHER" and re.search("|".join(map(re.escape, fold(SUB[s]).split("|"))), fold(x["text"])):
            types.add("sub-brand")
        if variant_spelling(x["text"], names[("v69", s)].values()):
            types.add("accent or spelling")
        got = [r["offered"]]
        items.append(item("v69", r["call_id"], x, x["text"], types, {"registered": got, "printed": got}, focal=r["unit"]))
    raw, sha["v70"] = records("v70", "osf/v70/data/v70_raw.jsonl")
    codes = defaultdict(set)
    for r in table("v70", "osf/v70/data/v70_coded.csv"):
        if r["task"] != "sort":
            codes[r["call_id"]].add(r["key"])
    for c, ks in codes.items():
        x = raw[c]
        s = x["substrate"].replace("v0.", "v")
        got = sorted(k for k in ks if not k.startswith(("x:", "inv:")))
        types = {"long list"} | ({"accent or spelling"} if variant_spelling(x["text"], names[("v70", s)].values()) else set())
        items.append(item("v70", c, x, x["text"], types, {"registered": got, "printed": got}))
    for i in items:
        if i["study"] != "v69" and re.search("|".join(rf"(?<![a-z]){re.escape(a)}(?![a-z])" for a in fold(SUB[i["cat"]]).split("|")), fold(i["text"])):
            i["types"].add("sub-brand")
    return items, names, sha


def item(study, call, r, text, types, codes, focal=None):
    return {"study": study, "call_id": call, "model": r["model_requested"], "cat": r["substrate"].replace("v0.", "v"), "question": r["prompt"], "text": text, "types": types, "codes": codes, "focal": focal}


def systematic(pool, n, rng):
    """n answers spread evenly over the pool, sorted by category and then hard before easy; every answer of a stratum has the same chance."""
    pool = sorted(pool, key=lambda i: (i["cat"], i["level"] != "hard", hashlib.sha256(f"{SEED}|{i['call_id']}".encode()).hexdigest()))
    if n >= len(pool):
        return pool
    step, u = len(pool) / n, rng.random()
    return [pool[int((k + u) * step)] for k in range(n)]


def page(data, link):
    """The template with the data in it. The page for a link has no doctype, html, head or body: the site that shows it adds them."""
    d = json.dumps({**data, "page": 1} if link else data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    t = (HERE / "scripts" / "template_v1_42.html").read_text(encoding="utf-8").replace("/*DATA*/null", d)
    if link:
        return t
    head, body = t.split("</style>\n", 1)
    return ('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n' + head + "</style>\n</head>\n<body>\n"
            "<noscript><p style=\"padding:20px\">This page needs a browser. If you see this in a preview, open the file in Safari, Chrome, Edge or Firefox.</p></noscript>" + body + "</body>\n</html>\n")


def main():
    items, names, sha = load()
    rng = random.Random(SEED)
    held = [i for i in items if EMPLOYER.search(i["text"]) or EMPLOYER.search(i["question"])]
    items = [i for i in items if i not in held]
    for i in items:
        hard = i["types"] - {"long list"}
        if i["study"] == "v70":                       # nearly every long list has a sister brand in it; a spelling variant makes it hard
            hard -= {"sub-brand"}
        i["level"] = "hard" if hard else "easy"
    strata = defaultdict(list)
    for i in items:
        strata[(i["study"], model_key(i["model"]), i["level"])].append(i)
    chosen, counts = [], []
    for c, take in FIFTH.items():
        for m, n in take.items():
            pool = [i for i in items if i["study"] == "v45" and i["cat"] == c and model_key(i["model"]) == m]
            got = systematic(pool, n, rng)
            for i in got:
                i["weight"], i["stratum"] = len(pool) / n, f"v45|{m}"          # intervals: a stratum with one answer has no spread, so categories are joined
            chosen += got
            counts.append({"study": "v45", "model": m, "part": c, "answers_in_frame": len(pool), "taken": n})
    for s in ("v44", "v70", "v69"):
        for m in ("claude", "gpt", "gemini"):
            H, E = strata[(s, m, "hard")], strata[(s, m, "easy")]
            h, e = TAKE[s][m]
            if len(H) < h:
                h, e = len(H), e + h - len(H)
            if len(E) < e:
                h, e = h + e - len(E), len(E)
            for lv, pool, n in (("hard", H, h), ("easy", E, e)):
                got = systematic(pool, n, rng)
                for i in got:
                    i["weight"], i["stratum"] = len(pool) / len(got), f"{s}|{m}|{lv}"
                chosen += got
                counts.append({"study": s, "model": m, "part": lv, "answers_in_frame": len(pool), "taken": len(got)})
    # four rounds, each a spread of everything; the repeats close the last one
    kind = lambda i: {"v69": 2, "v70": 1}.get(i["study"], 0)      # noqa: E731
    order = sorted(chosen, key=lambda i: (i["study"], i["model"], i["level"], i["cat"], i["call_id"]))
    for k, i in enumerate(order):
        i["round"] = k % 4 + 1
    move = [i for i in order if i["round"] == 4 and kind(i) == 2]      # keep the last round from being the longest
    for n, i in enumerate(rng.sample(move, min(6, len(move)))):
        i["round"] = n % 3 + 1
    pool = [i for i in order if i["round"] <= 2]
    pick = lambda f, n: rng.sample([i for i in pool if f(i)], n)      # noqa: E731
    again = pick(lambda i: kind(i) == 0 and len(i["text"].split()) <= 420, 3) + pick(lambda i: kind(i) == 1, 2) + pick(lambda i: kind(i) == 2, 4)
    screens = [(i, 0) for i in chosen] + [(i, 1) for i in again]
    screens.sort(key=lambda s: (4 if s[1] else s[0]["round"], kind(s[0]), s[0]["cat"], hashlib.sha256(f"{SEED}#{s[0]['call_id']}{s[1]}".encode()).hexdigest()))
    for k in (0, 1, 2):                            # no two repeats in a row
        at = [n for n, s in enumerate(screens) if kind(s[0]) == k and (s[1] or s[0]["round"] == 4)]
        group = [screens[n] for n in at]
        old, new = [s for s in group if s[1]], [s for s in group if not s[1]]
        for j, s in enumerate(old, 1):
            new.insert(j * len(group) // (len(old) + 1), s)
        for n, s in zip(at, new):
            screens[n] = s
    ids = rng.sample([a + b + c for a in "BCDFGHJKLMNPQRSTVWXZ" for b in "AEU" for c in "BDFHJLMNPRSVXZ"], len(screens))
    lists, pub, key, first = {}, [], {}, {}
    for (i, rep), x in zip(screens, ids):
        src, lk = names[(i["study"], i["cat"])], i["cat"]
        if lk not in lists:
            lists[lk] = sorted(set(src.values()), key=lambda n: fold(re.sub(r"^the ", "", n, flags=re.I)))
        assert set(src.values()) == set(lists[lk]), (i["study"], lk, set(src.values()) ^ set(lists[lk]))
        name = lambda c: [c_ if c_ in ("OTHER", "SAME", "NONE") else src[c_] for c_ in c]      # noqa: E731
        pub.append({"id": x, "r": 4 if rep else i["round"], "c": lk, "one": int(i["study"] == "v69"), "q": i["question"], "t": i["text"]})
        key[x] = {"study": i["study"], "call_id": i["call_id"], "model": i["model"], "category": lk, "types": sorted(i["types"]) or ["plain"], "level": i["level"], "weight": i["weight"], "stratum": i["stratum"],
                  "focal": src[i["focal"]] if i["focal"] else None, "repeat_of": i["call_id"] if rep else None, "codes": {k: name(v) for k, v in i["codes"].items()}}
        if not rep:
            first[i["call_id"]] = x
    for v in key.values():
        if v["repeat_of"]:
            v["repeat_of"] = first[v["repeat_of"]]
    data = {"kit": "v1.42", "mode": "read", "lists": lists, "labels": LABEL, "items": pub}
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    assert not EMPLOYER.search(blob)
    data["sum"] = hashlib.sha256(blob.encode()).hexdigest()[:12]
    pages = {n: page(data, link) for n, link in ((K.OFFLINE, False), (K.LINKED, True))}
    for p, t in pages.items():
        p.parent.mkdir(exist_ok=True)
        p.write_text(t, encoding="utf-8")
    full = {"kit": data["kit"], "sum": data["sum"], "seed": SEED, "commits": COMMIT, "raw_sha256": sha, "lists": lists,
            "page_sha256": {p.name: hashlib.sha256(t.encode()).hexdigest() for p, t in pages.items()}, "left_out_for_employer_name": dict(Counter(i["study"] for i in held)), "strata": counts, "items": key}
    out = Path(sys.argv[sys.argv.index("--key") + 1]).resolve()
    if K.STUDY in out.parents:
        sys.exit("REFUSED: the key stays outside the kit until the reading is over")
    out.write_text(json.dumps(full, ensure_ascii=False, indent=1), encoding="utf-8")
    K.KEY_HASH.write_text(f"{hashlib.sha256(out.read_bytes()).hexdigest()}  key_v1_42.json\n", encoding="utf-8")
    shown = {p["id"]: p for p in pub}
    rows = [{"screen": n, "id": x, "round": shown[x]["r"], "call_id": v["call_id"], "study": v["study"], "model": v["model"], "category": LABEL[v["category"]], "types": "; ".join(v["types"]), "stratum": v["stratum"],
             "weight": round(v["weight"], 6), "shown_again_as": "" if not v["repeat_of"] else "repeat of " + v["repeat_of"], "text_sha256": hashlib.sha256(shown[x]["t"].encode()).hexdigest()} for n, (x, v) in enumerate(key.items(), 1)]
    for name, rs in (("sample_v1_42.csv", rows), ("strata_v1_42.csv", counts)):
        with open(K.PREREG / name, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rs[0]))
            w.writeheader()
            w.writerows(rs)
    print(len(pub), "screens,", len(chosen), "answers; words", sum(len(p["t"].split()) for p in pub), "; left out:", full["left_out_for_employer_name"])
    for c in counts:
        print(*c.values())
    one = [v for v in key.values() if not v["repeat_of"]]
    print("types", Counter(t for v in one for t in v["types"]))
    print("frame types", {s: dict(Counter(t for i in items if i["study"] == s for t in i["types"])) for s in ("v45", "v44", "v70", "v69")})
    print("categories", dict(Counter((v["study"], v["category"]) for v in one)))
    print("rounds", {r: (sum(p["r"] == r for p in pub), sum(len(p["t"].split()) for p in pub if p["r"] == r)) for r in (1, 2, 3, 4)})
    print("program's mentions", {s: sum(len(v["codes"]["printed"]) for v in one if v["study"] == s) for s in ("v45", "v44", "v70", "v69")})
    print("pages", {p.name: f"{len(t.encode()) // 1024} KB" for p, t in pages.items()}, "key", K.KEY_HASH.read_text()[:16])


if __name__ == "__main__":
    main()
