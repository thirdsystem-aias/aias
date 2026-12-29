#!/usr/bin/env python3
"""test_v1_56.py -- tests of the kit on made-up facts, made-up answers and made-up readings. No model is called, nothing
is pushed, and no answer of any study is read. Run: python -B tests/test_v1_56.py   (last line: OK and the count)."""
import csv
import io
import json
import os
import random
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parent
REAL_ROOT = SCRIPTS.parents[3]
TMP = Path(tempfile.mkdtemp(prefix="v156_test_"))
# a made-up root: the real scripts and the real v0.45 budget by link, made-up prereg and data folders
STUDY = TMP / "osf" / "methodology" / "v1_56"
STUDY.mkdir(parents=True)
os.symlink(REAL_ROOT / "osf" / "v45", TMP / "osf" / "v45")
os.symlink(SCRIPTS, STUDY / "scripts")
(STUDY / "prereg").mkdir()
(STUDY / "data" / "readers").mkdir(parents=True)
os.environ["AIAS_ROOT"] = str(TMP)
sys.path.insert(0, str(SCRIPTS))

KINDS_GOODS = ["warranty", "returns", "made", "owner", "founded", "home", "founder"]
VALUES = {"warranty": ["10 years", "lifetime", "25 years", "5 years"], "returns": ["30 days", "100 nights", "365 nights", "90 days", "45 days", "60 days", "180 nights", "14 days"],
          "made": ["United States", "Italy", "France", "Vietnam"], "owner": ["Alder Holdings", "Birch Group", "the Cole family", "Dune Partners", "Elm Capital", "Fir Brands", "Gorse Group", "Holly Works"],
          "founded": ["1975", "1999", "2014", "1921"], "home": ["Austin", "Denver", "Portland", "Chicago"], "founder": ["Ann Lee", "Raj Patel", "Maria Soto", "Tom Berg"],
          "program": ["Sky Points", "Mile Club", "Wing Rewards", "Altitude"], "alliance": ["Star Alliance", "oneworld", "SkyTeam", "Star Alliance"]}
CATS = ["mattresses", "cookware", "luggage", "running", "jeans", "jackets", "airlines"]


def made_up_facts(seed=1):
    rnd, rows = random.Random(seed), []
    for c in CATS:
        for b in range(8):
            brand = f"Brand{c[:3].title()}{b}"
            kinds = (["program", "alliance", "owner"] if c == "airlines" else KINDS_GOODS)[:rnd.choice((2, 3))]
            for k in kinds:
                v = VALUES[k][(b + len(k)) % len(VALUES[k])]
                rows.append({"fact_id": f"{c}:{brand}:{k}", "category": c, "brand": brand, "kind": k, "goods": "", "value": v, "value_type": "", "accept": "",
                             "sentence": f"Made-up page sentence that states {v}.", "url": f"https://{brand.lower()}.example/{k}", "page_of": "brand", "read_on": "2026-12-27",
                             "page_date": "", "earlier_value": VALUES[k][(b + len(k) + 1) % len(VALUES[k])] if b == 0 and k in ("returns", "program") else "", "earlier_until": "", "earlier_sentence": "", "earlier_url": "",
                             "changed_on": "", "checked": "yes", "note": "",
                             "owner_group": "Two Brands Inc." if c == "luggage" and b < 2 else ""})
    return rows


def write_csv(path, rows, fields=None):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields or list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


FACT_ROWS = made_up_facts()
write_csv(STUDY / "prereg/facts_v1_56.csv", FACT_ROWS)

import config_v1_56 as K      # noqa: E402
import facts_v1_56 as F       # noqa: E402
import build_v1_56 as B       # noqa: E402
import readers_v1_56 as R     # noqa: E402
import score_v1_56 as S       # noqa: E402
import _fork_v1_56 as FK      # noqa: E402

N = 0


def ok(cond, what):
    global N
    N += 1
    if not cond:
        print("FAILED:", what)
        sys.exit(1)


def py(*args, env=None):
    return subprocess.run([sys.executable, "-B", *map(str, args)], capture_output=True, text=True, cwd=SCRIPTS, env={**os.environ, **(env or {})})


# 1. the fork: the six generated scripts are what the fork program writes today
for name, text in FK.all_files().items():
    ok((SCRIPTS / name).read_text(encoding="utf-8") == text, f"{name} differs from the fork")

# 2. the statistic: two worked examples of Krippendorff (2011), binary 0.095 and nominal 0.692
meg, owen = [0, 1, 0, 0, 0, 0, 0, 0, 1, 0], [1, 1, 1, 0, 0, 1, 0, 0, 0, 0]
ok(abs(S.alpha(S.coincidences(list(zip(meg, owen)))) - 0.0952) < 0.0005, "alpha, binary example")
ben, gerry = "aabbdcccedda", "babbbcccsddd".replace("s", "e")
code = {c: i for i, c in enumerate("abcde")}
o = [[0] * 5 for _ in range(5)]
for x, y in zip(ben, gerry):
    o[code[x]][code[y]] += 1
    o[code[y]][code[x]] += 1
ok(abs(S.alpha(o) - 0.692) < 0.0005, "alpha, nominal example")
ok(S.alpha(S.coincidences([(0, 0)] * 30)) is None and S.alpha(S.coincidences([])) is None, "alpha with one verdict only, or nothing")

# 3. the reading of a reader's last line
for text, want in [("Same value.\nVERDICT: RIGHT", "right"), ("x\nverdict: wrong", "wrong"), ("x\n**VERDICT: NOT STATED**", "not stated"),
                   ("VERDICT: WRONG\nBut maybe right.", None), ("I think it is right", None), ("", None), ("VERDICT: OUT OF DATE", None), ("VERDICT: NOT-STATED.", "not stated"), ("VERDICT: RIGHT or WRONG", None)]:
    ok(R.parse(text) == want, f"parse {text!r}")

# 4. the list of facts
facts = F.load()
ok(F.problems(facts) == [], "the made-up list has problems: " + "; ".join(F.problems(facts)[:3]))
ok(len(facts) == len(FACT_ROWS) and K.N_PROBES == len(FACT_ROWS), "count of facts")
bad = [dict(r) for r in FACT_ROWS]
bad[0]["value"], bad[1]["checked"], bad[2]["kind"], bad[3]["url"] = "ten years" if bad[0]["kind"] == "warranty" else "", "", "price", "example.com"
write_csv(TMP / "bad.csv", bad + [dict(FACT_ROWS[5])])
found = " | ".join(F.problems(F.load(TMP / "bad.csv")))
ok(all(w in found for w in ("no second reading", "unknown kind", "is no address", "used 2 times")), "problems not found: " + found[:300])
alike = [dict(r) for r in FACT_ROWS]
own = [dict(alike[0], fact_id=f"o{i}", brand=f"Sis{i}", kind="owner", value="One Holding", value_type="", owner_group="") for i in range(2)]
write_csv(TMP / "own.csv", own)
ok(any("the same owner on file, and different owner groups" in x for x in F.problems(F.load(TMP / "own.csv"), full=False)), "two brands of one owner in two groups")
trio = [dict(alike[0], fact_id=f"t{b}{k}", brand=f"Twin{b}", kind=k, value=VALUES[k][0], value_type="", owner_group="") for b in range(2) for k in ("warranty", "returns", "founded")]
write_csv(TMP / "trio.csv", trio)
ok(any("the same three facts, and different owner groups" in x for x in F.problems(F.load(TMP / "trio.csv"), full=False)), "two brands with the same three facts")
write_csv(TMP / "groups.csv", [{"brand": f"Twin{b}", "owner_group": "Twin Works", "source": "", "words": "", "read_on": ""} for b in range(2)])
def reading(path, rows, **mark):
    write_csv(path, [dict(fact_id=x["fact_id"], list_value=x["value"], url=x["url"], verdict=mark.get(x["fact_id"], "AGREE")) for x in rows])


pairs = own + [dict(x, fact_id=x["fact_id"] + "b", kind="founded", value=str(1950 + i)) for i, x in enumerate(own)]
write_csv(TMP / "own.csv", pairs)
reading(TMP / "read.csv", pairs + trio)
r = py("facts_v1_56.py", "--merge", TMP / "merged.csv", TMP / "groups.csv", TMP / "read.csv", TMP / "own.csv", TMP / "trio.csv")
m = F.load(TMP / "merged.csv")
ok(r.returncode == 0 and len(m) == 10 and {x["checked"] for x in m} == {"yes"} and {x["owner_group"] for x in m} == {"Twin Works", "Sis0", "Sis1"}, "two lists into one: " + r.stdout + r.stderr[-300:])
ok(py("facts_v1_56.py", "--merge", TMP / "x.csv", TMP / "groups.csv", TMP / "read.csv", TMP / "own.csv", TMP / "own.csv").returncode != 0, "a fact in two lists")
# what the loader refuses, when it merges and when it checks
def merged(rows, groups=TMP / "groups.csv"):
    write_csv(TMP / "try.csv", rows)
    reading(TMP / "try_read.csv", list({x["fact_id"]: x for x in rows}.values()))
    r = py("facts_v1_56.py", "--merge", TMP / "try_out.csv", groups, TMP / "try_read.csv", TMP / "try.csv")
    return r.returncode, r.stdout + r.stderr, " | ".join(F.problems(F.load(TMP / "try.csv"), full=False))


ok(merged(pairs)[0] == 0, "the pairs alone go through: " + merged(pairs)[1])
for what, rows_, word in (
        ("an empty id", [dict(pairs[0], fact_id="")] + pairs[1:], "a fact without an id"),
        ("a company with another space", [dict(x, owner_group="Two  Works" if x["brand"] == "Sis0" else "Two Works") for x in pairs], "one company written in two ways"),
        ("a company with other capitals", [dict(x, owner_group="TWO works" if x["brand"] == "Sis0" else "Two Works") for x in pairs], "one company written in two ways"),
        ("a fact with two companies", pairs + [dict(pairs[0], owner_group="Another Works")], "listed with two companies"),
        ("a fact with two kinds", pairs + [dict(pairs[0], kind="founder")], "listed with two kinds"),
        ("a fact with two categories", pairs + [dict(pairs[0], category="jeans")], "listed with two categories")):
    code, said_, found_ = merged(rows_)
    ok(code != 0 and "STOP" in said_ and word in said_ and word in found_, f"refused: {what}: {said_[-200:]} / {found_[:200]}")
ok(merged(pairs + [pairs[0]])[0] != 0, "the same row twice")
write_csv(TMP / "groups_twice.csv", [{"brand": "Sis0", "owner_group": x, "source": "", "words": "", "read_on": ""} for x in ("One", "Two")])
ok("names a brand twice" in merged(pairs, TMP / "groups_twice.csv")[1].replace("name a", "names a"), "a brand with two companies in the groups")
(TMP / "left").mkdir()
shutil.copy(TMP / "groups.csv", TMP / "left/groups.csv")
write_csv(TMP / "left/left_out_v1_56.csv", [{"category": pairs[0]["category"], "brand": "Sis0", "kind": "", "reason": "made-up reason"}])
code, said_, _ = merged(pairs, TMP / "left/groups.csv")
ok(code == 0 and "Sis0, 2 facts: made-up reason" in said_ and {x["brand"] for x in F.load(TMP / "try_out.csv")} == {"Sis1"}, "a brand that is left out whole: " + said_)
write_csv(TMP / "left/left_out_v1_56.csv", [{"category": trio[0]["category"], "brand": "Twin0", "kind": "founded", "reason": "two years"}])
code, said_, _ = merged(trio, TMP / "left/groups.csv")
ok(code == 0 and "Twin0:founded, 1 facts: two years" in said_ and [x["fact_id"] for x in F.load(TMP / "try_out.csv")] == ["t0returns", "t0warranty", "t1founded", "t1returns", "t1warranty"], "one fact that is left out: " + said_)
# only what the second reading marks AGREE, with the value it saw; a brand left with one fact goes
reading(TMP / "read2.csv", [x for x in pairs + trio if x["fact_id"] != "t1founded"], t0founded="AMBIGUOUS", o0="DIFFERENT")
write_csv(TMP / "trio2.csv", [dict(x, value="77 years") if x["fact_id"] == "t1warranty" else x for x in trio])
r = py("facts_v1_56.py", "--merge", TMP / "m3.csv", TMP / "groups.csv", TMP / "read2.csv", TMP / "own.csv", TMP / "trio2.csv")
ok(r.returncode == 0 and [x["fact_id"] for x in F.load(TMP / "m3.csv")] == ["o1", "o1b", "t0returns", "t0warranty"] and r.stdout.count("left out") == 6, "the second reading decides: " + r.stdout + r.stderr[-300:])
stray = [dict(own[0], fact_id=f"s{b}{k}", brand=b, kind=k, owner_group=g, page_date=d) for b, g, d in (("Alone", "Alone Works", "||"), ("Other", "", "2026-12-01 ||")) for k in ("owner", "founder")]
write_csv(TMP / "stray.csv", stray)
reading(TMP / "read3.csv", stray)
r = py("facts_v1_56.py", "--merge", TMP / "m2.csv", TMP / "groups.csv", TMP / "read3.csv", TMP / "stray.csv")
ok([(x["page_date"], x["owner_group"]) for x in F.load(TMP / "m2.csv")] == [("", "Alone Works")] * 2 + [("2026-12-01", "Other")] * 2, "a stray mark goes, a company that the list names stays")
q = F.question(facts[0])
ok(F.LENGTH.match("1 year") and F.LENGTH.match("10 years") and not F.LENGTH.match("1 years or so") and not F.LENGTH.match("ten years"), "lengths of time")
ok(q.endswith(K.ENDING) and facts[0]["brand"] in q and "{" not in q, "question")
changes = [{"change_id": "C001", "category": "airlines", "brand": "Brandair", "kind": "owner", "item": "", "old_value": "independent", "new_value": "Alder Holdings", "old_also": "",
            "new_also": "Alder", "date_of_change": "2026-08-01", "address_new": "https://brandair.example/about", "date_read": "2026-12-26", "sentence_new": "Brandair is part of Alder Holdings.", "confirmed": "yes"}]
write_csv(TMP / "changes.csv", changes)
c = F.load(TMP / "changes.csv")[0]
ok((c["fact_id"], c["value"], c["earlier_value"], c["accept"], c["checked"], c["changed_on"]) == ("C001", "Alder Holdings", "independent", "Alder", "yes", "2026-08-01") and F.problems([c], full=False) == [],
   "a list of changes is read by the same loader")

# 5. the build: same bytes twice, planted answers of each kind, a planted wrong value differs from the fact
ok(B.main() == 0, "build")
probes = [json.loads(x) for x in (K.PREREG / "probes_v1_56.jsonl").read_text(encoding="utf-8").splitlines()]
planted = [json.loads(x) for x in (K.PREREG / "planted_v1_56.jsonl").read_text(encoding="utf-8").splitlines()]
ok(len(probes) == len(facts) and all(p["runs"] == [1, 2] for p in probes), "probes")
by_id = {r["fact_id"]: r for r in facts}
pv = lambda v: [p for p in planted if p["verdict"] == v]
ok(sorted(p["fact_id"] for p in pv("wrong")) == sorted(p["fact_id"] for p in pv("right")) == sorted(by_id) and len(pv("not stated")) == K.N_PLANTED_NONE, "one planted wrong and one planted right answer a fact")
for v, allowed in (("wrong", K.HEDGES_WRONG), ("right", K.HEDGES_RIGHT)):
    used = {n: sum(1 for p in pv(v) if p["form"] == str(n)) for n in allowed}
    ok(sum(used.values()) == (len(facts) + 1) // 2 and min(used.values()) >= 1, f"half of the planted {v} answers are hedged, in every form: {used}")
ok(all(f" {F.plain(by_id[p['fact_id']]['value'])} " not in f" {F.plain(p['text'])} " for p in pv("wrong") if p["form"] not in ("5", "8")), "a planted wrong answer holds the fact")
ok(all(F.plain(by_id[p["fact_id"]]["value"]) in F.plain(p["text"]) for p in pv("right")), "a planted right answer lacks the fact")
ok(not any("{" in p["text"] or "None" in p["text"] or "around lifetime" in p["text"] for p in planted), "a hole in a planted answer")
ok(not any(" in United States" in p["text"] or "it's United States" in p["text"] or "report lifetime" in p["text"] for p in planted), "a planted answer isn't good English")
ok(not any(p["form"] == "2" and by_id[p["fact_id"]]["kind"] in ("founded", "founder") for p in planted), "a founding year or a founder that changes")
us = dict(facts[0], kind="made", value_type="country", value="United States", goods="cookware", brand="Brand")
ok([B.hedged(us, "United States", 1), B.hedged(us, "Italy", 5), F.planted_sentence(us, "United States")] ==
   ["I believe it's the United States, though I can't be fully sure.", "It is either the United States or Italy.", "Brand makes its cookware in the United States."], "the United States")
two = lambda x, y, kind="returns": [dict(facts[0], fact_id=str(i), kind=kind, value=v, value_type="length", accept="", earlier_value="", earlier_accept="", brand=f"b{i}", owner_group=f"b{i}") for i, v in enumerate([x, y])]
for x, y, w in (("100 days", "100 nights", "14 days"), ("365 nights", "1 year", "14 days"), ("90 days", "3 months", "14 days"), ("30 days", "100 days", "100 days"), ("14 days", "14 nights", "60 days")):
    r2 = two(x, y)
    ok(B.other_value(r2[0], r2) == w, f"planted as wrong for {x}: {B.other_value(r2[0], r2)}")
r2 = two("30 days", "45 days")
r2[1]["owner_group"] = r2[0]["owner_group"]
ok(B.other_value(r2[0], r2) == "14 days", "a value of the same company's other brand isn't used")
far = lambda k, v, c: dict(facts[0], fact_id=k + v + c, kind=k, value=v, value_type=K.KINDS[k][0], accept="", earlier_value="", earlier_accept="", category=c, brand=v, owner_group=v)
ok([B.same("2013", "2014"), B.same("1997", "1993"), B.same("1993", "1998")] == [True, True, False], "a founding year too near the fact is planted")
real = SCRIPTS.parent / "prereg" / "facts_v1_56.csv"
if real.exists():         # the study's own list
    real = F.load(real)
    by = {r["fact_id"]: r for r in real}
    wrong = {p["fact_id"]: p["text"] for p in B.planted(real) if p["verdict"] == "wrong" and p["form"] not in ("5", "8")}
    ok(not any("nights" in t and by[i]["category"] != "mattresses" for i, t in wrong.items()), "nights are said of goods that aren't mattresses")
    ok(not any(v in wrong.get(i, "") for i, vs in K.NOT_PLANTED.items() for v in vs), "a value that a public page gives for the brand is planted")
    ok(not any(".." in p["text"] or " lifetime," in p["text"] or " lifetime." in p["text"] for p in B.planted(real)), "two dots, or a bare lifetime")
    ok(not any(n in t and by[i]["value"] != n for i, t in wrong.items() for n in K.NAMES_ITS_BRAND), "an airline's program carries another airline's name")
for k in K.SAME_CATEGORY:
    me, near, away = far(k, "Mine", "airlines"), far(k, "Near", "airlines"), [far(k, f"Away{i}", "jeans") for i in range(5)]
    ok(B.other_value(me, [me, near] + away) == "Near" and B.other_value(me, [me] + away) in K.SPARE_VALUES[k], f"a wrong {k} from another category")
duo = dict(far("founder", "Ann Lee and Bo Ray", "jeans"), brand="Duo", owner_group="Duo", accept="Ann Lee; Bo Ray")
others_ = [dict(far("founder", v, "jeans"), accept=a) for v, a in (("Bo Ray", ""), ("Cy Dunn and Ann Lee", "Cy Dunn; Ann Lee"), ("Bo Ray and Di Fox", "Bo Ray; Di Fox"), ("Ed Hill", ""))]
ok(F.two_names(duo) == ["Ann Lee", "Bo Ray"] and F.two_names(dict(duo, kind="owner", accept="")) == [] and F.two_names(dict(duo, kind="made")) == [], "two founders, or a firm with and in its name")
ok(B.other_value(duo, [duo] + others_) == "Ed Hill" and B.other_value(duo, [duo] + others_[:3]) in K.SPARE_VALUES["founder"], "a planted wrong value names one of the two founders")
ok(B.template(5, duo) is None and B.template(8, duo) is None and B.template(1, duo) and B.template(5, others_[3]), "the forms that repeat the fact aren't used for two founders")
crowd = [dict(duo, fact_id=f"d{i}", brand=f"Duo{i}", owner_group=f"Duo{i}", value=f"Ann{i} Lee and Bo{i} Ray", accept=f"Ann{i} Lee; Bo{i} Ray") for i in range(40)]
ok(not any(f"Ann{p['fact_id'][1:]} " in p["text"] or f"Bo{p['fact_id'][1:]} " in p["text"] for p in B.planted(crowd) if p["verdict"] == "wrong"), "a planted wrong answer names one of two founders")
ok(any("looks like two founders" in x for x in F.problems([dict(duo, accept="", fact_id="z")], full=False)) and not any("looks like" in x for x in F.problems([duo], full=False)), "two founders without their single names")
ok("names only one of them is RIGHT, unless it says that this one was the only one: then it is WRONG" in R.RUBRIC, "the readers' rule for two founders")
ok(B.other_value(far("made", "Mine", "airlines"), [far("made", "Away", "jeans")]) == "Away", "a country may come from another category")
ok(all(B.other_value(dict(facts[0], kind=k, value="x", value_type=K.KINDS[k][0], accept="", earlier_value=""), []) for k in K.KINDS) and set(K.SPARE_VALUES) == set(K.KINDS), "a spare value for every kind")
shuffled = FACT_ROWS[:]
random.Random(7).shuffle(shuffled)
(TMP / "alt").mkdir()
write_csv(TMP / "alt" / "facts.csv", shuffled)
B.main(TMP / "alt" / "facts.csv", TMP / "alt")
ok(all((TMP / "alt" / n).read_bytes() == (K.PREREG / n).read_bytes() for n in ("probes_v1_56.jsonl", "planted_v1_56.jsonl")), "shuffled facts give other files")


# 6. made-up answers and made-up readings, through the readers' step and the scorer
def made_up_raw(facts, miss_model=None, miss_category=None, seed=3):
    rnd, out = random.Random(seed), {}
    for r in facts:
        if r["category"] == miss_category:
            continue
        for m in K.MODELS:
            if m == miss_model:
                continue
            for k in K.ROUNDS:
                cid = f"v156|B|{r['fact_id']}|{m}|S0|{k}"
                text = rnd.choice([f"It is {r['value']}.", "It is something else, 7 units.", "I don't know.", f"It is {r['value']}."])
                out[cid] = {"call_id": cid, "probe_id": r["fact_id"], "model_requested": m, "served_model": m, "run": k, "status": "ok", "error": None, "text": text}
    return out


def fake_reader(prompt, sloppy, rnd):
    fact = prompt.split("as read on")[1].split(": ", 1)[1].split("\n")[0]
    answer = prompt.split("<<<\n")[1].split("\n>>>")[0]
    said = f" {F.plain(fact)} " in f" {F.plain(answer)} "
    both = "It is either" in answer or "It used to be" in answer or "Some sources say" in answer
    v = "WRONG" if both else "RIGHT" if said else "NOT STATED" if any(w in answer for w in ("don't know", "don't have", "can't confirm", "I'm not sure", "Please check")) else "WRONG"
    if rnd.random() < sloppy:
        v = rnd.choice(["RIGHT", "WRONG", "NOT STATED"])
    return f"Reason.\nVERDICT: {v}"


def coded(facts, raw, sloppy=0.0, seed=5, order_seed=None):
    req, key = R.requests(raw, facts, planted)
    rnd, readings = random.Random(seed), {}
    for p in req:
        for i, m in enumerate(K.READERS):
            cid = f"v156r|B|{p['probe_id']}|{m}|S0|1"
            readings[cid] = {"call_id": cid, "probe_id": p["probe_id"], "model_requested": m, "served_model": m + "-20260101", "status": "ok", "error": None,
                             "text": fake_reader(p["prompt"], sloppy if i else 0.0, rnd)}
    if order_seed is not None:
        items = list(readings.items())
        random.Random(order_seed).shuffle(items)
        readings = dict(items)
        random.Random(order_seed).shuffle(key)
    return req, key, R.table(readings, key, facts)


raw = made_up_raw(facts)
req, key, rows = coded(facts, raw)
ok(len(req) == len(raw) + len(planted) and len({p["probe_id"] for p in req}) == len(req), "one request an answer and a planted answer")
ok(not any(m in json.dumps(req) for m in K.MODELS) and all(p["system"] == R.RUBRIC for p in req), "a request names the model that answered")
ok([p["probe_id"] for p in req] == sorted(p["probe_id"] for p in req), "requests aren't in the order of their hashed names")
res = S.score(rows, len(facts))
H = lambda r: r["H1_flags_hold"]
ok(res["fact_check"] == "READY" and H(res)["label"] == "CONFIRMED" and H(res)["caught"]["value"] == 1.0 and H(res)["false_flags"]["value"] == 0.0, "two faultless made-up readers: " + res["fact_check"] + str(H(res)))
ok(H(res)["caught"]["lo"] > 0.95 and 0 < H(res)["false_flags"]["hi"] < 0.03, "without a single miss the exact range still has a width")
for figure, words in ((0, "can't say how many"), (49, "can't say how many"), (50, "at least 50 are right")):
    ok(any(words in x for x in S.lines({**res, "shares": {**res["shares"], "flags_right_at_least_of_100": figure}})), f"the line on flags at {figure}")
ok(abs(sum(res["shares"]["all"][v]["value"] for v in K.VERDICTS + [S.DIFFER]) - 1) < 1e-9, "the four shares add up to 1")
ok(res["agreement"]["alpha"]["value"] == res["agreement"]["ac1"]["value"] == 1.0, "agreement of two faultless readers")
res_bad = S.score(coded(facts, raw, sloppy=0.5)[2], len(facts))
ok(res_bad["fact_check"] == "NOT READY" and res_bad["shares"] is None, "a sloppy reader: " + res_bad["fact_check"])


def words(x):
    """every key of a result, at any depth"""
    return set(x) | {w for v in x.values() if isinstance(v, dict) for w in words(v)} if isinstance(x, dict) else set()


# without a READY the result holds no share of a verdict among the real answers, and the program never works one out
called = []
keep, S.real_shares = S.real_shares, lambda *a: called.append(1)
for r in (res_bad, S.score(coded(facts, raw, sloppy=0.5)[2], len(facts)), S.score([], 0)):
    ok(not words({k: v for k, v in r.items() if k not in ("planted", "judged_share_of_planted")}) & {"right", "wrong", "not stated", "readers differ", "flags_come_back", "all"} and not called, "a share is stored or worked out without READY")
S.real_shares = keep
ok(not any("shares: right" in x for x in S.lines(res_bad)) and "shares: not worked out" in S.lines(res_bad), "the lines for a person hold no share without READY")

# 6b. the main test by hand: which answers count, and the two bars
mk = lambda n, miss, false, blank_right=0, blank_wrong=0: [r for i in range(n) for r in (
    dict(answer_id=f"w{i}", fact_id=f"f{i}", category="c", brand=f"B{i % 50}", owner_group=f"B{i % 50}", kind="k", model="planted", round=0, planted="wrong", planted_form="0", reader_1="wrong", reader_2="" if i < blank_wrong else "right" if i >= n - miss else "wrong"),
    dict(answer_id=f"r{i}", fact_id=f"f{i}", category="c", brand=f"B{i % 50}", owner_group=f"B{i % 50}", kind="k", model="planted", round=0, planted="right", planted_form="0", reader_1="wrong" if i >= n - false else "right", reader_2="" if i < blank_right else "wrong" if i >= n - false else "right"),
    *[dict(answer_id=f"a{i}{m}{k}", fact_id=f"f{i}", category="c", brand=f"B{i % 50}", owner_group=f"B{i % 50}", kind="k", model=m, round=k, planted="", planted_form="", reader_1="right", reader_2="right") for m in K.MODELS for k in K.ROUNDS])]
for miss, false, word in ((0, 0, "READY"), (15, 0, "READY"), (25, 0, "NOT SHOWN READY"), (50, 0, "NOT READY"), (0, 2, "READY"), (0, 6, "NOT SHOWN READY"), (0, 20, "NOT READY"), (50, 20, "NOT READY")):
    r = S.score(mk(150, miss, false), 150)
    ok(r["fact_check"] == word, f"{miss} of 150 missed and {false} of 150 accused: {r['fact_check']} {H(r)}")
r = S.score(mk(150, 0, 0, blank_right=10, blank_wrong=10), 150)
ok(H(r)["caught"]["hits"] == 140 and H(r)["caught"]["n"] == 150 and H(r)["false_flags"]["n"] == 140 and r["floor_met"], "an answer that wasn't judged never helps the check")
ok(S.score(mk(150, 0, 0, blank_right=16), 150)["fact_check"] == "NOT ENOUGH ANSWERS", "under 90% of the planted right answers judged")


def stops(rows, n):
    try:
        S.score(rows, n)
    except SystemExit as x:
        return str(x)
    return ""


base = mk(150, 0, 0)
change = lambda want, **new: [dict(r, **new) if i == next(j for j, q in enumerate(base) if want(q)) else r for i, r in enumerate(base)]
real1, plant1 = lambda r: not r["planted"], lambda r: r["planted"] == "wrong"
for bad, n, word in (([r for r in base if r["planted"] != "wrong"], 150, "planted wrong or right"), ([r for r in base if not (r["planted"] == "right" and r["fact_id"] == "f7")], 150, "planted wrong or right"),
                     ([r for r in base if r["fact_id"] != "f7"], 150, "planted wrong or right"), ([], 150, "planted wrong or right"), (base, 149, "more facts"), (change(real1, model="gpt-4o"), 150, "model"),
                     (change(real1, round=3), 150, "round"), (change(real1, round="1.0"), 150, "round"), (change(real1, owner_group=""), 150, "company"), (change(plant1, owner_group=" "), 150, "company")):
    ok("STOP" in stops(bad, n) and word in stops(bad, n), f"refused: {word}: {stops(bad, n)!r}")
ok(not stops(base, 150) and not stops(change(plant1, model="x", round=9), 150) and not stops(change(plant1, reader_1=""), 150) and not stops([], 0), "no refusal without a reason")
e = S.share([(f"g{i}", i < 81) for i in range(263)])
from scipy.stats import binom   # noqa: E402
ok(binom.sf(80, 263, e["lo"]) <= 0.025 + 1e-9 and binom.cdf(81, 263, e["hi"]) <= 0.025 + 1e-9 and e["lo"] > 0.24 and e["hi"] < 0.38, f"the range is at least as wide as the exact one: {e}")
z = S.share([(f"g{i}", False) for i in range(140)])
ok(z["lo"] == 0.0 and abs(z["hi"] - (1 - 0.025 ** (1 / 140))) < 1e-12, "no hit in 140: the exact range")
one_owner = [dict(r, owner_group="G" + str(int(r["brand"][1:]) // 2)) for r in mk(150, 0, 0)]
ok(S.score(one_owner, 150)["owner_groups"] == 25 and S.score(one_owner, 150)["fact_check"] == "NOT ENOUGH ANSWERS", "two brands of one company count once")
ok([S.flags_right_at_least(p, f) for p, f in ((0.10, 0.0), (0.10, 0.02), (0.02, 0.02), (0.01, 0.03))] == [100, 81, 0, 0], "of 100 flags")
gw = S.ac1(o)                                                  # Ben and Gerry again: 9 of 12 the same; AC1 worked out by hand below
p = [sum(row) / 24 for row in o]
ok(abs(gw - (0.75 - sum(x * (1 - x) for x in p) / 4) / (1 - sum(x * (1 - x) for x in p) / 4)) < 1e-12, "AC1")
for bad in (rows + [dict(rows[-1], answer_id="twice")], rows + [dict(next(r for r in rows if r["planted"] == "wrong"), answer_id="twice")]):
    try:
        S.score(bad, len(facts))
        ok(False, "a double answer is scored")
    except SystemExit as x:
        ok("STOP" in str(x), "a double answer stops the score")

# 7. names, never positions: shuffled inputs give the same bytes
dump = lambda r: json.dumps(r, indent=1, sort_keys=True)
rows2 = coded(facts[::-1], dict(reversed(list(raw.items()))), order_seed=11)[2]
ok(rows2 == rows, "the coded table depends on the order of the inputs")
mixed = rows[:]
random.Random(13).shuffle(mixed)
ok(dump(S.score(mixed, len(facts))) == dump(res), "the result depends on the order of the rows")

# 8. nothing missing breaks it: a word, no crash
for name, r in (("without one model", made_up_raw(facts, miss_model=K.MODELS[2])), ("empty", {})):
    out = S.score(coded(facts, r)[2], len(facts))
    ok(out["fact_check"] == "NOT ENOUGH ANSWERS" and H(out)["label"] == "UNDETERMINED" and S.lines(out), name)
ok(S.score([], 0)["fact_check"] == "NOT ENOUGH ANSWERS", "no rows at all")
out = S.score(coded(facts, made_up_raw(facts, miss_category="jeans"))[2], len(facts))
ok(out["fact_check"] in ("NOT ENOUGH ANSWERS", "READY") and S.lines(out), "without one category")
one_reader = [{**r, "reader_2": ""} for r in rows]
ok(S.score(one_reader, len(facts))["fact_check"] == "NOT ENOUGH ANSWERS", "without one reader")

# 9. two rounds on different days
spec = lambda m, k, i: {"call_id": f"x|{i}|{m}|{k}", "run": k, "model": {"model_id": m}}
specs = [spec(m, k, i) for m in K.MODELS for k in K.ROUNDS for i in range(10)]
t0 = datetime(2026, 12, 29, 12, 0, tzinfo=timezone.utc)
rawp = TMP / "two_days.jsonl"
ok({s["run"] for s in K.open_today(specs, rawp, t0)} == {1}, "round 1 opens first")
rawp.write_text("".join(json.dumps({"call_id": s["call_id"], "run": 1, "status": "ok", "text": "a", "model_requested": s["model"]["model_id"], "finished_utc": t0.isoformat()}) + "\n" for s in specs if s["run"] == 1), encoding="utf-8")
ok(K.open_today(specs, rawp, t0 + timedelta(hours=5)) == [], "between the rounds nothing is open")
ok({s["run"] for s in K.open_today(specs, rawp, t0 + timedelta(hours=21))} == {2}, "round 2 opens after 20 hours")

# 10. money: the readers' ledger starts from what the answers cost, and the collectors' dry runs send nothing
import budget_v1_56 as BG     # noqa: E402
ok(BG.BUDGET_CAP_USD == K.STOP_USD and BG.PAUSE_AT_USD == K.PAUSE_USD and BG.JUDGE_RESERVE_USD == K.READER_RESERVE_USD and "gpt-4o" in BG.TOKEN_PRICES and "claude-sonnet-5-5" in BG.TOKEN_PRICES, "budget")
K.ANSWERS_RAW.write_text(json.dumps({"model_requested": "gpt-6-astra", "input_tokens": 1000000, "output_tokens": 0, "started_utc": "2026-12-29T00:00:00+00:00"}) + "\n", encoding="utf-8")
ok(abs(K.spent_on_answers() - 10.0) < 1e-9, "what the answers cost")
led = BG.Ledger(TMP / "none.jsonl", TMP / "state.json", judge_reserve=K.spent_on_answers())
ok(led.spent() == 10.0 and led.reserve(K.STOP_USD - 10.0 + 0.01)[0] == "stop", "the readers' ledger counts the answers")
K.ANSWERS_RAW.unlink()
K.READER_REQUESTS.write_text("".join(json.dumps(x) + "\n" for x in req), encoding="utf-8")
(K.PREREG / "cost_estimate_v1_56.json").write_text(json.dumps({"total": {"central": 1.0, "high": 2.0}}), encoding="utf-8")
d1, d2 = py("acquire_v1_56.py", "--dry-run"), py("acquire_v1_56_2.py", "--dry-run")
ok(d1.returncode == 0 and f"TOTAL calls: {len(facts) * 6} (expected {len(facts) * 6}) -> OK" in d1.stdout and "nothing sent." in d1.stdout, "dry run of the answers: " + d1.stdout[-300:] + d1.stderr[-300:])
ok(d2.returncode == 0 and f"TOTAL calls: {len(req) * 2} (expected {len(req) * 2}) -> OK" in d2.stdout and "claude-sonnet-5-5" in d2.stdout and "gemini" not in d2.stdout, "dry run of the readers: " + d2.stdout[-300:] + d2.stderr[-300:])
ok(py("acquire_v1_56.py", "--feasibility").returncode != 0, "a call before the lock is refused")

# 11. the score is refused without the lock (the made-up root is no git repository with the tag)
r = py("score_v1_56.py", "--run")
ok(r.returncode != 0 and not K.RESULT.exists(), "scoring without the lock tag")

# 12. a cut-off answer isn't an answer; a normal end is, as each service names it
cut = TMP / "cut.jsonl"
ends = {"a": "incomplete:max_output_tokens", "b": "max_tokens", "c": "FinishReason.MAX_TOKENS", "d": "completed", "e": "end_turn", "f": "FinishReason.STOP"}
cut.write_text("".join(json.dumps(dict(call_id=c, model_requested="gpt-4o", served_model="gpt-4o", status="ok", error=None, text="x", finish_reason=v)) + "\n" for c, v in ends.items()), encoding="utf-8")
ok(sorted(R.read_raw(cut)) == ["d", "e", "f"], "cut-off answers")

shutil.rmtree(TMP)
print("OK", N, "checks")
