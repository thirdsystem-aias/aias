#!/usr/bin/env python3
"""Tests of the v0.67 texts and of the fill script, on made-up results only. Usage: test_v0_67.py SAMPLES_DIR WORK_DIR [--pdf]
SAMPLES_DIR holds made-up scorer outputs (NAME.json marked MADE_UP, NAME.without13.json). --pdf also builds the three-page report for every case."""
import copy
import itertools
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.dont_write_bytecode = True
sys.path[:0] = [str(HERE), str(ROOT / "scripts"), str(ROOT / "reports")]
import fill_v0_67 as F  # noqa: E402
import paper_texts_v0_67 as P  # noqa: E402
import texts_v0_67 as T  # noqa: E402
import values_v0_67 as V  # noqa: E402

SAM, WORK, PDF = Path(sys.argv[1]), Path(sys.argv[2]), "--pdf" in sys.argv
WORK.mkdir(parents=True, exist_ok=True)
N = [0]


def ok(c, m):
    N[0] += 1
    if not c:
        raise SystemExit("FAILED: " + m)


ld = lambda n: (json.loads((SAM / f"{n}.json").read_text()), json.loads((SAM / f"{n}.without13.json").read_text()))      # noqa: E731


def res(name, r, w, fast=True):
    a, b = WORK / f"{name}.json", WORK / f"{name}.without13.json"
    a.write_text(json.dumps(r)), b.write_text(json.dumps(w))
    return V.Result(a, b, fast=fast)


def texts(name, x):
    """All the words of one outcome, checked for what the registration asks for."""
    rep, e, pap = json.dumps([T.report(x), T.notes(x), T.DISC], ensure_ascii=False), T.site(x, "0" * 64), P.paper(x, "December 24, 2026")
    s, v = json.dumps(e, ensure_ascii=False), x.v
    F.lint("report", rep.replace("\ue001", "").replace("{statement}", "")), F.lint("site entry", s), F.lint("paper", pap.replace("@@PULLS@@", "three").replace("@@FIGURE@@", "f.pdf"), allow=("{-}",))
    ok(not re.search("Samsung|Cheil|Harman|McKinney|Iris", rep + s), name + ": the employer or a tie list in the report or on the site")
    ok(not re.search("Samsung", pap.split("# Declarations")[0]) and not re.search("Cheil|McKinney|Iris|Harman", pap), name + ": employer or tie list in the paper")
    ok("I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some may be in this study. My employer had no role in this research." in pap, name + ": the author's statement, word for word")
    ok("fame" in T.report(x)["standfirst"] and "fame" in P.abstract(x).lower() and "fame" in e["data"]["short"].lower(), name + ": fame named (Entry 5)")
    ok("Monaco" in rep and "Monaco" in pap, name + ": earlier work named")
    d = e["data"]
    ok(60 < len(d["found"]) <= 160, f"{name}: the list line has {len(d['found'])} characters: {d['found']}")
    ok(20 < len(d["topic"]) <= 140, f"{name}: topic {len(d['topic'])}")
    ok(len(d["title"]) <= 90, f"{name}: title {len(d['title'])}")
    part = re.split(r"(?<=[.?!])\s+(?=[A-Z])", d["short"])
    ok(2 <= len(part) <= 11 and len(d["short"].split()) <= 258, f"{name}: in short has {len(part)} sentences, {len(d['short'].split())} words")
    for p in part:
        ok(len(p.split()) <= 45, f"{name}: long sentence ({len(p.split())}): {p}")
    ok(not re.search("['\"]", d["found"] + d["short"] + d["topic"] + d["title"]), name + ": straight quotes on the site")
    for t, n in ((rep, "report"), (s, "site"), (pap, "paper")):
        ok(v["rho"] in t and v["p"] in t and v["rho_ci"] in t and (x.no_ci or v["p_ci"] in t), f"{name}: figures in the {n}")
        ok(v["t11"] in t and v["t13"] in t and v["w52"] in t, f"{name}: other readings in the {n}")
    if x.q2 in ("firm", "weak"):                                                # the flip point stands in the sentence of the pass
        want = v["flip"] if x.flip and x.flip <= .8 else "0.80"
        for t, n in ((T.q2(x), "report"), (P.q2(x), "paper"), (e["result"]["rows"][1]["value"], "site table"), (d["short"], "in short"), (d["found"], "list line")):
            ok(want in t, f"{name}: flip point missing in the {n}: {t}")
        if x.flip and x.flip <= .8:
            ok(re.search(rf"0\.\d\d+[^.]*(?:\.\d+[^.]*)*reliability of (?:sales of )?{re.escape(want)}", T.q2(x)) is not None, name + ": flip and pass in one sentence")
    if x.differ:                                                                # both windows wherever the result stands
        for t, n in ((T.report(x)["standfirst"], "standfirst"), (d["found"], "list line"), (d["short"], "in short"), (d["topic"], "topic"), (P.abstract(x), "abstract"), (T.report(x)["under"], "line under the chart")):
            ok(re.search("year|52 weeks", t) is not None, f"{name}: the other window is missing in the {n}")
    for r, n in ((x.t11, "11"), (x.t13, "13")):
        if r != x.q2:
            ok("differs from the result for all brands" in rep and "differs from the registered result" in pap, f"{name}: the reading without {n} points another way and the text hides it")
    if x.exp2:
        ok("no registered verdict" in rep and "EXPLORATORY" in s and "exploratory" in P.q2(x) and "Too few" in d["title"], name + ": exploratory label")
    if x.q2 == "ruled out":
        ok(v["u_ci"] in rep and v["u_ci"] in P.q2(x), name + ": uncorrected interval beside 'ruled out'")
    for k in V.GRID:
        ok(f"| {float(k):.2f} |" in pap, name + ": reliability " + k)
    (WORK / f"{name}.txt").write_text("\n\n".join([rep, s, pap]), encoding="utf-8")
    return x


ok([V.num(z) for z in (.398, .4, .4001, -.001, .1999, 0, .345, .333, -.0)] == ["0.398", "0.40", "0.4001", "\u22120.001", "0.1999", "0.00", "0.35", "0.33", "0.00"], "rounding near a bar")
cases = {}
for q1, q2 in itertools.product(T.Q1S, T.Q2S):                                  # the twelve registered outcomes, from scored made-up files
    n = f"{q1}__{q2.replace(' ', '_')}"
    x = V.Result(SAM / f"{n}.json", SAM / f"{n}.without13.json")                # reproduced in full by the locked scorer
    ok((x.q1, x.q2) == (q1, q2), n)
    cases[n] = texts(n, x)
cases["windows_differ"] = texts("windows_differ", V.Result(SAM / "windows_differ.json", SAM / "windows_differ.without13.json"))

# rare paths: the labels are set by hand on a made-up file, and the repeat of the scoring is skipped
LAB = "exploratory: too few complete units"
SET = {"firm": ("passed", "firm"), "weak": ("passed", "holds only if sales measure size well"), "ruled out": ("ruled out at 0.20", None), "inconclusive": ("inconclusive", None)}


def variant(name, base, f):
    r, w = (copy.deepcopy(z) for z in ld(base))
    f(r, w)
    cases[name] = texts(name, res(name, r, w))


def put(node, q):
    node["result"], node["grade"] = SET[q]


for q2 in T.Q2S:
    base = f"met__{q2.replace(' ', '_')}"
    for s in T.SHARES:
        variant(f"share_{T.SHARES.index(s)}_{q2}", base, lambda r, w, s=s: r["question_1_cars"].update(share_result=s))
    for o in T.Q2S:                                                             # every pair of windows, and every pair of readings without marked brands
        if o != q2:
            variant(f"win_{q2}_{o}", base, lambda r, w, o=o: put(r["secondary"]["search_over_52_weeks"]["beyond_size"], o))
            variant(f"tied11_{q2}_{o}", base, lambda r, w, o=o: put(r["secondary"]["without_agency_ties"]["beyond_size"], o))
            variant(f"tied13_{q2}_{o}", base, lambda r, w, o=o: put(w["question_2"], o))
            variant(f"all_{q2}_{o}", f"between__{q2.replace(' ', '_')}", lambda r, w, o=o: (put(r["secondary"]["search_over_52_weeks"]["beyond_size"], o), put(r["secondary"]["without_agency_ties"]["beyond_size"], o), put(w["question_2"], o),
                    r["question_1_cars"].update(label=LAB), r["question_2_all"].update(label=LAB), r["dropped_units"].extend(["CAR40", "CHN22"]), r["low_search_index"].update(CAR=["CAR40"], QSR=["CHN22", "CHN23"])))
    variant(f"few2_{q2}", base, lambda r, w: r["question_2_all"].update(label=LAB))
    variant(f"few1_{q2}", base, lambda r, w: r["question_1_cars"].update(label=LAB))
for f in (None, 1.0, .9, .8, .5):
    for q2 in ("firm", "weak"):
        variant(f"flip_{f}_{q2}", f"met__{q2}", lambda r, w, f=f: r["question_2_all"].update(above_zero_down_to_reliability=f))
variant("no_interval", "met__inconclusive", lambda r, w: r["question_2_all"].update(ci95=[None, None]))
variant("negative_size", "failed__inconclusive", lambda r, w: r["question_1_cars"].update(rho=-.31, ci95=[-.55, -.02]))
variant("negative_search", "failed__ruled_out", lambda r, w: r["question_2_all"].update(partial=-.4, ci95=[-.61, -.12]))
variant("bar_reached", "between__firm", lambda r, w: r["question_1_cars"].update(rho=.41, ci95=[-.02, .7]))
variant("near_the_bar", "between__inconclusive", lambda r, w: (r["question_1_cars"].update(rho=.1999, result="failed"), r["question_2_all"].update(partial=-.0021)))
variant("just_over_the_bar", "met__inconclusive", lambda r, w: (r["question_1_cars"].update(rho=.40004), r["question_2_all"].update(partial=.0004)))


def nothing(r, w):
    """Entry 8: the corrected partial has no value, in any reading of question 2."""
    for q in (r["question_2_all"], r["secondary"]["search_over_52_weeks"]["beyond_size"], r["secondary"]["without_agency_ties"]["beyond_size"], w["question_2"]):
        q.update(partial=None, ci95=[None, None], result="inconclusive", grade=None, above_zero_down_to_reliability=None)
    r["leave_one_out_partial"] = None
    r["all_units"]["search_and_size"] = .9154


r8, w8 = (copy.deepcopy(z) for z in ld("between__inconclusive"))
nothing(r8, w8)
x8 = res("no_value", r8, w8)
rep8, e8, pap8 = json.dumps(T.report(x8), ensure_ascii=False), T.site(x8, "0" * 64), P.paper(x8, "December 24, 2026")
for t8, n8 in ((rep8.replace("\ue001", ""), "report"), (json.dumps(e8, ensure_ascii=False), "site entry"), (pap8.replace("@@PULLS@@", "three").replace("@@FIGURE@@", "f.pdf"), "paper")):
    F.lint(n8, t8, allow=("{-}",))
    ok("neither for" in t8 and "0.92" in t8 and x8.v["all"] in t8 and "inconclusive" in t8.lower(), "no value: the plain account in the " + n8)
    ok(not re.search(r"no value \(95%|that could not be computed|Samsung" if n8 != "paper" else r"no value \(95%", t8), "no value: a broken phrase in the " + n8)
d8 = e8["data"]
ok(60 < len(d8["found"]) <= 160 and len(d8["topic"]) <= 140 and len(d8["title"]) <= 90 and len(T.TITLE_NONE_2) <= 90, "no value: lengths on the site")
p8 = re.split(r"(?<=[.?!])\s+(?=[A-Z])", d8["short"])
ok(len(p8) <= 11 and max(len(z.split()) for z in p8) <= 45, f"no value: in short, {len(p8)} sentences")
ok("BrandRank.AI" in rep8 and "BrandRank.AI" in json.dumps(e8, ensure_ascii=False) and "0.95" in rep8 and "questions pull apart" in rep8 and "0.80 for sales" in rep8 and "0.80 for sales" in json.dumps(e8, ensure_ascii=False), "no value: earlier work, the two assumptions and the June searches")
ok("Entries 8 and 9" in rep8 and "Entry 8" in pap8 and P.OLD_TEXT not in pap8, "no value: said to be written after the result")
print("text checks passed:", N[0], "over", len(cases), "cases")

# what must be refused
good, w13 = ld("met__firm")


def refused(name, f, expect, fast=False, **kw):
    r, w = copy.deepcopy(good), copy.deepcopy(w13)
    txt = f(r, w)
    a, b = WORK / "bad.json", WORK / "bad13.json"
    a.write_text(txt if isinstance(txt, str) else json.dumps(r)), b.write_text(json.dumps(w))
    try:
        V.Result(a, b, fast=fast, **kw)
    except V.Refused as e:
        ok(expect in str(e), f"{name}: refused for another reason: {e}")
        return
    except (KeyError, TypeError) as e:
        raise SystemExit(f"FAILED: {name}: crashed with {e!r}") from None
    raise SystemExit("FAILED: not refused: " + name)


unit = lambda r, u: next(z for z in r["unit_table"] if z["unit_id"] == u)      # noqa: E731
refused("made up, sent as real", lambda r, w: None, "MADE_UP", released=True, folder=WORK)
refused("no mark and not released", lambda r, w: r.pop("MADE_UP") and None, "unmarked")
refused("no mark, released, wrong place", lambda r, w: r.pop("MADE_UP") and None, "study folder", released=True, folder=WORK / "elsewhere")
refused("fast and real", lambda r, w: r.pop("MADE_UP") and None, "repeats the scoring", fast=True, released=True, folder=WORK)
refused("a missing part", lambda r, w: r.pop("secondary") and None, "no 'secondary'")
refused("a verdict typed by hand", lambda r, w: r["question_1_cars"].update(result="failed"), "question_1_cars")
refused("a figure typed by hand", lambda r, w: r["question_2_all"].update(partial=.61), "question_2_all")
refused("a figure in the unit table", lambda r, w: unit(r, "CAR01").update(inc_all=(round(unit(r, "CAR01")["inc_all"] * 108) - 9) / 108), "two halves")
refused("a search value in the unit table", lambda r, w: unit(r, "CAR01").update(search_4w=0.0, search_52w=0.0), "is not what the locked scorer")
refused("a naming rate that is no count", lambda r, w: unit(r, "CAR01").update(inc_all=.5001), "not a count")
refused("a missing naming rate", lambda r, w: unit(r, "CAR01").update(inc_all=None), "missing")
refused("a missing unit", lambda r, w: r["unit_table"].pop() and None, "96 units")
refused("another sales rank", lambda r, w: unit(r, "CAR05").update(size=-1.0), "registry")
r9, w9 = copy.deepcopy(r8), copy.deepcopy(w8)
r9["secondary"]["search_over_52_weeks"]["beyond_size"].update(partial=.1)
try:
    res("half_value", r9, w9)
    raise AssertionError("not refused: a mix of values without a figure")
except V.Refused as e:
    ok("write it by hand" in str(e), str(e))
refused("NaN", lambda r, w: json.dumps(r).replace('"partial": ' + json.dumps(good["question_2_all"]["partial"]), '"partial": NaN', 1), "NaN")
refused("a cut file", lambda r, w: json.dumps(r)[:-400], "not complete JSON")
refused("the other reading altered", lambda r, w: w["question_2"].update(partial=.1), "without 13")
refused("the other reading of another run", lambda r, w: w.update(ld("met__weak")[1]), "without 13")
r = subprocess.run([sys.executable, "-B", str(HERE / "fill_v0_67.py"), "--results", str(WORK / "bad.json"), "--without13", str(WORK / "nothing.json"), "--out", str(WORK / "none")], capture_output=True, text=True)
ok(r.returncode != 0 and "does not exist" in r.stderr and not (WORK / "none").exists(), "the script writes nothing when it refuses")
print("refusals passed; checks in all:", N[0])

if PDF:
    import build_brief_v0_67 as B
    for n, x in cases.items():
        B.build(x, WORK / "pdf" / n)
    print("reports built:", len(cases))
