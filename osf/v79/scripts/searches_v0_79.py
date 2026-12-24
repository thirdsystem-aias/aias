#!/usr/bin/env python3
"""searches_v0_79.py -- step 1 of the study: US search interest for the 177 brands, and the gate. No AI is asked anything here.
Google Trends through SerpApi, web search, US, 52 whole weeks. Every term was fixed before the lock (prereg/inputs/search_terms_v0_79.csv).

  plan            prints the requests it needs; sends nothing (the default)
  account         reads what is left in the plan (a free call)
  size            one pull in alphabetical bundles, then the brands that read zero among themselves; fixes the bundles
  pull --n 1|2|3  the pulls that count, at least 20 hours apart
  gate            joins the pulls, writes data/v79_searched.csv and data/v79_gate.json (once): GO or STOP

How batches are joined: Google gives at most five terms at a time, on a scale of its own. Bundles stay inside one question of the study.
Each bundle shares one brand with the one before, and the ratio of that brand's 52-week sums puts both on one scale. Brands go in order of
size, so neighbors are alike. If the shared brand reads zero, a new segment starts below the last one. Only the order inside a question is used.

Refused unless: the lock tag is on origin and the anchor names it; it is past NOT_BEFORE; and somebody has written down that v0.67's third pull
is done (--pull3-done "who, when"), because both studies use one allowance. `--mock DIR` replaces the network in tests.
"""
import argparse
import csv
import datetime as dt
import json
import os
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import config_v0_79 as K  # noqa: E402
import score_v0_79 as S  # noqa: E402
import trends_common_v0_43 as tc  # noqa: E402

API, ACCOUNT = "https://serpapi.com/search.json", "https://serpapi.com/account.json"
RANGE = tuple(dt.date.fromisoformat(x) for x in K.WEEKS)
N_WEEKS = 52
ATTEMPTS = 3
EMPTY = "returned any results"                          # Google's answer when no term has enough searches


class Refused(Exception):
    pass


class Failed(Exception):
    pass


def units():
    with open(K.INPUTS / "search_terms_v0_79.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def n_bundles(n):
    return 1 + max(0, -(-(n - 5) // 4))


def plan():
    a = sum(n_bundles(n) for n in K.BRANDS_IN.values())
    return {"bundles_a_pull": a, "size": a, "pulls_that_count": K.PULLS * a, "expected": a * (1 + K.PULLS), "at_most_for_zeros": 2 * sum(-(-n // 5) for n in K.BRANDS_IN.values()), "cap": K.SEARCH_CAP}


# ------------------------------------------------------------- files
def rd(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def wr(o, p):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    q = Path(str(p) + ".part")
    q.write_text(json.dumps(o, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(q, p)


def now(a):
    return dt.datetime.fromisoformat(a.now) if a.now else dt.datetime.now(dt.timezone.utc)


# ------------------------------------------------------------- network or mock
def count(a, n=0):
    """Requests sent so far; written before each request goes out."""
    p = Path(a.data) / "v79_requests.json"
    c = rd(p)["sent"] if p.exists() else 0
    if n:
        if c + n > K.SEARCH_CAP:
            raise Refused(f"the cap of {K.SEARCH_CAP} requests is reached")
        wr({"sent": c + n, "cap": K.SEARCH_CAP}, p)
    return c + n


def send(params, a):
    count(a, 1)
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
        return None, f"HTTP {r.status_code}"
    return js, None


def mock(params, d):
    """Made-up answers. sim.json: volume of each term, and noise; fail.json: queries that fail."""
    sim = rd(d / "sim.json")
    fail = rd(d / "fail.json") if (d / "fail.json").exists() else []
    if "*" in fail or any(t in fail for t in params["q"].split(",")):
        return None, "HTTP 503"
    a, b = (dt.date.fromisoformat(x) for x in params["date"].split())
    terms, weeks = params["q"].split(","), [a + dt.timedelta(days=7 * i) for i in range((b - a).days // 7 + 1)]
    rng = np.random.default_rng([sim.get("seed", 0), count_file(d)])
    v = np.array([sim["volume"].get(t, 0.0) for t in terms])[:, None] * np.exp(rng.normal(0, sim.get("noise", 0.0), (len(terms), 1)) + rng.normal(0, .1, (len(terms), len(weeks))))
    m = v.max()
    x = np.round(100 * v / m) if m > 0 else v
    if not x.any():
        return {"error": "Google Trends hasn't returned any results for this query."}, None
    stamp = lambda w: str(int(dt.datetime(w.year, w.month, w.day, tzinfo=dt.timezone.utc).timestamp()))      # noqa: E731
    return {"interest_over_time": {"timeline_data": [{"timestamp": stamp(w), "values": [{"query": t, "extracted_value": int(x[i, j])} for i, t in enumerate(terms)]} for j, w in enumerate(weeks)]}}, None


def count_file(d):
    p = d / "n.json"
    n = rd(p) + 1 if p.exists() else 1
    p.write_text(str(n))
    return n


# ------------------------------------------------------------- one bundle
def series(rec):
    if not rec["ok"]:
        return None
    js = rec["tries"][-1]["response"]
    if EMPTY in str(js.get("error")):          # too few searches for every term: read as zero
        w = [RANGE[0] + dt.timedelta(days=7 * i) for i in range(N_WEEKS)]
        return tc.Series(w, [False] * N_WEEKS, [{d: 0.0 for d in w} for _ in rec["brands"]], rec["brands"])
    return tc.parse_timeseries(js)


def whole(js, n):
    s = tc.parse_timeseries(js)
    ok, why = tc.mc_weekly(s, *RANGE, (), n_terms=n)
    if any(s.partial):
        ok, why = False, why + ["a week isn't complete"]
    if len(s.weeks) != N_WEEKS:
        ok, why = False, why + [f"{len(s.weeks)} weeks"]
    return ok, why


def fetch(a, step, name, ids, terms):
    """One request, asked up to three times and never again once it is good. A bundle that failed is asked again when the step is repeated."""
    fn = Path(a.data) / "searches" / step / f"{name}.json"
    old = rd(fn) if fn.exists() else None
    if old and (old["brands"] != ids or old["terms"] != terms):
        raise Failed(f"{fn.name} holds other brands")
    if old and old["ok"]:
        return series(old)
    params = {"engine": "google_trends", "data_type": "TIMESERIES", "geo": "US", "tz": "0", "date": f"{K.WEEKS[0]} {K.WEEKS[1]}", "q": ",".join(terms)}
    tries, ok = (old["tries"] if old else []), False
    for _ in range(ATTEMPTS):
        js, err = send(params, a)
        why = [err] if err else []
        if err is None and EMPTY in str(js.get("error")):
            ok = True
        elif err is None:
            try:
                ok, why = whole(js, len(terms))
            except (ValueError, KeyError) as e:
                why = [str(e)]
        tries.append({"response": js, "problems": why})
        if ok:
            break
    rec = {"brands": ids, "terms": terms, "params": params, "ok": ok, "utc": now(a).isoformat(), "tries": tries}
    wr(rec, fn)
    return series(rec)


def level(bundles, ser):
    """Chained level: {brand: (segment, mean weekly index on the scale of the segment's first bundle)}."""
    info, links = tc.chain_factors(bundles, ser)
    out = {}
    for b, s, i in zip(bundles, ser, info):
        for k, u in enumerate(b if s is not None and i is not None else []):
            out.setdefault(u, (i[0], i[1] * sum(s.values[k].values()) / N_WEEKS))
    return out, links


# ------------------------------------------------------------- steps
def slug(c):
    return c.replace(" ", "_")


def cmd_size(a, U):
    p = Path(a.data) / "v79_bundles.json"
    if p.exists():
        raise Refused("the bundles are already fixed")
    out, used = {}, {}
    for c in K.CATEGORIES:
        T = {u["brand"]: u for u in U if u["category"] == c}
        term = {b: u["term"] for b, u in T.items()}
        order, bundles, ser, big = tc.sizing_order(T), [], [], None
        while order:
            new, order = order[:4 if big else 5], order[4 if big else 5:]
            ids = ([big] if big else []) + new
            s = fetch(a, "size", f"{slug(c)}_{len(bundles):02d}", ids, [term[i] for i in ids])
            if s is None:
                raise Failed(f"a sizing request failed ({c}); run this step again")
            big = tc.largest_in_bundle(ids, s)
            bundles.append(ids)
            ser.append(s)
        lv, _ = level(bundles, ser)
        key = {b: (seg, -v) for b, (seg, v) in lv.items() if v > 0}
        zero = tc.sizing_order(b for b in T if b not in key)
        for turn in (0, 1):                    # the ones that read zero: among themselves; then, if still zero, by their second term
            z = [b for b in zero if turn == 0 or T[b]["backup"]]
            for j in range(0, len(z), 5):
                ids = z[j:j + 5]
                if turn:
                    term.update({b: T[b]["backup"] for b in ids})
                s = fetch(a, "zeros", f"{slug(c)}_{turn}{j // 5}", ids, [term[i] for i in ids])
                if s is None:
                    raise Failed(f"a request failed ({c}); run this step again")
                for k, b in enumerate(ids):
                    v = sum(s.values[k].values())
                    if v > 0:
                        key[b] = (90 + turn, -v)
            zero = [b for b in zero if b not in key]
        for b in T:
            used[b] = {"category": c, "term": term[b] if b in key else "", "from": "" if b not in key else "term" if term[b] == T[b]["term"] else "backup"}
        live = [b for b in T if b in key]
        out[c] = tc.main_bundles(live, lambda b: (*key[b], b.casefold(), b)) if len(live) > 1 else []
    wr({"bundles": out, "terms": used}, p)
    k = Counter(v["from"] or "none" for v in used.values())
    print("terms:", dict(k), "| bundles a pull:", sum(map(len, out.values())), "| requests so far:", count(a))


def cmd_pull(a, U):
    J = rd(Path(a.data) / "v79_bundles.json")
    d = Path(a.data) / "searches"
    if a.n > 1:
        prev = [rd(f) for f in (d / f"pull{a.n - 1}").glob("*.json")]
        if len(prev) < sum(map(len, J["bundles"].values())):
            raise Refused("the pull before isn't whole")
        if now(a) - max(dt.datetime.fromisoformat(r["utc"]) for r in prev) < dt.timedelta(hours=K.HOURS_BETWEEN):
            raise Refused(f"less than {K.HOURS_BETWEEN} hours since the pull before")
    if (d / f"pull{a.n + 1}").exists():
        raise Refused("the next pull has started; this one is closed")
    miss = 0
    for c, B in J["bundles"].items():
        for j, ids in enumerate(B):
            miss += fetch(a, f"pull{a.n}", f"{slug(c)}_{j:02d}", ids, [J["terms"][i]["term"] for i in ids]) is None
    print(f"pull {a.n}: {sum(map(len, J['bundles'].values()))} bundles, {miss} missing", "(run this pull once more)" if miss else "", "| requests so far:", count(a))
    return 3 if miss else 0


def joined(a):
    """{brand: [place from 0 to 1 within its question, one a pull]}, the terms, and links that broke."""
    J, place, broken = rd(Path(a.data) / "v79_bundles.json"), {}, 0
    for n in range(1, K.PULLS + 1):
        for c, B in J["bundles"].items():
            ser = []
            for j in range(len(B)):
                f = Path(a.data) / "searches" / f"pull{n}" / f"{slug(c)}_{j:02d}.json"
                ser.append(series(rd(f)) if f.exists() else None)
            if any(s is None for s in ser):    # a question with a hole in this pull isn't used from this pull
                continue
            lv, links = level(B, ser)
            broken += links.count(False)
            for u, r in tc.rank_levels(lv).items():
                place.setdefault(u, {})[n] = (r - 0.5) / len(lv)
    return place, J["terms"], broken


def agreement(P, g):
    """Cronbach's alpha of the pulls, on places centered within question. P: brands x pulls."""
    X = np.array([P[g == c] - P[g == c].mean(0) for c in dict.fromkeys(g)], dtype=object)
    X = np.concatenate(list(X)).astype(float)
    k = X.shape[1]
    return float(k / (k - 1) * (1 - X.var(0, ddof=1).sum() / X.sum(1).var(ddof=1)))


def decide(known, searched, g, alpha):
    """The gate's rules. searched: nan without a term."""
    m = np.isfinite(searched)
    few = [c for c, n in Counter(g[m]).items() if n < K.MIN_IN_CATEGORY]
    m &= ~np.isin(g, few)
    q = len(set(g[m]))
    out = {"brands_with_a_term": int(np.isfinite(searched).sum()), "brands_used": int(m.sum()), "questions": q, "agreement_of_the_pulls": alpha}
    if m.sum() < K.MIN_TERMS or q < K.MIN_QUESTIONS:
        return {**out, "result": "STOP: TOO FEW TERMS"}
    if alpha < K.MIN_AGREEMENT:
        return {**out, "result": "STOP: SEARCH NUMBERS NOT STEADY"}
    r, lo, hi = S.stats(searched[m], known[m], g[m])[0]
    k = float(np.sqrt(K.RELIABILITY_KNOWN * min(K.RELIABILITY_SEARCHED, alpha)))
    out.update(correlation=[r, lo, hi], corrected=[r / k, lo / k, hi / k])
    return {**out, "result": "GO" if hi / k < K.MAX_LINK else "STOP: TOO CLOSE TO TELL APART"}


def cmd_gate(a, U):
    p = Path(a.data) / "v79_gate.json"
    if p.exists():
        raise Refused("the gate has been read; it is read once")
    J = rd(Path(a.data) / "v79_bundles.json")
    n = sum(map(len, J["bundles"].values()))
    for i in range(1, K.PULLS + 1):
        if len(list((Path(a.data) / "searches" / f"pull{i}").glob("*.json"))) < n:
            raise Refused(f"pull {i} isn't whole")
    place, terms, broken = joined(a)
    B = S.brands()
    P = [place.get(b, {}) for b in B["brand"]]
    ok = np.array([len(x) >= 2 for x in P])
    searched = np.array([np.mean(list(x.values())) if o else np.nan for x, o in zip(P, ok)])
    full = np.array([len(x) == K.PULLS for x in P])
    g = B["category"]
    alpha = agreement(np.array([[P[i][n] for n in range(1, K.PULLS + 1)] for i in np.where(full)[0]]), g[full]) if full.sum() >= 20 else 0.0
    out = {**decide(B["known"], searched, g, alpha), "requests": count(a), "links_that_broke": broken, "terms_replaced_by_the_second": sorted(b for b, t in terms.items() if t["from"] == "backup"),
           "brands_without_a_term": sorted(b for b, t in terms.items() if not t["term"]), "read_utc": now(a).isoformat()}
    S.write_csv(Path(a.data) / "v79_searched.csv", [{"category": c, "brand": b, "term": terms[b]["term"], "searched": "" if np.isnan(s) else round(float(s), 6), **{f"pull{n}": x.get(n, "") for n in range(1, K.PULLS + 1)}} for c, b, s, x in zip(g, B["brand"], searched, P)])
    wr(out, p)
    print(json.dumps(out, indent=1))
    return 0 if out["result"] == "GO" else 4


# ------------------------------------------------------------- guards
def allowance():
    import requests
    try:
        js = requests.get(ACCOUNT, params={"api_key": os.environ["SERPAPI_KEY"]}, timeout=60).json()
    except Exception as e:
        raise Failed("the allowance could not be read: " + type(e).__name__)
    return {k: js.get(k) for k in ("plan_name", "searches_per_month", "plan_searches_left", "total_searches_left", "this_month_usage", "account_rate_limit_per_hour")}


def need(a):
    """What the study can still need: the rest of the expected number at the start, then the step at hand."""
    b = plan()["bundles_a_pull"]
    return min(K.SEARCH_CAP - count(a), plan()["expected"] + plan()["at_most_for_zeros"]) if a.cmd == "size" else b


def guard(a):
    if a.mock:
        return
    import lock_v0_79 as LK
    bad = LK.anchor_fault(LK.lock_commit())
    if bad:
        raise Refused(bad)
    if dt.datetime.now(dt.timezone.utc) < K.NOT_BEFORE:
        raise Refused(f"not before {K.NOT_BEFORE.isoformat()}: v0.67's third pull comes first")
    p = Path(a.data) / "v79_pull3_done.json"
    if a.pull3_done:
        wr({"said_by": a.pull3_done, "utc": now(a).isoformat()}, p)
    if not p.exists():
        raise Refused('v0.67 pull 3 comes first. When it is whole, add --pull3-done "who, when"')
    if a.cmd in ("size", "pull"):
        if not os.environ.get("SERPAPI_KEY"):
            raise Refused("SERPAPI_KEY is not set")
        left = allowance()["total_searches_left"] or 0
        if left < need(a) + K.SEARCH_KEEP:
            raise Refused(f"{left} searches left; this step can need {need(a)} and {K.SEARCH_KEEP} are kept for another study")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", nargs="?", default="plan", choices=["plan", "account", "size", "pull", "gate"])
    ap.add_argument("--n", type=int, choices=range(1, K.PULLS + 1), default=1)
    ap.add_argument("--pull3-done", dest="pull3_done", metavar="WHO, WHEN")
    ap.add_argument("--data", default=str(K.DATA))
    ap.add_argument("--sleep", type=float, default=20.0, help="seconds between requests")
    ap.add_argument("--mock")
    ap.add_argument("--now", help="tests only")
    a = ap.parse_args(argv)
    try:
        if a.cmd == "plan":
            print(json.dumps(plan(), indent=1))
            return 0
        if a.now and not a.mock:
            raise Refused("--now needs --mock")
        if a.cmd == "account":
            print(allowance(), "| the first step asks for", need(argparse.Namespace(**{**vars(a), "cmd": "size"})) + K.SEARCH_KEEP)
            return 0
        guard(a)
        return {"size": cmd_size, "pull": cmd_pull, "gate": cmd_gate}[a.cmd](a, units()) or 0
    except (Refused, Failed) as e:
        print(f"{type(e).__name__.upper()}: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
