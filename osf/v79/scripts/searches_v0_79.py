#!/usr/bin/env python3
"""searches_v0_79.py -- step 1 of the study: US search interest for the 177 brands, and the gate. No AI is asked anything here.
Google Trends through SerpApi, web search, US, 52 whole weeks. Every term was fixed before the lock (prereg/inputs/search_terms_v0_79.csv).

  plan            prints the requests it needs; sends nothing (the default)
  account         reads what is left in the plan (a free call)
  size            one pull in alphabetical bundles, then the brands that read zero among themselves; fixes the bundles
  pull --n 1|2|3  the pulls that count, at least 20 hours apart. 1 and 2 ask for the topics, 3 for plain words
  gate            joins the pulls, writes data/v79_searched.csv and data/v79_gate.json (once): GO or STOP

How batches are joined: Google gives at most five terms at a time, on a scale of its own. Bundles stay inside one question of the study.
Each bundle shares one brand with the one before, and the ratio of that brand's 52-week sums puts both on one scale. Brands go in order of
size, so neighbors are alike. Only the order inside a question is used. A brand whose place by topic and by words differs by more than a
third of its question leaves the tests that use searches: one of the two counts something else.

Refused unless: the lock tag is on origin and the anchor names it; it is past NOT_BEFORE; and somebody has written down that v0.67's third pull
is done (--pull3-done author|operator; no name is stored), because both studies use one allowance. `--mock DIR` replaces the network in tests.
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
    """The 176 brands that have a term. Mars has none."""
    with open(K.INPUTS / "search_terms_v0_79.csv", encoding="utf-8") as f:
        return [u for u in csv.DictReader(f) if u["term"]]


def n_bundles(n):
    return 1 + max(0, -(-(n - 5) // 4))


def plan():
    a = sum(n_bundles(n) for n in K.BRANDS_IN.values())
    return {"bundles_a_pull": a, "size": a, "pulls_that_count": K.PULLS * a, "expected": a * (1 + K.PULLS), "at_most_for_zeros": 72, "cap": K.SEARCH_CAP}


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


QUARTER = 0.25 * N_WEEKS                               # what a brand that reads zero is taken to be: under half a point every week


def level(bundles, ser):
    """Chained level: {brand: (segment, mean weekly index on the scale of the first bundle)}, and what each join was: ok, guessed or broken.
    A shared brand that reads zero on one side only counts as a quarter of a point a week there: its neighbors are much larger, and stay so.
    If it reads zero on both sides nothing ties the two bundles together."""
    f, seg, out, links = 1.0, 0, {}, []
    for j, (b, s) in enumerate(zip(bundles, ser)):
        if j:
            t0, t1 = sum(ser[j - 1].values[bundles[j - 1].index(b[0])].values()), sum(s.values[0].values())
            if t0 or t1:
                f *= (t0 or QUARTER) / (t1 or QUARTER)
            else:
                seg += 1
            links.append("ok" if t0 and t1 else "guessed" if t0 or t1 else "broken")
        for k, u in enumerate(b):
            out.setdefault(u, (seg, f * sum(s.values[k].values()) / N_WEEKS))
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

        def ask(name, ids, words=()):
            s = fetch(a, "zeros" if words or name[0] == "z" else "size", f"{slug(c)}_{name}", ids, [T[i]["words"] if i in words else term[i] for i in ids])
            if s is None:
                raise Failed(f"a request failed ({c}); run this step again")
            return s, [sum(v.values()) for v in s.values]
        order, bundles, ser, big = tc.sizing_order(T), [], [], None
        while order:
            new, order = order[:4 if big else 5], order[4 if big else 5:]
            ids = ([big] if big else []) + new
            s, _ = ask(f"{len(bundles):02d}", ids)
            big = tc.largest_in_bundle(ids, s)
            bundles.append(ids)
            ser.append(s)
        lv, _ = level(bundles, ser)
        key = {b: (seg, -v) for b, (seg, v) in lv.items() if v > 0}
        zero, source = tc.sizing_order(b for b in T if b not in key), {b: T[b]["kind"] for b in T}
        for j in range(0, len(zero), 5):       # topics that read zero, among themselves: small, or empty?
            ids = zero[j:j + 5]
            for b, v in zip(ids, ask(f"z{j // 5}", ids)[1]):
                if v > 0:
                    key[b] = (90, -v)
        dead = [b for b in zero if b not in key and T[b]["words"] != term[b]]
        top = min(key, key=lambda b: (key[b], b)) if key else None
        for j in range(0, len(dead) if top else 0, 4):      # an empty topic: its words, beside the largest brand first, so that a big brand gets its size
            ids = [top] + dead[j:j + 4]
            v = ask(f"w{j // 4}", ids, dead)[1]
            for b, x in zip(ids[1:], v[1:]):
                if x > 0:
                    key[b], source[b] = (key[top][0], key[top][1] * x / (v[0] or QUARTER)), "words"
        rest = [b for b in dead if b not in key]
        for j in range(0, len(rest), 5):       # then, if still zero, among themselves
            for b, x in zip(rest[j:j + 5], ask(f"x{j // 5}", rest[j:j + 5], rest)[1]):
                if x > 0:
                    key[b], source[b] = (91, -x), "words"
        for b in T:
            used[b] = {"category": c, "source": source[b] if b in key else "none", "terms": ["" if b not in key else T[b]["words"] if source[b] == "words" else term[b]] * 2 + [T[b]["words"] if b in key else ""]}
        live = [b for b in T if b in key]
        out[c] = tc.main_bundles(live, lambda b: (*key[b], b.casefold(), b)) if len(live) > 1 else []
    wr({"bundles": out, "terms": used}, p)
    print("terms:", dict(Counter(v["source"] for v in used.values())), "| bundles a pull:", sum(map(len, out.values())), "| requests so far:", count(a))


def good(a, n):
    """The bundles of one pull that came back whole. A request that failed three times leaves a file too, and it doesn't count."""
    return [r for r in map(rd, (Path(a.data) / "searches" / f"pull{n}").glob("*.json")) if r["ok"]]


def cmd_pull(a, U):
    J = rd(Path(a.data) / "v79_bundles.json")
    d = Path(a.data) / "searches"
    if a.n > 1:
        prev = good(a, a.n - 1)
        if len(prev) < sum(map(len, J["bundles"].values())):
            raise Refused("the pull before isn't whole: run it once more")
        if now(a) - max(dt.datetime.fromisoformat(r["utc"]) for r in prev) < dt.timedelta(hours=K.HOURS_BETWEEN):
            raise Refused(f"less than {K.HOURS_BETWEEN} hours since the pull before")
    if (d / f"pull{a.n + 1}").exists():
        raise Refused("the next pull has started; this one is closed")
    miss = 0
    for c, B in J["bundles"].items():
        for j, ids in enumerate(B):
            miss += fetch(a, f"pull{a.n}", f"{slug(c)}_{j:02d}", ids, [J["terms"][i]["terms"][a.n - 1] for i in ids]) is None
    print(f"pull {a.n}: {sum(map(len, J['bundles'].values()))} bundles, {miss} missing", "(run this pull once more)" if miss else "", "| requests so far:", count(a))
    return 3 if miss else 0


def joined(a):
    """{brand: {pull: place from 0 to 1 within its question}}, how the brands were asked for, and how many joins were guessed or broken."""
    J, place, joins = rd(Path(a.data) / "v79_bundles.json"), {}, Counter()
    for n in range(1, K.PULLS + 1):
        for c, B in J["bundles"].items():
            ser = []
            for j in range(len(B)):
                f = Path(a.data) / "searches" / f"pull{n}" / f"{slug(c)}_{j:02d}.json"
                ser.append(series(rd(f)) if f.exists() else None)
            if any(s is None for s in ser):    # a question with a hole in this pull isn't used from this pull
                continue
            lv, links = level(B, ser)
            joins.update(links)
            for u, r in tc.rank_levels(lv).items():
                place.setdefault(u, {})[n] = (r - 0.5) / len(lv)
    return place, J["terms"], joins


def repeat(p1, p2, g):
    """Correlation of two sets of places, centered within question, over the brands that have both."""
    m = np.isfinite(p1) & np.isfinite(p2)
    a, b = (np.concatenate([v[m & (g == c)] - v[m & (g == c)].mean() for c in dict.fromkeys(g[m])]) for v in (p1, p2))
    return float(a @ b / np.sqrt((a @ a) * (b @ b))) if m.sum() >= 20 else 0.0


def combine(P, g):
    """P: brands x 3 places. -> searched (nan where a brand leaves), those that leave, and the two correlations.
    Topic: the mean of pulls 1 and 2, or the one that is there. Words: pull 3. The mean of topic and words, unless they are too far apart."""
    has = np.isfinite(P[:, :2])
    topic = np.where(has.any(1), np.where(has, P[:, :2], 0).sum(1) / np.maximum(has.sum(1), 1), np.nan)
    both = np.isfinite(topic) & np.isfinite(P[:, 2])
    apart = both & (np.abs(topic - P[:, 2]) > K.MAX_APART)
    return np.where(both & ~apart, (topic + P[:, 2]) / 2, np.nan), apart, both, {"pull_1_with_pull_2": repeat(P[:, 0], P[:, 1], g), "topic_with_words": repeat(topic, P[:, 2], g)}


def decide(known, searched, both, g, link):
    """The gate's rules, in order. searched: nan where a brand leaves."""
    m = np.isfinite(searched)
    m &= ~np.isin(g, [c for c in dict.fromkeys(g) if (m & (g == c)).sum() < K.MIN_IN_CATEGORY])
    q = len(set(g[m]))
    out = {"brands_with_both_numbers": int(both.sum()), "brands_used": int(m.sum()), "questions": q, **link}
    if both.sum() < K.MIN_TERMS or m.sum() < K.MIN_CHECKED or q < K.MIN_QUESTIONS:
        return {**out, "result": "STOP: TOO FEW BRANDS"}
    if link["pull_1_with_pull_2"] < K.MIN_AGREEMENT:
        return {**out, "result": "STOP: SEARCH NUMBERS NOT STEADY"}
    r, lo, hi = S.stats(searched[m], known[m], g[m])[0]
    w = max(link["topic_with_words"], 0.0)
    rel = min(K.RELIABILITY_SEARCHED, 2 * w / (1 + w))      # of the mean of two measures that agree at w
    k = float(np.sqrt(K.RELIABILITY_KNOWN * max(rel, 0.01)))
    out.update(reliability_of_searched=rel, correlation=[r, lo, hi], corrected=[r / k, lo / k, hi / k])
    return {**out, "result": "GO" if hi / k < K.MAX_LINK else "STOP: TOO CLOSE TO TELL APART"}


def cmd_gate(a, U):
    p = Path(a.data) / "v79_gate.json"
    if p.exists():
        raise Refused("the gate has been read; it is read once")
    f = Path(a.data) / "v79_bundles.json"
    n = sum(map(len, rd(f)["bundles"].values())) if f.exists() else 1
    short = [i for i in range(1, K.PULLS + 1) if len(good(a, i)) < n]
    if short:
        if count(a) < K.SEARCH_CAP and now(a) <= K.GATE_LAST_DAY:
            raise Refused(f"pull {short[0]} isn't whole. If it can't be finished, the gate can be read once the cap is used or after {K.GATE_LAST_DAY.date()}")
        out = {"result": "STOP: SEARCH NUMBERS INCOMPLETE", "pulls_not_whole": short, "requests": count(a), "brands_used": 0, "questions": 0, "read_utc": now(a).isoformat()}
        wr(out, p)
        print(json.dumps(out, indent=1))
        return 4
    place, terms, joins = joined(a)
    B = S.brands()
    g = B["category"]
    P = np.array([[place.get(b, {}).get(i, np.nan) for i in range(1, K.PULLS + 1)] for b in B["brand"]])
    searched, apart, both, link = combine(P, g)
    src = {b: t["source"] for b, t in terms.items()}
    out = {**decide(B["known"], searched, both, g, link), "requests": count(a), "joins": dict(joins), "topic_and_words_too_far_apart": sorted(B["brand"][apart]),
           "asked_by_words_only": sorted(b for b, s in src.items() if s in ("words", "text")), "no_searches_found": sorted(b for b, s in src.items() if s == "none"), "read_utc": now(a).isoformat()}
    S.write_csv(Path(a.data) / "v79_searched.csv", [{"category": c, "brand": b, "source": src.get(b, "none"), "searched": "" if np.isnan(s) else round(float(s), 6), "too_far_apart": int(x), **{f"pull{i + 1}": "" if np.isnan(q[i]) else round(float(q[i]), 6) for i in range(K.PULLS)}}
                                                    for c, b, s, x, q in zip(g, B["brand"], searched, apart, P)])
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
        wr({"said_by": "the " + a.pull3_done, "utc": now(a).isoformat()}, p)
    if not p.exists():
        raise Refused('v0.67 pull 3 comes first. When it is whole, add --pull3-done author or operator')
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
    ap.add_argument("--pull3-done", dest="pull3_done", choices=["author", "operator"], help="who saw that it is whole")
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
