#!/usr/bin/env python3
"""Second scorer of v1.09, written from the registration text alone.

It shares no code with the first scorer. Where the text leaves a choice open, the
choice taken here is marked OPEN and listed in the review.
"""
import csv, io, json, math, re, sys
from collections import defaultdict
import numpy as np
from scipy.optimize import brentq
from scipy.stats import rankdata

LO, HI = -1.0, 4.0
EXCLUDED_PHARMACY = 'Rx revenue'          # the two networks with another measure are left out

# OPEN: the registration gives four examples and points at config_v1_09.py for the rest.
NEXT_WORD = {                             # another sense if the next word is one of these
    'United': 'states state kingdom nations arab front way',
    'American': 'express carrier carriers airport airports city cities traveler travelers company companies '
                'market aviation airline public consumer consumers flyers samoa soil southwest west south',
    'Southwest': 'region us u.s united florida corner part states cities desert airport airports',
    'Alaska': 'highway peninsula range native natives cruise cruises wilderness itself',
}
PREV_WORD = {                             # another sense if the word before is one of these
    'United': '',
    'American': 'north south latin central native african all pan',
    'Southwest': 'american desert',
    'Alaska': 'to in from within across around of throughout via through into visiting southeast',
}
THE_REGION = {'Southwest': 'region us u.s area corner states desert part and or for'}


# ---------- arithmetic ----------
_U = np.arange(-60.0, 60.0, 0.05)


def draw_chances(weights, kmax):
    """P[k, i]: chance that brand i is among the first k drawn one after another,
    each time in proportion to weight among those left. Uses arrival times: brand i
    arrives at an exponential time with rate w_i, and the order of arrival is the draw."""
    w = np.asarray(weights, float)
    n = len(w)
    w = w / w.max()
    lo = math.log(1e-17 / w.sum()); hi = math.log(45.0 / w.min())
    u = np.linspace(lo, hi, max(1200, int((hi - lo) / 0.03)))
    t = np.exp(u); du = u[1] - u[0]
    q = np.exp(-np.outer(w, t))                      # not yet arrived
    kk = min(kmax, n)
    dist = np.zeros((n, kk, len(t))); dist[:, 0, :] = 1.0
    for j in range(n):
        s = q[j]; keep = dist[j].copy()
        new = dist * s
        new[:, 1:, :] += dist[:, :-1, :] * (1.0 - s)
        new[j] = keep
        dist = new
    dens = w[:, None] * t * q * du
    out = np.zeros((kmax + 1, n))
    at_most = np.cumsum(dist, axis=1)
    for k in range(1, kk + 1):
        out[k] = (dens * at_most[:, k - 1, :]).sum(1)
    for k in range(kk + 1, kmax + 1):
        out[k] = 1.0
    if kk == n:
        out[n] = 1.0
    if np.abs(out.sum(1) - np.minimum(np.arange(kmax + 1), n)).max() > 1e-6:
        raise SystemExit('chances do not add up')
    return out


def by_share_answers(size, hist, power=1.0):
    """Expected number of answers that name each brand."""
    kmax = max([k for k, c in enumerate(hist) if c] or [0])
    if kmax == 0:
        return np.zeros(len(size))
    p = draw_chances(np.asarray(size, float) ** power, kmax)
    return np.asarray(hist[:kmax + 1]) @ p


class LogSum:
    """Expected sum of log sizes for one list, by power, remembered by (power)."""
    def __init__(self, size, kmax):
        self.size = np.asarray(size, float); self.lg = np.log(self.size / self.size.max())
        self.kmax = kmax; self.seen = {}

    def at(self, power, hist):
        if power not in self.seen:
            w = np.exp(power * (self.lg - (self.lg.max() if power >= 0 else self.lg.min())))
            self.seen[power] = draw_chances(w, self.kmax) @ self.lg
        h = np.asarray(hist, float); h = np.pad(h, (0, self.kmax + 1 - len(h)))
        return float(h @ self.seen[power])


def exponent(parts):
    """parts: list of (LogSum, hist, observed sum of log sizes). One power for all."""
    f = lambda a: sum(l.at(a, h) - o for l, h, o in parts)
    if not parts or abs(f(HI) - f(LO)) < 1e-9:
        return None
    a, b = f(LO), f(HI)
    if a > 0: return 'below the range'
    if b < 0: return 'above the range'
    if a == 0: return LO
    if b == 0: return HI
    return brentq(f, LO, HI, xtol=1e-9)


def spearman(a, b):
    a, b = rankdata(a), rankdata(b)
    return pearson(a, b)


def pearson(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    if len(a) < 3 or a.std() < 1e-12 or b.std() < 1e-12:
        return None
    return float(np.corrcoef(a, b)[0, 1])


# ---------- one group ----------
class Group:
    """names, size: the list. answers: dicts model, question, run, named (set of names),
    all_names and outside_names (None where the coding looks for listed names alone)."""
    def __init__(self, key, block, study, names, size, answers, sure=None):
        o = sorted(range(len(names)), key=lambda i: (-size[i], names[i]))   # OPEN: ties by name
        self.names = [names[i] for i in o]; self.size = np.array([size[i] for i in o], float)
        self.key, self.block, self.study, self.sure = key, block, study, sure
        self.answers = answers
        ix = {b: i for i, b in enumerate(self.names)}
        self.M = np.zeros((len(answers), len(names)))
        for r, a in enumerate(answers):
            for b in a['named']:
                if b in ix: self.M[r, ix[b]] = 1.0
        self.model = np.array([str(a['model']) for a in answers]); self.q = np.array([str(a['question']) for a in answers])


def figures(M, size, solver=None, want_exp=True):
    n = M.shape[0]
    k = M.sum(1).astype(int); total = int(k.sum())
    if n == 0 or total == 0:
        return None
    hist = np.bincount(k).tolist()
    exp = by_share_answers(size, hist); real = M.sum(0)
    r = dict(answers=n, mentions=total,
             largest_named=real[0] / n, largest_draw=exp[0] / n,
             largest_diff=100 * (real[0] - exp[0]) / n,
             three_real=real[:3].sum() / total, three_draw=exp[:3].sum() / total,
             three_diff=100 * (real[:3].sum() - exp[:3].sum()) / total)
    if want_exp:
        s = solver or LogSum(size, max(k))
        r['exponent'] = exponent([(s, hist, float(real @ s.lg))])
    r['_hist'], r['_real'], r['_exp'] = hist, real, exp
    return r


def conc(x):
    p = np.sort(np.asarray(x, float) / np.sum(x))[::-1]
    return dict(largest=float(p[0]), three=float(p[:3].sum()), squares=float((p ** 2).sum()))


def spread(vals):
    v = [x for x in vals if isinstance(x, (int, float))]
    return [min(v), max(v)] if v else None


def buyers(M, answers):
    """Runs of a model as buyers."""
    runs = defaultdict(list)
    for r, a in enumerate(answers): runs[(str(a['model']), str(a['run']))].append(r)
    if len(runs) < 15 or min(len(v) for v in runs.values()) < 4:
        return None
    X = np.array([M[v].sum(0) for _, v in sorted(runs.items())])
    m = np.array([len(v) for _, v in sorted(runs.items())], float)
    rate = M.mean(0); on = rate > 0                        # OPEN: brands never named have no repeat
    reach = (X > 0).mean(0)[on]; repeat = np.array([X[X[:, i] > 0, i].mean() for i in np.where(on)[0]])
    p = rate[on]
    c_reach = (1 - (1 - p)[None, :] ** m[:, None]).mean(0)
    c_repeat = (p * m.mean()) / c_reach
    def part(y, c):                                        # OPEN: 1 - squared misses / squared differences
        t = ((y - y.mean()) ** 2).sum()
        return None if t < 1e-15 else float(1 - ((y - c) ** 2).sum() / t)
    return dict(runs=len(runs), corr=pearson(reach, repeat), corr_curve=pearson(c_reach, c_repeat),
                part_reach=part(reach, c_reach), part_repeat=part(repeat, c_repeat),
                under=int((reach - c_reach <= -0.10 + 1e-12).sum()), over=int((reach - c_reach >= 0.10 - 1e-12).sum()))


def one_group(g):
    if len(g.names) < 8:
        return dict(left_out='fewer than 8 brands with a size figure')
    if not len(g.answers) or g.M.sum() == 0:
        return dict(left_out='no answer names a listed brand')
    s = LogSum(g.size, int(g.M.sum(1).max()))
    f = figures(g.M, g.size, s)
    out = {k: v for k, v in f.items() if k[0] != '_'}
    out['list'] = conc(g.size); out['draw'] = conc(f['_exp']); out['real'] = conc(f['_real'])
    out['largest_part_of_list'] = float(g.size[0] / g.size.sum()); out['three_part_of_list'] = float(g.size[:3].sum() / g.size.sum())
    loo = {'brand': [], 'question': [], 'model': []}
    for i in range(len(g.names)):
        keep = [j for j in range(len(g.names)) if j != i]
        loo['brand'].append(figures(g.M[:, keep], g.size[keep]))
    for lab, arr in (('question', g.q), ('model', g.model)):
        for x in sorted(set(arr)):
            loo[lab].append(figures(g.M[arr != x], g.size, s))
    loo = {k: [x for x in v if x] for k, v in loo.items()}
    qm = loo['question'] + loo['model']
    for fig in ('largest_diff', 'three_diff', 'exponent'):
        out[fig + '_range'] = spread([x[fig] for x in loo['brand'] + qm])
    out['largest_diff_range_question_model'] = spread([x['largest_diff'] for x in qm])
    # steadiness
    def pair(a, b):
        x, y = g.M[a].sum(0), g.M[b].sum(0)
        if x.sum() == 0 or y.sum() == 0: return None
        x, y = x / x.sum(), y / y.sum()
        return dict(rank=spearman(x, y), points=float(50 * np.abs(x - y).sum()))
    qs = sorted(set(g.q)); odd = set(qs[::2])              # OPEN: every second question by id
    out['halves'] = pair(np.array([x in odd for x in g.q]), np.array([x not in odd for x in g.q]))
    ms = sorted(set(g.model))
    out['models'] = {a + ' | ' + b: pair(g.model == a, g.model == b) for i, a in enumerate(ms) for b in ms[i + 1:]}
    if all(a.get('all_names') is not None for a in g.answers):
        tot = sum(a['all_names'] for a in g.answers)
        out['outside'] = sum(a['outside_names'] for a in g.answers) / tot if tot else None
    out['buyers'] = buyers(g.M, g.answers)
    out['_part'] = (s, f['_hist'], float(f['_real'] @ s.lg))
    return out


def block(keys, R):
    use = [k for k in keys if 'left_out' not in R[k]]
    if len(use) < 8:
        return dict(groups=len(use), left_out='fewer than 8 groups')
    out = dict(groups=len(use))
    for fig in ('largest_named', 'largest_draw', 'largest_diff', 'three_real', 'three_draw', 'three_diff'):
        v = np.array([R[k][fig] for k in use])
        out[fig] = dict(mean=float(v.mean()), low=float(v.min()), q1=float(np.percentile(v, 25)), median=float(np.median(v)),
                        q3=float(np.percentile(v, 75)), high=float(v.max()), below_zero=int((v < -1e-9).sum()))
    p = [R[k]['_part'] for k in use]
    out['exponent'] = exponent(p)
    out['exponent_range'] = spread([exponent(p[:i] + p[i + 1:]) for i in range(len(p))])
    return out


def score(groups):
    R = {g.key: one_group(g) for g in sorted(groups, key=lambda g: g.key)}
    by = {g.key: g for g in groups}
    B = [k for k in R if by[k].block == 'B']; C = [k for k in R if by[k].block == 'C']
    out = {'blocks': {'B': block(B, R), 'B surely listed': block([k for k in B if by[k].sure], R), 'C': block(C, R)}}
    for s in sorted({by[k].study for k in C}):
        out['blocks']['C ' + s] = block([k for k in C if by[k].study == s], R)
    out['groups'] = {k: {a: b for a, b in v.items() if a[0] != '_'} for k, v in R.items()}
    return out


# ---------- the files ----------
def short_name_counts(text, start, alias, nxt=None, prv=None, region=None):
    """False if the word right before or right after shows another sense."""
    nxt, prv, region = nxt or NEXT_WORD, prv or PREV_WORD, region or THE_REGION
    after = re.match(r"[ \t\-*_]*([A-Za-z][A-Za-z.]*)", text[start + len(alias):])
    before = re.search(r"([A-Za-z][A-Za-z.]*)[ \t\-*_]*$", text[max(0, start - 40):start])
    a = after.group(1).lower().rstrip('.') if after else ''; b = before.group(1).lower() if before else ''
    if a and a in nxt.get(alias, '').split(): return False
    if b and b in prv.get(alias, '').split(): return False
    if b == 'the' and a in region.get(alias, '').split(): return False
    return True


def table(t): return list(csv.DictReader(io.StringIO(t.lstrip('\ufeff'))))


def load(get):
    """get(key) gives the text of a pinned file. Returns the groups."""
    G = []; notes = {}
    # block A, November
    raw = {}
    for line in get('v40_raw').splitlines():
        if line.strip():
            j = json.loads(line); raw[j['call_id']] = j.get('text') or ''
    al = [r for r in table(get('v40_airlines'))]
    air = {r['holder']: float(r['holder_share_pct']) for r in al if r['code'] == r['holder']}
    owner = {r['code']: r['holder'] for r in al}
    banks = {r['HOLDER']: float(r['share_pct']) for r in table(get('v40_banks'))}
    cap1 = [r['HOLDER'] for r in table(get('v40_banks')) if r['brand'] == 'Capital One']
    if cap1: owner['DISCOVER'] = cap1[0]
    for b in banks: owner[b] = b
    calls = {r['call_id']: r for r in table(get('v40_answers'))
             if r['kind'] == 'recommendation' and r['condition'] == 'S0' and r['slot'] != 'M5X'}
    named = {m: defaultdict(set) for m in ('main', 'full names only', 'every short name')}
    td = 0
    for r in table(get('v40_mentions')):
        if r['call_id'] not in calls or r['kind'] not in ('current', 'control') or r['entity'] not in owner: continue
        b = owner[r['entity']]; st = int(r['start']); tx = raw[r['call_id']]
        if tx[st:st + len(r['alias'])] != r['alias']: raise SystemExit('a mention is not at its place')
        if r['alias'] == 'TD': td += 1; continue
        short = r['ambiguous'] == 'True' and calls[r['call_id']]['category'] == 'airline'
        named['every short name'][r['call_id']].add(b)
        if not short: named['full names only'][r['call_id']].add(b)
        if not short or short_name_counts(tx, st, r['alias']): named['main'][r['call_id']].add(b)
    notes['td_alone'] = td
    def ans(cat, how):
        return [dict(model=c['slot'], question=c['probe_id'], run=c['run'], named=named[how][i])
                for i, c in calls.items() if c['category'] == cat]
    for how in named:
        G.append(Group('airlines_nov' + ('' if how == 'main' else ' / ' + how), 'A' if how == 'main' else 'A2', 'v0.40',
                       list(air), list(air.values()), ans('airline', how)))
    G.append(Group('banks_nov', 'A', 'v0.40', list(banks), list(banks.values()), ans('bank', 'main')))
    # coded files of v0.71 to v0.73
    def coded(rows, listed, tr=lambda c: c):
        o = []
        for r in rows:
            codes = [tr(c) for c in r['codes'].split('|') if c]
            o.append(dict(model=r['model'], question=r['question'], run=r['run'], named={c for c in codes if c in listed},
                          all_names=len(codes), outside_names=sum(c not in listed for c in codes)))
        return o
    v73 = defaultdict(list); v72 = defaultdict(list)
    for r in table(get('v73_coded')): v73[r['category']].append(r)
    for r in table(get('v72_coded')): v72[r['category']].append(r)
    b73 = defaultdict(dict); b72 = defaultdict(dict)
    for r in table(get('v73_brands')): b73[r['category']][r['brand']] = float(r['sales'])
    for r in table(get('v72_brands')): b72[r['category']][r['brand']] = float(r['liters'])
    own = {}
    for b in b73['airlines']:
        for r in al:
            if b in [r['name']] + r['aliases'].split('|'): own[b] = float(r['brand_share_pct'])
    G.append(Group('airlines_dec', 'A', 'v0.73', list(own), list(own.values()), coded(v73['airlines'], own)))
    for c in ('restaurants', 'clothing', 'stores', 'furniture', 'investing'):
        G.append(Group(c, 'C', 'v0.73', list(b73[c]), list(b73[c].values()), coded(v73[c], b73[c])))
    for c in b72:
        G.append(Group(c, 'C', 'v0.72', list(b72[c]), list(b72[c].values()), coded(v72[c], b72[c])))
    # cities
    share = defaultdict(dict); clash = defaultdict(float)
    for r in table(get('v71_pairs')):
        if float(r['share']) > 0 and r['name_clash'] == '0': share[r['city']][r['bank']] = float(r['share'])
    cr = defaultdict(list)
    for r in table(get('v71_coded')): cr[r['city']].append(r)
    for c, l in share.items():
        if len(l) >= 8 and sum(l.values()) >= 0.60:
            G.append(Group('city ' + c, 'B', 'v0.71', list(l), list(l.values()), coded(cr[c], l), sure=max(l.values()) >= 1 - sum(l.values())))
    # v0.44
    ph = defaultdict(lambda: defaultdict(set)); info = {}
    for r in table(get('v44_phase_b')):
        if r['condition'] != 'S0': continue
        info[(r['substrate'], r['call_id'])] = r
        if r['mentioned'] == '1': ph[r['substrate']][r['call_id']].add(r['brand'])
    for c in ('INS', 'GRO', 'PHA'):
        l = {}
        for r in table(get('v44_' + c)):
            try: v = float(r['metric_value'])
            except ValueError: continue                    # a closed brand has a date there
            if c == 'PHA' and not r['metric_unit'].endswith(EXCLUDED_PHARMACY): continue
            if v > 0 and not (c == 'INS' and '%' not in r['metric_unit']): l[r['unit_id']] = v
        G.append(Group(c, 'C', 'v0.44', list(l), list(l.values()),
                       [dict(model=r['model'], question=r['frame_id'], run=r['run'], named=ph[c][i]) for (s, i), r in info.items() if s == c]))
    return G, notes
