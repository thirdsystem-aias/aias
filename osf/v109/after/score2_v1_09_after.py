#!/usr/bin/env python3
"""Second scorer of v1.09, corrected copy made AFTER the score of December 26, 2026 (DEVIATIONS, Entry 3).

One change against the locked review/score2_v1_09.py: where a figure is worked out again with something
left out and its exponent lies outside -1.0 to 4.0, the range now shows that edge. The locked version
left such a value out of the range. It also writes its answer to another file. The rest is the locked text:

Second scorer of v1.09, written from the registration text alone.

It shares no code with the first scorer. Where the text leaves a choice open, the
choice taken here is marked OPEN and listed in the review.

The version written before the first scorer was opened is the first commit of this file.
Three things changed afterwards, before any real answer was counted: the word lists for
short airline names are the registered ones (config_v1_09.py), the part of reach that the
curve accounts for is taken over every brand of the list, and draw_chances uses fewer
steps, for speed. The comparison at the end was added then too.
"""
import csv, io, json, math, re, sys
from collections import defaultdict
import numpy as np
from scipy.optimize import brentq
from scipy.stats import rankdata

LO, HI = -1.0, 4.0
EXCLUDED_PHARMACY = 'Rx revenue'          # the two networks with another measure are left out

# The registered word lists, copied by hand; the rule that uses them is written anew below.
NOT_BEFORE = {'United': 'States Kingdom Arab Nations',
              'American': 'carrier carriers airline airlines traveler travelers traveller travellers flyer flyers flier fliers '
                          'passenger passengers consumer consumers customer customers market aviation airport airports city cities '
                          'public people families skies company companies domestic Express Southwest',
              'Southwest': 'region states US U.S United'}
NOT_AFTER = {'American': 'North South Latin Central Native African Asian', 'Southwest': 'the American',
             'Alaska': 'to in from of across within throughout serving'}


# ---------- arithmetic ----------

def draw_chances(weights, kmax):
    """P[k, i]: chance that brand i is among the first k drawn one after another,
    each time in proportion to weight among those left. Uses arrival times: brand i
    arrives at an exponential time with rate w_i, and the order of arrival is the draw."""
    w = np.asarray(weights, float)
    n = len(w)
    w = w / w.max()
    lo = math.log(1e-17 / w.sum()); hi = math.log(45.0 / w.min())
    u = np.linspace(lo, hi, max(300, int((hi - lo) / 0.15)))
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
    edge = {'below the range': LO, 'above the range': HI}        # the one change made after the score
    v = [edge.get(x, x) for x in vals if x is not None]
    return [min(v), max(v)] if v else None


def buyers(M, answers):
    """Runs of a model as buyers."""
    runs = defaultdict(list)
    for r, a in enumerate(answers): runs[(str(a['model']), str(a['run']))].append(r)
    if len(runs) < 15 or min(len(v) for v in runs.values()) < 4:
        return None
    X = np.array([M[v].sum(0) for _, v in sorted(runs.items())])
    m = np.array([len(v) for _, v in sorted(runs.items())], float)
    rate = M.mean(0); on = rate > 0                        # brands never named have no repeat; they count in the part of reach
    every = (X > 0).mean(0); reach = every[on]; repeat = np.array([X[X[:, i] > 0, i].mean() for i in np.where(on)[0]])
    p = rate[on]
    curve = lambda r: (1 - (1 - r)[None, :] ** m[:, None]).mean(0)
    c_reach = curve(p)
    c_repeat = (p * m.mean()) / c_reach
    def part(y, c):                                        # OPEN: 1 - squared misses / squared differences
        t = ((y - y.mean()) ** 2).sum()
        return None if t < 1e-15 else float(1 - ((y - c) ** 2).sum() / t)
    return dict(runs=len(runs), corr=pearson(reach, repeat), corr_curve=pearson(c_reach, c_repeat),
                part_reach=part(every, curve(rate)), part_repeat=part(repeat, c_repeat),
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
def short_name_counts(text, start, alias):
    """False if the word right before or right after, one space away, shows another sense."""
    marks = '.,;:!?()[]"\'*_'
    m = re.match(r' ([^ \n]*)', text[start + len(alias):]); after = m.group(1).strip(marks) if m else ''
    m = re.search(r'([^ \n]*) $', text[:start]); before = m.group(1).strip(marks) if m else ''
    if alias == 'American' and text[:start].endswith('-'): return False
    if after and after.lower() in NOT_BEFORE.get(alias, '').lower().split(): return False
    return not (before and before.lower() in NOT_AFTER.get(alias, '').lower().split())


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


# ---------- the comparison (added after the first scorer was opened; the arithmetic above stands as it was frozen) ----------
TOL = 1.0e-4                                 # the first scorer prints four decimals


def pairs_of(first, mine, places):
    """(what, first's figure, ours) for every figure that both print."""
    G, out = mine['groups'], []
    key = {'city_' + p: 'city ' + c for c, p in places.items()}
    def add(w, a, b): out.append((w, a, b))
    def rng(w, d, field, ours):
        v = [x for p in ('each_brand', 'each_question', 'each_model') for x in (d.get(p) or {}).get(field) or []]
        if v: add(w, min(v), ours[0]); add(w, max(v), ours[1])
    used = {i for b in 'ABC' for i in first['blocks'][b]['by_group']}
    add('groups used', len(used), sum('left_out' not in v for k, v in G.items() if ' / ' not in k))
    for b in 'ABC':
        for i, f in first['blocks'][b]['by_group'].items():
            m = G.get(key.get(i, i))
            if m is None or 'left_out' in m: add(i + ': used', True, False); continue
            def a(w, x, y, i=i): add(i + ': ' + w, x, y)
            a('answers', f['answers'], m['answers']); a('mentions', f['mentions'], m['mentions'])
            t = f['three_best_sellers']
            for x, y in (('sales_part', 'three_part_of_list'), ('part_of_mentions', 'three_real'), ('by_share', 'three_draw'), ('gap_points', 'three_diff')): a('three ' + x, t[x], m[y])
            if 'best_seller' in f:
                for x, y in (('sales_part', 'largest_part_of_list'), ('named_in', 'largest_named'), ('by_share', 'largest_draw'), ('gap_points', 'largest_diff')): a('largest ' + x, f['best_seller'][x], m[y])
                rng(i + ': largest, left out', f['without'], 'best_gap_points', m['largest_diff_range_question_model'])
            for x, y in (('sales', 'list'), ('by_share', 'draw'), ('answers', 'real')):
                for p, q in (('top', 'largest'), ('three', 'three'), ('index', 'squares')): a('concentration ' + x + ' ' + p, f['concentration'][x][p], m[y][q])
            e = m['exponent']
            a('exponent', f['exponent'], {'below the range': LO, 'above the range': HI}.get(e, e) if isinstance(e, str) else e)
            if m['exponent_range']: rng(i + ': exponent, left out', f['without'], 'exponent', m['exponent_range'])
            rng(i + ': three, left out', f['without'], 'three_gap_points', m['three_diff_range'])
            h = f['steadiness']['halves_of_the_questions']; hm = m['halves']
            if h and hm: a('halves rank', h['rank'], hm['rank']); a('halves points', h['moved_points'], hm['points'])
            p = f['steadiness']['pairs_of_models']; pm = [v for v in m['models'].values() if v]
            if p and pm:
                r = [v['rank'] for v in pm if v['rank'] is not None]
                a('models rank', p['rank'], sum(r) / len(r) if r else None); a('models points', p['moved_points'], sum(v['points'] for v in pm) / len(pm))
            o = f['names_outside_the_list']
            if o and o['names']: a('outside', o['outside_the_list'] / o['names'], m['outside'])
            d = f['runs_as_buyers']; md = m['buyers']
            a('look at runs made', 'skipped' not in d, md is not None)
            if md and 'skipped' not in d:
                for x, y in (('runs', 'runs'), ('reach_with_repeat', 'corr'), ('reach_with_repeat_on_the_curve', 'corr_curve'), ('reach_explained_by_the_curve', 'part_reach'),
                             ('repeat_explained_by_the_curve', 'part_repeat'), ('brands_under_the_curve', 'under'), ('brands_over_the_curve', 'over')): a('runs ' + x, d[x], md[y])
    for r, k in (('full', 'full names only'), ('short', 'every short name')):
        f = first['blocks']['A']['airlines_nov_other_readings'][r]; m = G['airlines_nov / ' + k]
        for w, x, y in (('exponent', f['exponent'], m.get('exponent')), ('largest', f['best_seller']['gap_points'], m['largest_diff']), ('three', f['three_best_sellers']['gap_points'], m['three_diff'])): add('airlines ' + k + ' ' + w, x, y)
    c = first['blocks']['C'].get('by_study') or {}
    B = [('B', first['blocks']['B'], 'B'), ('B surely', first['blocks']['B'].get('cities_where_the_largest_bank_is_surely_listed') or {}, 'B surely listed'), ('C', first['blocks']['C'], 'C')]
    for n, f, k in B + [('C ' + s, v, 'C ' + s) for s, v in c.items()]:
        m = mine['blocks'].get(k, {}); add('block ' + n + ' groups', f.get('groups', 0), m.get('groups', 0))
        add('block ' + n + ' average', bool(f.get('average')), 'left_out' not in m)
        if not f.get('average') or 'left_out' in m: continue
        for x, y in (('best_seller_gap_points', 'largest_diff'), ('three_best_sellers_gap_points', 'three_diff')):
            for p, q in (('average', 'mean'), ('lowest', 'low'), ('quarter', 'q1'), ('middle', 'median'), ('three_quarters', 'q3'), ('highest', 'high'), ('below_zero', 'below_zero')): add('block ' + n + ' ' + y + ' ' + p, f[x][p], m[y][q])
        for x, y in (('best_seller_named_in', 'largest_named'), ('best_seller_by_share', 'largest_draw'), ('three_part_of_mentions', 'three_real'), ('three_by_share', 'three_draw')): add('block ' + n + ' ' + x, f[x], m[y]['mean'])
        add('block ' + n + ' exponent', f['exponent']['together'], m['exponent'])
        for j in (0, 1): add('block ' + n + ' exponent, one group left out', f['exponent']['without_each_group'][j], m['exponent_range'][j])
    return out


def differs(a, b):
    if isinstance(a, bool) or isinstance(b, bool) or a is None or b is None or isinstance(a, str) or isinstance(b, str): return a != b
    return abs(a - b) > TOL


def main(argv):
    import hashlib, subprocess
    from pathlib import Path
    if len(argv) == 4 and argv[0] == '--files':           # tests: made-up files, the first scorer's made-up result, our output
        d = Path(argv[1]); get = lambda k: (d / (k + '.txt')).read_text(encoding='utf-8'); fp, save = Path(argv[2]), Path(argv[3])
    elif not argv:
        study = Path(__file__).resolve().parents[1]; fp = study / 'data' / 'v109_results.json'; save = Path(__file__).resolve().parent / 'v109_second_scorer_after.json'
        if not fp.exists() or not (study / 'anchor' / 'osf_anchor_v1_09.json').exists():
            sys.exit('REFUSED: no anchor or no result of the first scorer; nothing is counted before the lock')
        pins = json.loads((study / 'prereg' / 'inputs_v1_09.json').read_text())['files']
        def get(k):
            r = subprocess.run(['git', 'show', pins[k]['commit'] + ':' + pins[k]['path']], cwd=study, capture_output=True)
            if r.returncode or hashlib.sha256(r.stdout).hexdigest() != pins[k]['sha256']: sys.exit('REFUSED: ' + k + ' is not the pinned file')
            return r.stdout.decode('utf-8')
    else:
        sys.exit('score2_v1_09.py [--files DIR FIRST_RESULT.json OUT.json]')
    groups, notes = load(get)
    mine = score(groups); first = json.loads(fp.read_text(encoding='utf-8'))
    P = pairs_of(first, mine, {r['city']: r['place'] for r in table(get('v71_cities'))})
    P.append(('rows of a bare TD', (first['blocks']['A']['by_group'].get('banks_nov', {}).get('rows_not_counted') or {}).get('a bare TD', 0), notes['td_alone']))
    bad = [p for p in P if differs(p[1], p[2])]
    for p in bad: print('  %s: first %s, second %s' % p)
    save.write_text(json.dumps({'compared': len(P), 'different': len(bad), 'answer': 'DIFFERENT' if bad else 'SAME',
                                'differences': [list(p) for p in bad]}, indent=1) + '\n', encoding='utf-8')
    print(('DIFFERENT' if bad else 'SAME') + ': %d figures compared, %d differ by more than %g' % (len(P), len(bad), TOL))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
