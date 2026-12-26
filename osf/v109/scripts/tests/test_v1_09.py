"""test_v1_09.py: tests of the kit on made-up answers. No real answer is read.

python3 test_v1_09.py WORK [quick]     WORK: an empty folder for the made-up files. quick: without the two long tests (shuffled rows, things missing)
"""
import csv
import io
import json
import shutil
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import config_v1_09 as K       # noqa: E402
import core_v1_09 as C         # noqa: E402
import inputs_v1_09 as I       # noqa: E402
import read_v1_09 as R         # noqa: E402
import score_v1_09 as S        # noqa: E402
import make_files_v1_09 as M   # noqa: E402

DONE = []


def ok(name, cond, detail=""):
    if not cond:
        sys.exit(f"FAILED: {name} {detail}")
    DONE.append(name)
    print("ok  ", name, detail)


def t_chances():
    rng = np.random.default_rng(109)
    worst = 0.0
    for w in (np.ones(9), np.array([21.1, 19.8, 19.2, 17.1, 8.5, 4.6, 3.9, 2.1, 0.8, 0.5]), np.exp(-np.arange(25) / 4.0), np.array([1e6, 5, 4, 3, 2, 1, 1, 1.0])):
        n = len(w)
        P = C.chances(w, list(range(n + 1)))
        ok("no name, nobody; as many names as brands, everybody", bool(np.all(P[0] == 0) and np.all(P[n] == 1)))
        ok("with one name a brand's chance is its share", bool(np.allclose(P[1], w / w.sum(), atol=1e-9)))
        ok("the chances of k names add up to k", all(abs(P[k].sum() - k) < 1e-6 for k in range(n + 1)))
        ok("more names, never a smaller chance", bool(np.all(np.diff(P, axis=0) >= -1e-9)))
        for k in (2, 4):
            N = 200000
            keys = np.log(w / w.sum())[None, :] + rng.gumbel(size=(N, n))
            sim = np.bincount(np.argpartition(-keys, k - 1, axis=1)[:, :k].ravel(), minlength=n) / N
            se = np.sqrt(np.maximum(P[k] * (1 - P[k]), 1e-12) / N)
            worst = max(worst, float((np.abs(P[k] - sim) / se).max()))
    ok("the chances agree with 200,000 draws of the lottery", worst < 4.5, f"(largest gap {worst:.2f} standard errors)")
    s = np.array([21.1, 19.8, 19.2, 17.1, 8.5, 4.6, 3.9, 2.1, 0.8, 0.5]) / 97.6
    for true in (0.0, 0.6, 1.0, 1.7):
        kc = {0: 3, 2: 30, 4: 50, 5: 20, 10: 2}
        th, bound = C.exponent([(s, C.expected(s, kc, true), kc)])
        ok("the exponent finds the power the answers were made with", abs(th - true) < 1e-4 and not bound, f"({true} -> {th:.5f})")
    ok("answers that name nobody or everybody give no exponent", C.exponent([(s, np.zeros(10), {0: 5, 10: 5})]) == (None, False))


def t_short_names():
    cases = [("We like United for long trips.", "United", True), ("Flights within the United States are covered.", "United", False), ("The United Kingdom is far.", "United", False),
             ("- American\n- Delta", "American", True), ("Most North American carriers fly there.", "American", False), ("An American airline may suit you.", "American", False),
             ("Asian-American travelers", "American", False), ("Pay with American Express.", "American", False), ("American is the largest.", "American", True),
             ("Fares are lower in the Southwest region.", "Southwest", False), ("Southwest has two free bags.", "Southwest", True), ("Southwest US routes", "Southwest", False),
             ("Several of them fly to Alaska in summer.", "Alaska", False), ("Alaska has a good program.", "Alaska", True), ("1. Alaska", "Alaska", True),
             ("Delta, Frontier and Breeze", "Frontier", True), ("the Delta region", "Delta", True),
             ("United's fares are fair.", "United", True), ("(Delta) is a safe pick.", "Delta", True), ("American and United both fly there.", "American", True),
             ("American and United both fly there.", "United", True), ("**Southwest** has two free bags.", "Southwest", True),
             ("In Alaska, two airlines lead.", "Alaska", False), ("The American Southwest is well served.", "American", False), ("The American Southwest is well served.", "Southwest", False)]
    for text, alias, want in cases:
        ok("short airline names", R.short_name_counts(alias, text, text.index(alias)) is want, f"({text!r}: {alias} counts: {want})")
    ok("a wrong offset never counts", R.short_name_counts("United", "We like United.", 3) is False)


def load(folder):
    return S.from_folder(folder)


def shuffled(files, rng):
    """The same files with the rows of every table and every list of lines in another order."""
    out = {}
    for k, v in files.items():
        if k in ("v93_counts", "v95_result"):
            d = json.loads(v)                           # one JSON object each: the keys in another order
            out[k] = json.dumps({x: d[x] for x in reversed(list(d))})
        elif k == "v40_probes":
            d = json.loads(v)
            d["probes"] = [d["probes"][i] for i in rng.permutation(len(d["probes"]))]
            out[k] = json.dumps(d)
        else:
            lines = v.splitlines()
            head, body = ([], lines) if k.endswith("_probes") or k == "v40_raw" else ([lines[0]], lines[1:])
            out[k] = "\n".join(head + [body[i] for i in rng.permutation(len(body))]) + "\n"
    return out


def without(files, what):
    """The same files without one model, one category of each study, or with one answer file left empty."""
    out = dict(files)

    def keep(key, test):
        rows = list(csv.DictReader(io.StringIO(files[key])))
        b = io.StringIO()
        w = csv.DictWriter(b, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(r for r in rows if test(r))
        out[key] = b.getvalue()
    if what == "model":
        keep("v40_answers", lambda r: r["slot"] != "M3")
        keep("v40_mentions", lambda r: r["slot"] != "M3")
        for key in ("v71_coded", "v72_coded", "v73_coded", "v44_phase_b"):
            keep(key, lambda r: r["model"] != M.MODELS[1])
    elif what == "category":
        keep("v40_answers", lambda r: r["category"] != "bank")
        keep("v72_coded", lambda r: r["category"] != "vodka")
        keep("v73_coded", lambda r: r["category"] not in ("airlines", "stores"))
        keep("v44_phase_b", lambda r: r["substrate"] != "INS")
        first = sorted({r["city"] for r in csv.DictReader(io.StringIO(files["v71_coded"])) if r["city"]})[:20]
        keep("v71_coded", lambda r: r["city"] not in first)
    else:
        out[what] = files[what].splitlines()[0] + "\n" if what != "v40_raw" else ""
    return out


def texts(files, full=True):
    out, figs, by_id = S.run(files, full)
    return json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False), out


def t_end_to_end(work, quick):
    folder = Path(work) / "files"
    if folder.exists():
        shutil.rmtree(folder)
    truth = M.make(folder, 7, 1.0)
    files = load(folder)
    ok("one made-up file for every pinned input", set(files) == set(json.loads(K.INPUTS.read_text())["files"]))
    one, out = texts(files, full=not quick)
    A = out["blocks"]["A"]["by_group"]
    for gid in ("airlines_nov", "banks_nov"):
        got = {r["brand"]: r["answers_naming"] for r in A[gid]["rows"] if r["answers_naming"]}
        ok(f"{gid}: every brand's count is the count of the generator", got == truth[gid]["main"])
    for reading in ("full", "short"):
        ok(f"airlines, {reading} reading: the number of mentions is the generator's", out["blocks"]["A"]["airlines_nov_other_readings"][reading]["mentions"] == sum(truth["airlines_nov"][reading].values()))
    ok("a bare TD is never counted, and the rows passed over are printed", A["banks_nov"]["rows_not_counted"] == {"a bare TD": truth["bare_td_rows"]} and truth["bare_td_rows"] > 0)
    ok("search-on answers, the extra model and status questions are not read", A["airlines_nov"]["answers"] == 432 and A["banks_nov"]["answers"] == 432)
    ok("block A has three groups and no average", out["blocks"]["A"]["groups"] == 3 and out["blocks"]["A"]["average"] is None)
    ok("no brand of a study that promised it is printed alone", all("best_seller" not in r and "rows" not in r for b in "BC" for r in out["blocks"][b]["by_group"].values()) and "best_seller" not in A["airlines_dec"])
    ok("a city is used or left out by its deposits alone", all(("under" in why or "fewer than" in why) for i, why in out["left_out"].items() if i.startswith("city_")))
    words = " ".join(x for x in out["sentences"] if x not in (S.C1, S.C3, S.C5)).lower()
    banned = ("confirmed", "falsified", "undetermined", "marginal", "significant", "amplif", "flatten", "proves", "predict", "more than its share", "less than its share", "prefers", "favors")
    ok("no verdict word in any sentence that carries a figure", not any(w in words for w in banned), f"({[w for w in banned if w in words]})")
    ok("the sentences name no verdict", out["verdict"].startswith("none"))
    if quick:
        return
    rng = np.random.default_rng(5)
    two, _ = texts(shuffled(files, rng))
    ok("rows of every input file in another order: the result is the same, byte for byte", one == two, f"({len(one)} bytes)")
    for what in ("model", "category") + tuple(I.ANSWERS):
        try:
            _, o = texts(without(files, what), full=False)
            ok(f"without {what}: figures or a plain word, no crash", isinstance(o["sentences"], list) and len(o["sentences"]) >= 5, f"({sum(len(b['by_group']) for b in o['blocks'].values())} groups used, {len(o['left_out'])} left out)")
        except SystemExit as e:
            ok(f"without {what}: a plain refusal, no crash", str(e).startswith("REFUSED"), f"({e})")
    _, o = texts({k: (v.splitlines()[0] + "\n" if k in I.ANSWERS and k != "v40_raw" else "" if k == "v40_raw" else v) for k, v in files.items()}, full=False)
    ok("every answer file empty: every group is left out in words", all(not b["by_group"] for b in o["blocks"].values()), f"({len(o['left_out'])} left out)")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    t_chances()
    t_short_names()
    t_end_to_end(a[0], "quick" in a[1:])
    print(f"ALL {len(DONE)} CHECKS PASSED" + (" (quick: the two long tests were not run)" if "quick" in a[1:] else ""))
