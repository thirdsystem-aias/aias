"""Own program for the figures of the joint paper that are new, and for the registered ones.
Written without the locked scorers' statistics (scipy ranks, partial correlation by regression residuals, own draws and own seed).
Reads the locked codes and registries of v0.72 and v0.73 and writes only recompute.json beside this file."""
import csv, json, sys
from pathlib import Path
import numpy as np
from scipy.stats import rankdata, norm

W = Path(__file__).resolve().parents[2]
SEED, DRAWS = 346001, 20000


def rd(p):
    return list(csv.DictReader(open(p, encoding='utf-8')))


def study(v):
    reg, cod = rd(W / f'osf/v{v}/prereg/brands_v0_{v}.csv'), rd(W / f'osf/v{v}/data/v{v}_coded.csv')
    n, k = {}, {}
    for r in cod:
        n[r['category']] = n.get(r['category'], 0) + 1
        for b in set(r['codes'].split('|')):
            k[r['category'], b] = k.get((r['category'], b), 0) + 1
    d = {'cat': np.array([r['category'] for r in reg]), 'brand': np.array([r['brand'] for r in reg]), 'tie': np.array([r['tie'] == '1' for r in reg])}
    d['y'] = np.array([k.get((r['category'], r['brand']), 0) / n[r['category']] for r in reg])
    for c in (('liters', 'dollars', 'price', 'stores') if v == '72' else ('sales', 'ads', 'franchised', 'online')):
        d[c] = np.array([float(r[c]) if r[c] else np.nan for r in reg])
    d['answers'] = n
    return d


def ranks(m):
    """average ranks along the last axis, centered, divided by the number of brands"""
    r = rankdata(m, axis=-1)
    return (r - r.mean(-1, keepdims=True)) / m.shape[-1]


def pooled(blocks):
    """blocks: a list over categories of arrays (draws, variables, brands). Correlation of what is left of 0 and 1 after a regression on the rest."""
    z = np.concatenate([ranks(b) for b in blocks], -1)
    a, b = z[:, 0], z[:, 1]
    for j in range(2, z.shape[1]):
        c = z[:, j]
        for i in range(2, j):
            q = z[:, i]
            c = c - (c * q).sum(1, keepdims=True) / (q * q).sum(1, keepdims=True) * q
        z[:, j] = c
        cc = (c * c).sum(1, keepdims=True)
        a = a - (a * c).sum(1, keepdims=True) / cc * c
        b = b - (b * c).sum(1, keepdims=True) / cc * c
    return (a * b).sum(1) / np.sqrt((a * a).sum(1) * (b * b).sum(1))


def fit(d, cols, keep=None, draws=DRAWS, seed=SEED, q=(2.5, 97.5), least=5, y=None):
    x = np.array([d['y'] if c == 'y' and y is None else y if c == 'y' else d[c] for c in cols], float)
    ok = np.isfinite(x).all(0) & (True if keep is None else keep)
    g = [np.where(ok & (d['cat'] == c))[0] for c in dict.fromkeys(d['cat'])]
    g = [i for i in g if len(i) >= least]
    one = pooled([x[:, i][None] for i in g])[0]
    rng, out = np.random.default_rng(seed), []
    for _ in range(0, draws, 2000):
        m = min(2000, draws)
        out.append(pooled([np.moveaxis(x[:, i[rng.integers(len(i), size=(m, len(i)))]], 0, 1) for i in g]))
    b = np.concatenate(out)
    lo, hi = np.nanpercentile(b, q)
    return {'value': float(one), 'low': float(lo), 'high': float(hi), 'brands': int(sum(map(len, g))), 'categories': len(g), 'draws': len(b)}


def scores(x, cat):
    out = np.zeros(len(x))
    for c in set(cat):
        i = np.where(cat == c)[0]
        s = norm.ppf((rankdata(x[i]) - .5) / len(i))
        out[i] = s / s.std()
    return out


def answers(rng, u, d, ask):
    """The rival world of the review before the lock, written again from its description: a model picks names among the listed brands and some others by what it
    follows, with a lean a model and luck an answer."""
    y = np.zeros(len(u))
    for c in dict.fromkeys(d['cat']):
        i = np.where(d['cat'] == c)[0]
        o = max(4, len(i) // 3)
        w = 1.6 * np.r_[u[i], rng.normal(.8, 1, o)]
        lean = rng.normal(0, .5, (3, len(w)))
        for a in range(60):
            top = np.argsort(-(w + lean[a % 3] + .5 * rng.gumbel(size=len(w))))[:ask[c]]
            y[i[top[top < len(i)]]] += 1 / 60
    return y


def world(d, make, tests, ask, runs=300, draws=600):
    got = {t: [] for t in tests}
    for r in range(runs):
        rng = np.random.default_rng([346, r])
        y = answers(rng, make(rng), d, ask)
        for t, (cols, bar, also) in tests.items():
            a = fit(d, cols, draws=draws, seed=r, y=y)
            p = a['low'] > bar
            if also is not None and p:
                p = fit(d, cols, keep=also, draws=draws, seed=r, y=y)['low'] > bar
            got[t].append((a['value'], p))
    return {t: {'mean': float(np.mean([v for v, _ in x])), 'passes': float(np.mean([p for _, p in x])), 'runs': runs,
                'as_high_as_observed': float(np.mean([v >= OBS[t] for v, _ in x]))} for t, x in got.items()}


A, B = study('72'), study('73')
out = {'what': 'own program, December 23, 2026, after the results', 'seed': SEED, 'draws': DRAWS, 'study1': {}, 'study2': {}}
s, t = out['study1'], out['study2']
s['naming_liters'] = fit(A, ['y', 'liters'])
s['naming_dollars'] = fit(A, ['y', 'dollars'])
s['naming_stores'] = fit(A, ['y', 'stores'])
s['naming_price'] = fit(A, ['y', 'price'])
s['naming_price_given_liters'] = fit(A, ['y', 'price', 'liters'])
s['naming_price_given_dollars'] = fit(A, ['y', 'price', 'dollars'])
s['price_liters'] = fit(A, ['price', 'liters'])
s['price_dollars'] = fit(A, ['price', 'dollars'])
s['liters_dollars'] = fit(A, ['liters', 'dollars'])
s['naming_liters_975'] = fit(A, ['y', 'liters'], q=(1.25, 98.75), draws=40000)
s['naming_dollars_975'] = fit(A, ['y', 'dollars'], q=(1.25, 98.75), draws=40000)
both = (B['franchised'] + B['online']) == 0
t['naming_sales'] = fit(B, ['y', 'sales'])
t['naming_sales_975'] = fit(B, ['y', 'sales'], q=(1.25, 98.75), draws=100000)
t['naming_sales_untied'] = fit(B, ['y', 'sales'], keep=~B['tie'])
t['naming_ads_given_sales'] = fit(B, ['y', 'ads', 'sales'])
t['naming_ads_given_sales_second'] = fit(B, ['y', 'ads', 'sales'], keep=both)
t['sales_ads'] = fit(B, ['sales', 'ads'])
_r = ranks
ranks = lambda m: (lambda z: z / z.std(-1, keepdims=True).clip(1e-12))(_r(m))      # noqa: E731
t['ads_standardized_ranks'] = fit(B, ['y', 'ads', 'sales'])
ranks = lambda m: _r(m) * m.shape[-1]      # noqa: E731
t['ads_ranks_as_they_are'] = fit(B, ['y', 'ads', 'sales'])
ranks = _r
t['no_advertising_figure'] = [str(b) for b, a in zip(B['brand'], B['ads']) if not np.isfinite(a)]
# the spread of sales with and without the tied brands: does leaving them out narrow it?
lg = np.log(B['sales'])
sp = lambda k: float(np.sqrt(np.concatenate([(lg[k & (B['cat'] == c)] - lg[k & (B['cat'] == c)].mean()) ** 2 for c in set(B['cat'])]).mean()))      # noqa: E731
t['spread_of_log_sales'] = {'all': sp(np.ones(len(lg), bool)), 'untied': sp(~B['tie'])}
for k, v in list(s.items()) + list(t.items()):
    print(k, {a: round(b, 4) if isinstance(b, float) else b for a, b in v.items()} if isinstance(v, dict) else v, flush=True)
if '--worlds' in sys.argv:
    OBS = {'liters': s['naming_liters']['value'], 'price': s['naming_price_given_liters']['value'], 'sales': t['naming_sales']['value'], 'ads': t['naming_ads_given_sales']['value']}
    T1 = {'liters': (['y', 'liters'], .3, None), 'price': (['y', 'price', 'liters'], 0, None)}
    T2 = {'sales': (['y', 'sales'], .3, None), 'ads': (['y', 'ads', 'sales'], 0, both)}
    a1 = {c: 5 for c in set(A['cat'])}
    a2 = {c: 10 if c in ('restaurants', 'clothing', 'furniture', 'investing') else 5 for c in set(B['cat'])}
    L, P, D, S = scores(A['liters'], A['cat']), scores(A['price'], A['cat']), scores(A['dollars'], A['cat']), scores(B['sales'], B['cat'])
    w = out['worlds'] = {}
    w['s1 fame made of 0.6 liters, 0.3 price, 0.75 chance'] = world(A, lambda g: .6 * L + .3 * P + .75 * g.normal(size=len(L)), T1, a1)
    w['s1 fame made of 0.6 liters and chance, no part of price'] = world(A, lambda g: .6 * L + .8 * g.normal(size=len(L)), T1, a1)
    w['s1 follows dollars and chance, sees no price'] = world(A, lambda g: .7 * D + .7 * g.normal(size=len(L)), T1, a1)
    w['s1 pure chance'] = world(A, lambda g: g.normal(size=len(L)), T1, a1)
    w['s2 fame made of 0.6 sales, 0.8 chance'] = world(B, lambda g: .6 * S + .8 * g.normal(size=len(S)), T2, a2)
    w['s2 pure chance'] = world(B, lambda g: g.normal(size=len(S)), T2, a2)
    for k, v in w.items():
        print(k, {a: {x: round(z, 3) for x, z in b.items()} for a, b in v.items()}, flush=True)
Path(__file__).with_name('recompute.json').write_text(json.dumps(out, indent=1) + '\n')
