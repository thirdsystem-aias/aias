"""W4 check (3 Dec 2026): v0.45 descriptive 5 (cited-domain overlap), recomputed with v0.42's locked
_cited_domain (clarification C27 / scorer note N13) in place of S._domain(url).
The function bodies below are copied from the locked files:
  is_answered, dedupe_calls  <- osf/v42/scripts/code_t4_v0_42.py
  _domain, _cited_domain     <- osf/v42/scripts/score_v0_42.py
  cited_domain_overlap       <- osf/v45/scripts/score_v0_45.py (one switch: use_c27)
Inputs: the locked raw files (t4 at tag v0.42-acquisition-locked, t5 at tag v0.45-acquisition-locked).
Validation: with use_c27=False the output must equal descriptives.cited_domains in v45_verdicts.json.
No model call. Read-only."""
import collections, json, re, sys
from urllib.parse import urlparse

MODELS = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-argon"]


def is_answered(rec):
    return (rec.get("status") == "ok") and bool((rec.get("text") or "").strip()) and not rec.get("error")


def dedupe_calls(records):
    best = {}
    for r in records:
        cid = r["call_id"]
        if cid not in best or is_answered(r) or not is_answered(best[cid]):
            best[cid] = r
    return list(best.values())


def _domain(url):
    try:
        h = (urlparse(url).netloc or "").lower()
    except Exception:
        return ""
    return h[4:] if h.startswith("www.") else h


GOOGLE_REDIRECT_HOST = "vertexaisearch.cloud.google.com"
_TITLE_DOMAIN = re.compile(r"^[a-z0-9-]+(\.[a-z0-9-]+)+$")


def _cited_domain(c):
    d = _domain(c.get("url"))
    if d != GOOGLE_REDIRECT_HOST:
        return d
    t = (c.get("title") or "").strip().lower().rstrip(".")
    t = t[4:] if t.startswith("www.") else t
    return t if _TITLE_DOMAIN.match(t) else "unresolved-google-redirect"


def cited_domain_overlap(calls4, calls5, top=20, use_c27=False):
    tops, cnts, ncalls = {}, {}, {}
    for wn, calls in (("t4", calls4), ("t5", calls5)):
        for m in MODELS:
            cnt = collections.Counter()
            with_cit = 0
            for r in calls:
                if r["model_requested"] == m and r["condition"] == "S1" and is_answered(r):
                    cits = ((r.get("search") or {}).get("citations") or [])
                    with_cit += 1 if cits else 0
                    for cit in cits:
                        d = _cited_domain(cit) if use_c27 else _domain(cit.get("url") or "")
                        if d:
                            cnt[d] += 1
            tops[(wn, m)] = [d for d, _ in cnt.most_common(top)]
            cnts[(wn, m)] = cnt
            ncalls[(wn, m)] = with_cit
    out = {}
    for m in MODELS:
        a, b = set(tops[("t4", m)]), set(tops[("t5", m)])
        out[m] = {"t4_top": tops[("t4", m)], "t5_top": tops[("t5", m)],
                  "jaccard": (len(a & b) / len(a | b)) if (a | b) else None}
        for wn in ("t4", "t5"):
            c = cnts[(wn, m)]
            mc = c.most_common()
            cut = mc[top - 1][1] if len(mc) >= top else None
            out[m][wn + "_distinct_domains"] = len(c)
            out[m][wn + "_citations"] = sum(c.values())
            out[m][wn + "_calls_with_citation"] = ncalls[(wn, m)]
            out[m][wn + "_count_at_rank_%d" % top] = cut
            out[m][wn + "_n_above_cut"] = sum(1 for _, v in mc if cut is not None and v > cut)
            out[m][wn + "_n_tied_at_cut"] = sum(1 for _, v in mc if cut is not None and v == cut)
            out[m][wn + "_unresolved_redirect_count"] = c.get("unresolved-google-redirect", 0)
        # tie range: best and worst Jaccard over all ways of filling the top list from the tie at the cut
        def split(c):
            mc = c.most_common()
            if len(mc) <= top:
                return set(d for d, _ in mc), set(), 0
            cut = mc[top - 1][1]
            sure = set(d for d, v in mc if v > cut)
            tied = set(d for d, v in mc if v == cut)
            return sure, tied, top - len(sure)
        s4, t4, k4 = split(cnts[("t4", m)])
        s5, t5, k5 = split(cnts[("t5", m)])
        import itertools
        lo, hi = 2.0, -1.0
        n4 = len(list(itertools.combinations(sorted(t4), k4))) if t4 else 1
        n5 = len(list(itertools.combinations(sorted(t5), k5))) if t5 else 1
        if n4 * n5 <= 2000000:
            for c4 in (itertools.combinations(sorted(t4), k4) if t4 else [()]):
                A = s4 | set(c4)
                for c5 in (itertools.combinations(sorted(t5), k5) if t5 else [()]):
                    B = s5 | set(c5)
                    j = len(A & B) / len(A | B)
                    lo, hi = min(lo, j), max(hi, j)
            out[m]["jaccard_tie_range"] = [lo, hi]
        else:
            out[m]["jaccard_tie_range"] = "not enumerated (%d x %d)" % (n4, n5)
    return out


def read(path):
    out = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                try:
                    out.append(json.loads(line))
                except json.JSONDecodeError:
                    continue
    return out


if __name__ == "__main__":
    t4, t5, verd, outp = sys.argv[1:5]
    c4, c5 = dedupe_calls(read(t4)), dedupe_calls(read(t5))
    locked = cited_domain_overlap(c4, c5, use_c27=False)
    c27 = cited_domain_overlap(c4, c5, use_c27=True)
    pub = json.load(open(verd))["descriptives"]["cited_domains"]
    val = {m: {"t4_top_equal": locked[m]["t4_top"] == pub[m]["t4_top"],
               "t5_top_equal": locked[m]["t5_top"] == pub[m]["t5_top"],
               "jaccard_equal": locked[m]["jaccard"] == pub[m]["jaccard"]} for m in MODELS}
    res = {"validation_against_v45_verdicts": val, "locked_rule_as_run": locked, "c27_rule": c27}
    json.dump(res, open(outp, "w"), indent=1, ensure_ascii=False)
    print(json.dumps(val, indent=1))
    for m in MODELS:
        x = c27[m]
        print(m, "C27 jaccard", x["jaccard"], "tie range", x["jaccard_tie_range"],
              {k: v for k, v in x.items() if k not in ("t4_top", "t5_top", "jaccard", "jaccard_tie_range")})
        y = locked[m]
        print("   as run", y["jaccard"], "calls with citation t4/t5", y["t4_calls_with_citation"], y["t5_calls_with_citation"])
