#!/usr/bin/env python3
"""Search interest for the brand-size study (registration sections 4 and 5). Forked from the v0.43 kit.

  dry-run              prints the plan and the request counts; sends nothing (the default)
  account              reads the remaining SerpApi allowance (free call, not counted) and names the design
  terms                topic look-up for units without an archived term
  remove               takes out a topic that denotes something else (before the sizing pull only)
  size                 one sizing pull in alphabetical bundles; fixes the main bundles
  pull --n 1|2|3       main pulls, at least 24 hours apart
  table --pulls N      writes data/search_interest.csv from N stored pulls

Everything that sends a request is refused until the tag is on origin, the anchor file exists and the
locked files match the manifest (score_brand_size.guard). `--mock DIR` replaces the network in tests.
"""
import argparse
import csv
import datetime as dt
import hashlib
import json
import os
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import score_brand_size as S  # noqa: E402
import trends_common_v0_43 as tc  # noqa: E402

HERE = S.HERE
API, ACCOUNT = "https://serpapi.com/search.json", "https://serpapi.com/account.json"
RANGE = (dt.date(2025, 12, 7), dt.date(2026, 12, 5))     # 52 whole weeks, Sunday to Saturday
WAVE_E = dt.date(2026, 12, 5)                            # the four weeks November 8 to December 5
ALL_WINDOWS = [WAVE_E - dt.timedelta(days=28 * i) for i in range(13)]
CATS = ("CAR", "QSR")
# A maker type for cars, a restaurant type for chains; GENERAL types alone are enough only for clear names.
SECTOR = {"CAR": re.compile(r"automaker|carmaker|\b(auto\w*|car|vehicle|motor|truck)\b.*\b(make|maker|manufacturer|company|"
                            r"corporation|brand|marque|division)\b", re.I),
          "QSR": re.compile(r"restaurant|fast[- ]food|coffeehouse|coffee ?shop|\b(food|coffee|pizza|sandwich|pretzel|"
                            r"doughnut|donut|cookie|bakery|smoothie)\b.*\b(chain|company|franchise|brand)\b", re.I)}
GENERAL = re.compile(r"\b(company|corporation|manufacturer|brand|chain|franchise|business)\b", re.I)
LOOKUP = {"Checkers/Rally's": "Checkers", "Church's Chicken": "Church's"}     # name sent in the first look-up
# Names that also mean other things. They need a maker or restaurant type, get one second look-up under the
# locked name given here, and are left out if that fails too. The bare word is never searched.
AMBIGUOUS = {"Ram": "Ram Trucks", "Lincoln": "Lincoln Motor Company", "Dodge": "Dodge automobiles",
             "Genesis": "Genesis Motor", "Mini": "MINI car make", "Lotus": "Lotus Cars", "Fiat": "Fiat Automobiles",
             "Mitsubishi": "Mitsubishi Motors", "McLaren": "McLaren Automotive",
             "Chipotle": "Chipotle Mexican Grill", "Subway": "Subway restaurant",
             "Jack in the Box": "Jack in the Box restaurant", "Five Guys": "Five Guys Burgers and Fries",
             "Freddy's": "Freddy's Frozen Custard", "Cava": "Cava restaurant", "Domino's": "Domino's Pizza",
             "Sonic Drive-In": "Sonic restaurant", "Checkers/Rally's": "Checkers and Rally's"}
ARCHIVED_TERMS_SHA = "2e83420f2c693f394aa4cea5003c6b3a29545a7a732fcf6c12e482e27952bb56"
ATTEMPTS, SPARE, SNAPSHOT = 3, 10, 28
EMPTY = "returned any results"                          # Google's answer when no term has enough searches


class Refused(Exception):
    pass


class Failed(Exception):
    pass


# ------------------------------------------------------------- plan
def n_bundles(n):
    return 1 + max(0, -(-(n - 5) // 4))


def plan(units):
    lookups = sum(1 for u in units if not archived(u))
    second = sum(1 for u in units if not archived(u) and u["brand"] in AMBIGUOUS)
    b = sum(n_bundles(sum(u["category"] == c for u in units)) for c in CATS)
    return {"lookups": lookups, "second_lookups_at_most": second, "bundles_per_pull": b,
            "requests": {f"{k} main pull(s)": lookups + b * (1 + k) for k in (3, 2, 1)}}


def needed(p, k, reserve=True):
    return p["requests"][f"{k} main pull(s)"] + p["second_lookups_at_most"] + SPARE + (SNAPSHOT if reserve else 0)


def choose_design(left, p, reserve_snapshot=True):
    """The largest number of main pulls whose requests, second look-ups, spare and snapshot reserve fit."""
    return next((k for k in (3, 2, 1) if left >= needed(p, k, reserve_snapshot)), 0)


# ------------------------------------------------------------- terms
def archived(u):
    return u["category"] == "CAR" and u["scored_before"] == "1"


def choose_topic(brand, asked, suggestions, cat):
    """The suggestion to use, or None. `asked` is the name that was sent.

    A suggestion counts if its title begins with the brand's look-up name or with `asked`, and its type is a
    maker (cars) or restaurant (chains) type. A general type such as "Company" also counts for a clear name, and
    for an ambiguous name when the title equals the locked second name. Order of preference: sector type with an
    equal title, sector type, general type with an equal title, general type; then the order Google returned.
    """
    n = tc.normalise
    names = {n(asked)} | ({n(LOOKUP.get(brand, brand))})
    best = None
    for i, s in enumerate(suggestions or []):
        title, typ = n(s.get("title", "")), s.get("type") or ""
        if not s.get("mid") or not any(title.startswith(x) for x in names):
            continue
        equal = title in names
        if SECTOR[cat].search(typ):
            key = (0 if equal else 1, i)
        elif GENERAL.search(typ) and (brand not in AMBIGUOUS or title == n(AMBIGUOUS[brand])):
            key = (2 if equal else 3, i)
        else:
            continue
        if best is None or key < best[0]:
            best = (key, s)
    return best[1] if best else None


def settle(brand, found):
    """(term, kind, suggestion): the topic, else the plain name for a clear name, else nothing."""
    if found:
        return found["mid"], "topic", found
    return (None, "none", None) if brand in AMBIGUOUS else (brand, "plain", None)


# ------------------------------------------------------------- network or mock
def send(params, a):
    if a.mock:
        return mock(params, Path(a.mock))
    import requests
    try:
        r = requests.get(API, params=dict(params, api_key=os.environ["SERPAPI_KEY"]), timeout=90)
        js = r.json()
    except Exception as e:
        return None, type(e).__name__          # never the message: it can hold the address with the key
    finally:
        time.sleep(a.sleep)
    if r.status_code == 200 and EMPTY in str(js.get("error")):
        return js, None
    if r.status_code != 200 or js.get("error"):
        return None, f"HTTP {r.status_code}: {js.get('error')}"
    return js, None


def mock(params, d):
    """Simulated answers. sim.json gives the volume of each term; fail.json, if present, lists requests that fail."""
    sim = json.loads((d / "sim.json").read_text())
    with open(d / "log.txt", "a") as fh:
        fh.write(params["engine"] + "\n")
    fail = json.loads((d / "fail.json").read_text()) if (d / "fail.json").exists() else []
    if params["q"] in fail or "*" in fail:
        return None, "HTTP 503: simulated"
    if params["engine"] == "google_trends_autocomplete":
        n = params["q"]
        real = {"mid": "/m/" + hashlib.sha1(n.encode()).hexdigest()[:6], "title": n, "type": "Car make and restaurant"}
        return {"suggestions": [{"mid": "/m/x", "title": n, "type": "Animal"}, real]}, None
    a, b = (dt.date.fromisoformat(x) for x in params["date"].split())
    terms, weeks = params["q"].split(","), [a + dt.timedelta(days=7 * i) for i in range((b - a).days // 7 + 1)]
    v = [sim[t] for t in terms]
    m = max(v)
    if not m:
        return {"error": "Google Trends hasn't returned any results for this query."}, None
    return {"interest_over_time": {"timeline_data": [
        {"timestamp": str(int(dt.datetime(w.year, w.month, w.day, tzinfo=dt.timezone.utc).timestamp())),
         "values": [{"query": t, "extracted_value": round(100 * x / m)} for t, x in zip(terms, v)]} for w in weeks]}}, None


def now(a):
    return dt.datetime.fromisoformat(a.now) if a.now else dt.datetime.now(dt.timezone.utc)


def rd(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def wr(o, p):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_text(json.dumps(o, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def by_cat(units, c):
    return [u for u in units if u["category"] == c]


# ------------------------------------------------------------- steps
def allowance():
    import requests
    try:
        return requests.get(ACCOUNT, params={"api_key": os.environ["SERPAPI_KEY"]}, timeout=60).json()
    except Exception as e:
        raise Failed("the allowance could not be read: " + type(e).__name__)


def cmd_account(a, units):
    js = allowance()
    print({k: js.get(k) for k in ("plan_name", "searches_per_month", "plan_searches_left", "total_searches_left",
                                  "this_month_usage", "account_rate_limit_per_hour")})
    report_design(js.get("total_searches_left") or 0, units, not a.no_snapshot_reserve)


def report_design(left, units, reserve):
    p = plan(units)
    k = choose_design(left, p, reserve)
    print("needed for 3, 2, 1 pulls:", [needed(p, i, reserve) for i in (3, 2, 1)], "| allowance", left, "|",
          f"use {k} main pull(s)" if k else "too little left: wait for the renewal")


def check_left(a, n):
    """Before a step: stop if the allowance does not cover it and the snapshot reserve."""
    if a.mock:
        return
    left = allowance().get("total_searches_left") or 0
    keep = 0 if a.no_snapshot_reserve else SNAPSHOT
    if left < n + keep:
        raise Refused(f"{left} searches left; this step needs {n} and {keep} are kept for the snapshot")


def cmd_terms(a, units):
    path = Path(a.data) / "terms.json"
    st = rd(path) if path.exists() else {}
    if not a.archived_terms:
        raise Refused("--archived-terms is needed")
    if not a.mock and hashlib.sha256(Path(a.archived_terms).read_bytes()).hexdigest() != ARCHIVED_TERMS_SHA:
        raise Refused("--archived-terms is not the locked v0.43 term file")
    old = rd(a.archived_terms)["chosen"]
    check_left(a, sum(1 for u in units if u["unit_id"] not in st and not archived(u)))
    waiting = 0
    for u in units:
        i, b = u["unit_id"], u["brand"]
        if "term" in st.get(i, {}):
            continue
        if archived(u):
            o = old["v0.22|" + b]
            st[i] = {"term": o["term"], "kind": o["kind"], "source": "v0.43"}
            continue
        rec = st.get(i, {"asked": {}, "failed_runs": 0})
        found, failed = None, False
        for q in dict.fromkeys(x for x in (LOOKUP.get(b, b), AMBIGUOUS.get(b)) if x):
            if q not in rec["asked"]:
                for _ in range(ATTEMPTS):
                    js, err = send({"engine": "google_trends_autocomplete", "q": q}, a)
                    if err is None:
                        rec["asked"][q] = js.get("suggestions") or []
                        break
                else:
                    failed = True
                    continue
            found = choose_topic(b, q, rec["asked"][q], u["category"])
            if found:
                break
        if failed and not found:
            rec["failed_runs"] += 1
        if found or not failed or rec["failed_runs"] >= 2:      # a second failed run settles it by the rule
            rec["term"], rec["kind"], rec["suggestion"] = settle(b, found)
            rec["source"] = "new"
        else:
            waiting += 1
        st[i] = rec
        wr(st, path)
    wr(st, path)
    kinds = [v.get("kind") for v in st.values()]
    print("terms:", {k: kinds.count(k) for k in ("topic", "plain", "none")}, "| to run again:", waiting)
    if waiting:
        raise Failed(f"{waiting} look-up(s) failed; run this step once more")


def cmd_remove(a, units):
    """Only for a topic whose title or type names a single model, another product, a place or a person."""
    if (Path(a.data) / "bundles.json").exists() or (Path(a.data) / "raw").exists():
        raise Refused("volumes have been requested; no term can be removed any more")
    path = Path(a.data) / "terms.json"
    st = rd(path)
    if not a.unit or not a.reason or st.get(a.unit, {}).get("kind") != "topic":
        raise Refused("--unit (with a topic) and --reason are needed")
    st[a.unit].update(kind="none", removed_topic=st[a.unit]["term"], term=None, reason=a.reason)
    wr(st, path)
    print("removed:", a.unit, a.reason)


def zeros(n):
    w = [RANGE[0] + dt.timedelta(days=7 * i) for i in range(52)]
    return tc.Series(w, [False] * 52, [{d: 0.0 for d in w} for _ in range(n)], [None] * n)


def series(rec):
    if not rec["ok"]:
        return None
    js = rec["tries"][-1]["response"]
    return zeros(len(rec["units"])) if EMPTY in str(js.get("error")) else tc.parse_timeseries(js)


def fetch(a, step, cat, j, ids, terms):
    fn = Path(a.data) / "raw" / step / f"{cat}_b{j:02d}.json"
    old = rd(fn) if fn.exists() else None
    if old and old["units"] != ids:
        raise Failed(f"{fn} holds other units")
    if old and old["ok"]:
        rec = old
    else:                                      # new, or failed earlier: ask again and keep the failed tries
        params = {"engine": "google_trends", "data_type": "TIMESERIES", "geo": "US", "tz": "0",
                  "date": f"{RANGE[0]} {RANGE[1]}", "q": ",".join(terms)}
        tries, ok = (old["tries"] if old else []), False
        for _ in range(ATTEMPTS):
            js, err = send(params, a)
            why = [err] if err else []
            if err is None and EMPTY in str(js.get("error")):
                ok = True                      # a valid answer: too few searches for every term, read as zero
            elif err is None:
                try:
                    ok, why = tc.mc_weekly(tc.parse_timeseries(js), *RANGE, ALL_WINDOWS, n_terms=len(terms))
                except ValueError as e:
                    why = [str(e)]
            tries.append({"response": js, "problems": why})
            if ok:
                break
        rec = {"units": ids, "params": params, "ok": ok, "utc": now(a).isoformat(), "tries": tries,
               "runs": (old["runs"] if old else 0) + 1}
        wr(rec, fn)
    return series(rec)


def cmd_size(a, units):
    path = Path(a.data) / "bundles.json"
    if path.exists():
        raise Refused("the sizing pull is already done")
    terms, out = rd(Path(a.data) / "terms.json"), {}
    if any("term" not in terms.get(u["unit_id"], {}) for u in units):
        raise Refused("the term step is not complete")
    live = {c: {u["unit_id"]: u["brand"] for u in by_cat(units, c) if terms[u["unit_id"]]["kind"] != "none"} for c in CATS}
    check_left(a, sum(n_bundles(len(x)) for x in live.values()))
    for c in CATS:
        name = live[c]
        order = sorted(name, key=lambda i: (name[i].casefold(), i))
        bundles, found, unsized, placed, j, largest = [], [], [], 0, 0, None
        while placed < len(order):
            new = order[placed:placed + (4 if largest else 5)]
            ids = ([largest] if largest else []) + new
            s = fetch(a, "sizing", c, j, ids, [terms[i]["term"] for i in ids])
            if s is None:
                if rd(Path(a.data) / "raw/sizing" / f"{c}_b{j:02d}.json")["runs"] < 2:
                    raise Failed(f"sizing request {c} {j} failed; run this step once more")
                unsized += new                 # second failed run: these units are bundled last, in alphabetical order
            else:
                largest = tc.largest_in_bundle(ids, s)
                bundles.append(ids)
                found.append(s)
            placed += len(new)
            j += 1
        lv = levels(bundles, found)
        size = {i: tc.size_sort_key(lv[i], name[i]) for i in lv}
        size.update({i: (10 ** 6, 0, name[i].casefold(), name[i]) for i in unsized})
        out[c] = tc.main_bundles(list(size), size.get)
    wr(out, path)
    print("size:", {c: len(b) for c, b in out.items()}, "main bundles")


def levels(bundles, series, last=None):
    """Chained level of each unit: mean weekly index over all 52 weeks, or over the four weeks ending `last`."""
    info, _ = tc.chain_factors(bundles, series)
    if last:
        return tc.unit_levels(bundles, series, info, last)
    out = {}
    for b, s, i in zip(bundles, series, info):
        if s is None or i is None:
            continue
        for k, u in enumerate(b):
            out.setdefault(u, (i[0], i[1] * sum(s.values[k].values()) / len(s.weeks)))
    return out


def cmd_pull(a, units):
    bundles, terms = rd(Path(a.data) / "bundles.json"), rd(Path(a.data) / "terms.json")
    total = sum(len(bundles[c]) for c in CATS)
    if a.n > 1:
        prev = [rd(f) for f in (Path(a.data) / "raw" / f"main{a.n - 1}").glob("*.json")]
        if len(prev) < total:
            raise Refused("the previous pull is incomplete")
        if now(a) - max(dt.datetime.fromisoformat(r["utc"]) for r in prev) < dt.timedelta(hours=24):
            raise Refused("less than 24 hours since the previous pull")
    if (Path(a.data) / "raw" / f"main{a.n + 1}").exists():
        raise Refused("the next pull has started; this one is closed")
    check_left(a, sum(1 for c in CATS for j in range(len(bundles[c])) if not (
        (f := Path(a.data) / "raw" / f"main{a.n}" / f"{c}_b{j:02d}.json").exists() and rd(f)["ok"])))
    miss = 0
    for c in CATS:
        for j, ids in enumerate(bundles[c]):
            miss += fetch(a, f"main{a.n}", c, j, ids, [terms[i]["term"] for i in ids]) is None
    print(f"pull {a.n}: {total} bundles, {miss} missing", "(run it once more before the next pull)" if miss else "")


def cmd_table(a, units):
    bundles = rd(Path(a.data) / "bundles.json")
    ranks, idx = {}, {}
    for n in range(1, a.pulls + 1):
        for c in CATS:
            ser = []
            for j in range(len(bundles[c])):
                rec = rd(Path(a.data) / "raw" / f"main{n}" / f"{c}_b{j:02d}.json")
                ser.append(series(rec))
            for ids, s in zip(bundles[c], ser):    # weekly index in the main window, best bundle of the unit
                for i, u in enumerate(ids if s else []):
                    idx.setdefault((u, n), []).append(tc.window_sum(s.values[i], WAVE_E) / 4)
            for key, last in (("search_4w", WAVE_E), ("search_52w", None)):
                got = tc.rank_levels(levels(bundles[c], ser, last))
                for u, r in got.items():           # share of the way up, so a lost bundle does not shift the others
                    ranks.setdefault((u, key), []).append((r - 0.5) / len(got))
    path = Path(a.data) / "search_interest.csv"
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["category", "unit_id", "search_4w", "search_52w", "index_4w"])
        for u in units:
            v = [ranks.get((u["unit_id"], k)) for k in ("search_4w", "search_52w")]
            m = [max(x) for (k, n), x in idx.items() if k == u["unit_id"]]
            w.writerow([u["category"], u["unit_id"], *("" if x is None else sum(x) / len(x) for x in v),
                        sum(m) / len(m) if m else ""])
    print("table:", path.name, "from", a.pulls, "pull(s)")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", nargs="?", default="dry-run", choices=["dry-run", "account", "terms", "remove", "size", "pull", "table"])
    ap.add_argument("--n", type=int, choices=[1, 2, 3], default=1)
    ap.add_argument("--pulls", type=int, choices=[1, 2, 3], default=3)
    ap.add_argument("--data", default=str(HERE / "data"))
    ap.add_argument("--archived-terms")
    ap.add_argument("--unit")
    ap.add_argument("--reason")
    ap.add_argument("--no-snapshot-reserve", action="store_true")
    ap.add_argument("--sleep", type=float, default=75.0, help="seconds between requests (the free plan allows 50 an hour)")
    ap.add_argument("--mock")
    ap.add_argument("--now", help="tests only")
    a = ap.parse_args(argv)
    units = S.load_units()
    try:
        if a.cmd == "dry-run":
            print(json.dumps(plan(units), indent=1))
            for left in (250, 234, 233, 209, 184, 183):
                report_design(left, units, True)
            print("range", RANGE[0], RANGE[1], "| no request sent")
            return 0
        if a.now and not a.mock:
            raise Refused("--now needs --mock")
        if not a.mock:
            if a.cmd != "account":
                S.guard()
            if a.cmd not in ("table", "remove") and not os.environ.get("SERPAPI_KEY"):
                raise Refused("SERPAPI_KEY is not set")
        {"account": cmd_account, "terms": cmd_terms, "remove": cmd_remove, "size": cmd_size, "pull": cmd_pull, "table": cmd_table}[a.cmd](a, units)
    except (Refused, Failed) as e:
        print(f"{type(e).__name__.upper()}: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
