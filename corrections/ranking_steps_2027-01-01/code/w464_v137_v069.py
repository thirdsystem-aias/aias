"""W464. v1.37 under several ways of pooling ranks, and v0.69 with partners chosen by two rules. Own statistics; imports no study program.
Inputs: named.json (dump_v137.py) and the committed files of v0.69. Usage: python w464_v137_v069.py REPO named.json OUT.json"""
import csv, io, json, subprocess, sys
import numpy as np
REPO, NAMED, OUT = sys.argv[1:4]
W = json.load(open(NAMED)); DATA, NAME = W['data'], W['name']; R = {}
def say(k, v): R[k] = v; print(k, '|', v, flush=True)
rng = np.random.default_rng(464)

def rank(v):
    v = np.round(np.asarray(v, float), 10); s = np.sort(v)
    return (np.searchsorted(s, v, 'left') + np.searchsorted(s, v, 'right') + 1) / 2
class Cat:
    def __init__(self, c):
        a = DATA[c]; self.c = c; self.h = np.array([x['half'] for x in a]); self.m = np.array([x['model'] for x in a]); self.q = np.array([str(x['probe']) for x in a])
        al = sorted({b for x in a for b in x['named']}); Y = np.array([[b in set(x['named']) for b in al] for x in a], float)
        ok = (Y[self.h == 'A'].mean(0) >= .1 - 1e-9) & (Y[self.h == 'B'].mean(0) >= .1 - 1e-9)
        self.u = [b for b, k in zip(al, ok) if k]; self.Y = Y[:, ok]; self.iu = np.triu_indices(len(self.u), 1)
def ratio(Y, m):
    """log of times together over times expected from naming rates within each model, one constant per category, half a count added"""
    O = Y.T @ Y; E = np.zeros_like(O)
    for z in set(m): S = Y[m == z]; E += np.outer(S.sum(0), S.sum(0)) / len(S)
    i = np.triu_indices(len(O), 1); L = np.log((O + .5) / (E * O[i].sum() / E[i].sum() + .5)); np.fill_diagonal(L, 0); return L
def inside(Y, m, q):
    """together in one run against together across the runs of the same question to the same model"""
    n = Y.shape[1]; O = np.zeros((n, n)); E = np.zeros((n, n)); lab = np.char.add(np.char.add(m, '|'), q)
    for z in np.unique(lab):
        S = Y[lab == z]
        if len(S) > 1: o = S.T @ S; t = S.sum(0); O += o; E += (np.outer(t, t) - o) / (len(S) - 1)
    L = np.log((O + .5) / (E + .5)); np.fill_diagonal(L, 0); return L
def no_brand(L):
    """each brand's general tendency taken out: normal equations of a mean and one effect per brand, over ordered pairs"""
    k = len(L); off = ~np.eye(k, dtype=bool); i, j = np.nonzero(off); M = np.zeros((len(i), k)); r = np.arange(len(i)); M[r, i] += 1; M[r, j] += 1
    c = np.linalg.solve(M.T @ M, M.T @ L[i, j]); X = L - c[:, None] - c[None]; np.fill_diagonal(X, 0); return X
WAYS = {'as scored: ranks divided by the number of pairs': 1.0, 'ranks not divided': 0.0}
def pooled(P, power):
    u = v = w = 0
    for a, b in P:
        x, y = rank(a), rank(b); x, y = x - x.mean(), y - y.mean(); d = len(x) ** (2 * power); u += (x * y).sum() / d; v += (x * x).sum() / d; w += (y * y).sum() / d
    return u / np.sqrt(v * w)
def standard(P):
    n = [len(a) for a, _ in P]; r = [np.corrcoef(rank(a), rank(b))[0, 1] for a, b in P]; return float(np.average(r, weights=n)), float(np.mean(r))
sb = lambda r: 2 * r / (1 + r)
D = {c: Cat(c) for c in DATA}; KEEP = [d for d in D.values() if len(d.u) >= 5]; PROD = [d for d in KEEP if d.c.startswith('v')]; SERV = [d for d in KEEP if not d.c.startswith('v')]
say('categories, brands, pairs', [len(KEEP), sum(len(d.u) for d in KEEP), sum(len(d.iu[0]) for d in KEEP)])
def maps(f, L): return [[f(d, d.h == x) for d in L] for x in 'AB']
F = {'registered departures (brand tendency out)': lambda d, k: no_brand(ratio(d.Y[k], d.m[k])), 'plain log ratio (brand tendency in; the measure of the rival table)': lambda d, k: ratio(d.Y[k], d.m[k]),
     'left once question and model are fixed': lambda d, k: no_brand(inside(d.Y[k], d.m[k], d.q[k]))}
for n, f in F.items():
    for g, L in (('all', KEEP), ('products', PROD), ('services', SERV)):
        A, B = maps(f, L); P = [(a[d.iu], b[d.iu]) for a, b, d in zip(A, B, L)]; o = {}
        for w, p in WAYS.items():
            r = pooled(P, p); hit = 0; N = 1000
            for _ in range(N):
                Q = []
                for a, b, d in zip(A, B, L): z = rng.permutation(len(b)); Q.append((a[d.iu], b[np.ix_(z, z)][d.iu]))
                hit += pooled(Q, p) >= r - 1e-12
            o[w] = dict(rho=round(float(r), 4), reliability=round(float(sb(r)), 4), p=round((hit + 1) / (N + 1), 4))
        s = standard(P); o['mean of category correlations, weighted by pairs; plain; both stepped up'] = [round(x, 4) for x in s] + [round(sb(x), 4) for x in s]
        say(f'{n} | {g}', o)
        if n.startswith('left') and g == 'all': say('left inside a question, by category (rho, pairs)', {d.c: [round(float(np.corrcoef(rank(a), rank(b))[0, 1]), 3), len(a)] for d, (a, b) in zip(L, P)})

# ---------------- v0.69
show = lambda p: subprocess.run(['git', '-C', REPO, 'show', 'af619b10:osf/v69/' + p], capture_output=True, check=True).stdout.decode('utf-8-sig')
tab = lambda p: list(csv.DictReader(io.StringIO(show(p))))
pr, co = tab('prereg/predictions_v0_69.csv'), tab('data/v69_coded.csv'); print('coded columns', list(co[0])); ck = 'category' if 'category' in co[0] else 'substrate'; bk = next(k for k in ('brand_id', 'missing', 'unit') if k in co[0])
A = {}
for r in co: A.setdefault((r[ck], r[bk]), []).append(r['offered'])
say('v0.69: brands asked, answers', [len(A), sum(map(len, A.values()))]); units = {}
for p in pr: units.setdefault(p['category'], []).append(p['unit'])
sh = lambda c, u, x: np.mean([o == x for o in A[c, u]])
def el(c, u, x): return np.mean([sh(c, z, x) for z in units[c] if z not in (u, x)])
def rival(f, closed='Rite Aid'):
    out = {}
    for p in pr:
        d = D[p['category']]; i = d.u.index(p['unit']); a, b = TAB[f][d.c]; best = [((a[i, j] + b[i, j]) / 2, x) for j, x in enumerate(d.u) if j != i and NAME[f'{d.c}|{x}'] != closed and a[i, j] * b[i, j] > 0 and a[i, j] + b[i, j] > 0]
        if best: out[d.c, p['unit']] = max(best)[1]
    return out
TAB = {n: {d.c: [f(d, d.h == x) for x in 'AB'] for d in KEEP} for n, f in list(F.items())[:2]}
def test(riv, only=None, B=10000):
    rows = [(p['category'], sh(p['category'], p['unit'], x), el(p['category'], p['unit'], x), sh(p['category'], p['unit'], p['biggest']), sh(p['category'], p['unit'], p['beside'])) for p in pr if (x := riv.get((p['category'], p['unit']))) and (only is None or (p['category'], p['unit']) in only)]
    M = 100 * np.array([r[1:] for r in rows], float); c = np.array([r[0] for r in rows]); df = np.c_[M[:, 0] - M[:, 1], M[:, 0] - M[:, 2], M[:, 0] - M[:, 3]]; gr = [np.flatnonzero(c == z) for z in dict.fromkeys(c)]
    bt = np.array([df[np.concatenate([g[rng.integers(0, len(g), len(g))] for g in gr])].mean(0) for _ in range(B)]); ci = np.percentile(bt, [2.5, 97.5], axis=0)
    cat = np.array([df[np.concatenate([gr[j] for j in rng.integers(0, len(gr), len(gr))])].mean(0) for _ in range(B)]); cc = np.percentile(cat, [2.5, 97.5], axis=0); f = lambda j: [round(float(x), 2) for x in (df[:, j].mean(), *ci[:, j])]
    return dict(brands=len(rows), partner=round(float(M[:, 0].mean()), 2), elsewhere=round(float(M[:, 1].mean()), 2), most_named=round(float(M[:, 2].mean()), 2), beside=round(float(M[:, 3].mean()), 2), gain=f(0), against_most_named=f(1),
                against_beside=f(2), against_most_named_categories_resampled=[round(float(x), 2) for x in cc[:, 1]], never=int((M[:, 0] == 0).sum()))
froz = {(p['category'], p['unit']): p['rival'] for p in pr if p['rival']}; adj, pla = (rival(n) for n in list(F)[:2])
say('frozen partners', test(froz)); say('partners by the plain ratio, rebuilt', [sum(pla.get(k) == v for k, v in froz.items()), len(froz), len(pla)]); say('partners by the departures', test(adj))
both = set(froz) & set(adj); say('brands with a partner under both rules; same partner; only departures; only frozen', [len(both), sum(froz[k] == adj[k] for k in both), len(set(adj) - set(froz)), len(set(froz) - set(adj))])
say('frozen, brands with both', test(froz, both)); say('departures, brands with both', test(adj, both)); say('partner is the most-named brand: frozen, departures', [sum(f.get((p['category'], p['unit'])) == p['biggest'] for p in pr) for f in (froz, adj)])
json.dump(R, open(OUT, 'w'), indent=1, ensure_ascii=False, default=float)
