"""Recount, own code, Do Brand Scores Change: corrected drop, questions drawn again, the table of brands, S3's last column, the simulations. argv: part"""
import json, re, sys
from collections import Counter, defaultdict
import numpy as np
from lib import *
D = 'osf/v68/'
OLD, NEW = ['claude-opus-4-5', 'gpt-4o', 'gemini-2.5-flash-lite'], ['claude-fable-5-2', 'gpt-6-astra', 'gemini-4-carbon']
S = ['v19', 'v20', 'v21', 'v22', 'v23']


def runwise(v):
    ok = np.isfinite(v); n = ok.sum(-1)
    return np.where(n >= 2, np.where(ok, v, 0).sum(-1) / np.maximum(n, 1), np.nan)


def values(x, kind='score'):
    """x: ... brand, model, run, question"""
    k = x.sum(-1).astype(float); p = k.mean(-2) / 6; free = (p > 0) & (p < 1)
    with np.errstate(all='ignore'):
        if kind == 'kappa':
            a = x.sum(-3); v = 1 - (a * (3 - a)).sum(-1) / (36 * p * (1 - p))
        else:
            v = ((k - 6 * p[..., None, :]) ** 2).sum(-2) / (12 * p * (1 - p))
    v = runwise(np.where(free, v, np.nan))
    if kind != 'score':
        return v
    t = x.sum((-1, -2, -3))
    return np.where(t < 6, np.nan, np.where(t == 54, 100., 100 - v * 100 / 9))


def four(sq):
    """sq: draws x 8 x 8 cross products -> across, repeat, drop"""
    with np.errstate(all='ignore'):
        d = np.sqrt(np.einsum('dii->di', sq)); r = sq / d[:, :, None] / d[:, None]
    i, j = np.triu_indices(4, 1)
    a = r[:, :4, 4:].mean((1, 2)); o = r[:, i, j].mean(1); n = r[:, 4 + i, 4 + j].mean(1)
    g = np.sqrt(np.maximum(o, 0) * np.maximum(n, 0))
    return a, g, g - a


def drop(V, cat, draws=10000, seed=441):
    V = np.array(V); ok = np.isfinite(V).all(0); rng = np.random.default_rng(seed); e = b = 0
    for c in S:
        i = np.where(ok & (cat == c))[0]
        if len(i):
            e = e + sums(V[:, i], np.ones((1, len(i))), False)
            b = b + sums(V[:, i], wts(rng, len(i), draws), False)
    a, g, d = four(e); return int(ok.sum()), a[0], g[0], d[0], *np.nanpercentile(four(b)[2], [2.5, 97.5])


def data():
    rows = rd(D + 'data/v68_coded.csv'); vb = rd(D + 'data/v68_brands.csv')
    CN = dict(zip(['headphones', 'skincare', 'cosmetics', 'cars', 'premium spirits'], S))
    names = [(CN[r['category'].lower()], r['brand']) for r in vb]
    ids = sorted({r['brand'] for r in rows if r['substrate'] == 'v23'})
    v23 = dict(zip(ids, [b for s, b in names if s == 'v23']))
    ix = {n: i for i, n in enumerate(names)}
    fr = {s: sorted({r['frame_id'] for r in rows if r['substrate'] == s}) for s in S}
    X = {m: np.full((112, 12, 6), -1) for m in OLD + NEW}
    where = {}
    for r in rows:
        if r['model'] in X:
            n = v23[r['brand']] if r['substrate'] == 'v23' else r['brand']
            at = (r['model'], ix[r['substrate'], n], int(r['run']) - 1, fr[r['substrate']].index(r['frame_id']))
            X[at[0]][at[1:]] = int(r['mentioned']); where[r['call_id'], n] = at
    assert all((x >= 0).all() for x in X.values())
    return X, names, np.array([s for s, _ in names]), where


def rounds(X, kind='score'):
    return [values(np.stack([X[m] for m in M], 1)[:, :, 3 * q:3 * q + 3], kind) for M in (OLD, NEW) for q in range(4)]


part_ = sys.argv[1]
if part_ == 'data':
    X, names, cat, where = data()
    print('as registered: n, across, repeat, drop, interval', drop(rounds(X), cat))
    Z = {m: x.copy() for m, x in X.items()}; n = Counter()
    for l in open(D + 'data/v68_raw.jsonl', encoding='utf-8'):
        r = json.loads(l)
        if r['status'] != 'ok':
            continue
        t = re.sub(r'\s+', ' ', fold(re.sub(r'https?://\S+', ' ', r['text'])))
        for b, f in (('MAC Cosmetics', lambda h: 1 if re.search(r'(?<![A-Za-z])MAC(?![A-Za-z])', t) else h), ("L'Oréal Paris", lambda h: 1 if re.search(r"(?<![A-Za-z])l'?oreal(?![a-z])", t, re.I) else h),
                     ('Ford', lambda h: 0 if h and not re.search(r'(?<!Henry )(?<![A-Za-z])Ford(?![a-z])', t) else h), ('Patrón', lambda h: 0 if h and not re.search(r'(?<![A-Za-z])(Patron|PATRON)(?![A-Za-z])', t) else h)):
            at = where.get((r['call_id'], b))
            if at:
                h = Z[at[0]][at[1:]]; g = f(h)
                if g != h:
                    n[b, 'older' if at[0] in OLD else 'newest', int(g)] += 1; Z[at[0]][at[1:]] = g
    print('corrections', dict(n))
    print('all four corrected', drop(rounds(Z), cat))
    sh = lambda x: np.array([np.mean([x[m] for m in M], 0).mean((1, 2)) for M in (OLD, NEW)])
    mv = np.abs(sh(X) - sh(Z)).max(0); print('largest change of the share named', sorted(((round(float(v), 4), names[i][1]) for i, v in enumerate(mv) if v > 0), reverse=True))
    # questions and brands drawn again
    rng = np.random.default_rng(4410); st = np.stack([np.stack([X[m] for m in M], 1)[:, :, 3 * q:3 * q + 3] for M in (OLD, NEW) for q in range(4)])
    for kind in ('score',):
        out = []
        for _ in range(4000):
            sq = 0
            for c in S:
                i = np.where(cat == c)[0]; q = rng.integers(0, 6, 6)
                V = np.stack([values(x, kind) for x in st[:, i][..., q]]); ok = np.isfinite(V).all(0); w = wts(rng, len(i), 1)[:, ok]
                if w.sum() == 0:
                    continue
                V = V[:, ok]; R = np.stack([w @ below(v) - w.sum() / 2 for v in V], 1); sq = sq + np.einsum('dn,din,djn->dij', w, R, R)
            out.append(four(sq)[2][0])
        print('questions drawn too', kind, np.nanpercentile(out, [2.5, 97.5]), 'draws', len(out))
    # the table of brands
    V, W, I, J = np.array(rounds(X)), np.array(rounds(Z)), sh(X), sh(Z)
    t = open('papers/v0_68/v0_68_paper_draft.md', encoding='utf-8').read().split('# Appendix.')[1]
    H = {'Headphones': 'v19', 'Skincare': 'v20', 'Cosmetics': 'v21', 'Cars': 'v22', 'Premium spirits': 'v23'}; c = None; seen = []; bad = []
    f = lambda v: '–' if not np.isfinite(v).all() else f'{v.mean():.0f} ({v.min():.0f} to {v.max():.0f})'
    for l in t.splitlines():
        m = re.search(r'\\multicolumn\{5\}\{@\{\}l\}\{\\textbf\{(.+?)\}\}', l)
        if m:
            c = H[m[1]]; continue
        p = [x.strip().replace('\\%', '%') for x in l.replace(' \\\\', '').split('\\&' if 0 else ' & ')]
        if len(p) != 5 or not c:
            continue
        b = re.sub(r'\\textdagger(dbl)?\{\}', '', p[0]).strip(); A, B = (W, J) if 'corrected' in b else (V, I)
        i = names.index((c, 'MAC Cosmetics' if 'corrected' in b else b)); seen.append(b)
        me = [f(A[:4, i]), f(A[4:, i]), f'{100 * B[0, i]:.0f}%', f'{100 * B[1, i]:.0f}%']
        if me != p[1:]:
            bad.append((b, me, p[1:]))
    print('table of brands: rows', len(seen), 'distinct', len(set(seen)), 'errors', bad)
    for b in ('Rhode', 'Anastasia Beverly Hills'):
        i = [k for k, n in enumerate(names) if n[1] == b][0]; print(b, I[:, i])
if part_ == 'worlds':
    N, B = int(sys.argv[2]), 500
    pr = rd(D + 'prereg/power_inputs_v0_68.csv'); br = list(dict.fromkeys((r['substrate'], r['brand']) for r in pr)); cat = np.array([s for s, _ in br])
    P = {g: np.zeros((len(br), 3, 6)) for g in ('old', 'new')}
    for r in pr:
        P[r['generation']][br.index((r['substrate'], r['brand'])), int(r['model']), int(r['question'])] = float(r['p'])

    def sharp(p, k):
        x = np.clip(p, .005, .995); a = x ** k; return a / (a + (1 - x) ** k)
    O, Nw = sharp(P['old'], 1.3), sharp(P['new'], 1.3)

    def shuffle(g):
        q = Nw.copy()
        for c in S:
            i = np.where(cat == c)[0]; q[i] = Nw[g.permutation(i)]
        return q

    def keep(w):
        def f(g):
            q = shuffle(g); k = g.random(len(cat)) < w; q[k] = O[k]; return q
        return f

    def deal(g):
        q = O.copy()
        for c in S:
            i = np.where(cat == c)[0]
            for f in range(6):
                q[i, :, f] = O[i][:, g.permutation(3), f]
        return q
    W = {'nothing changes': lambda g: O, 'nine in ten keep': keep(.9), 'three in four keep': keep(.75), 'half keep': keep(.5), 'all of the change seen in the archive': lambda g: Nw, 'no brand keeps': shuffle,
         'NOT IN TABLE S1: model names dealt again': deal, 'NOT IN TABLE S1: same pattern, unequal noise': 'noise'}
    for w, f in W.items():
        res = {'score': [], 'kappa': []}
        for k in range(N):
            g = np.random.default_rng([4412, k]); o, nw = (sharp(O, 2.5), sharp(O, .4)) if f == 'noise' else (O, f(g))
            x = [(g.random((len(cat), 3, 3, 6)) < p[:, :, None]).astype(int) for p in [o] * 4 + [nw] * 4]
            for t in res:
                res[t].append(drop([values(y, t) for y in x], cat, B, k))
        for t, r in res.items():
            r = np.array(r); bar = .10 if t == 'score' else .15; lo, hi, rep = r[:, 4], r[:, 5], r[:, 2]
            con, sma, fal = (lo > 0) & (hi >= bar), (lo > 0) & (hi < bar), (lo <= 0) & (hi < bar) & (rep >= .4)
            print(f'{w:46s} {t:6s} drop {r[:, 3].mean():.3f} confirmed {con.mean():.3f} small {sma.mean():.3f} falsified {fal.mean():.3f} undetermined {1 - con.mean() - sma.mean() - fal.mean():.3f}', flush=True)
