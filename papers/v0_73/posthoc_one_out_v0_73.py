"""Post hoc, no verdict, by a second session's own code: how many single brands move each v0.73 label, with few and with many draws. Own code. The pooled rank correlation is a ratio of sums over industries,
so a brand left out only needs its own industry redrawn. Usage: posthoc_one_out_v0_73.py [DRAWS SEED]"""
import collections, csv, io, json, subprocess, sys
import numpy as np
from pathlib import Path
HERE = Path(__file__).resolve().parent; W = str(HERE.parents[1])
tab = lambda p: list(csv.DictReader(io.StringIO(subprocess.run(['git', '-C', W, 'show', 'HEAD:osf/v73/' + p], capture_output=True, check=True).stdout.decode())))
B, A = tab('prereg/brands_v0_73.csv'), tab('data/v73_coded.csv')
draws, seed = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (100000, 1)
n = collections.Counter(a['category'] for a in A); h = collections.Counter((a['category'], c) for a in A for c in set(a['codes'].split('|')))
D = [dict(cat=b['category'], brand=b['brand'], y=h[b['category'], b['brand']] / n[b['category']], s=float(b['sales']), a=float(b['ads']) if b['ads'] else None, sp=float(b['franchised']) + float(b['online']) > 0, tie=b['tie'] != '0') for b in B]
cats = list(dict.fromkeys(d['cat'] for d in D))
def rk(m):      # centred average ranks over the number of brands, by sorting distinct levels
    u, inv = np.unique(m[0] if False else m, return_inverse=True); L = len(u); inv = inv.reshape(m.shape)
    c = np.zeros((m.shape[0], L)); np.add.at(c, (np.arange(m.shape[0])[:, None], inv), 1)
    below = np.cumsum(c, 1) - c; r = np.take_along_axis(below + (c + 1) / 2, inv, 1)
    return (r - r.mean(1, keepdims=True)) / m.shape[1]
def sums(rows, keys, rng):
    if len(rows) < 5:
        return None
    V = [np.array([d[k] for d in rows], float) for k in keys]; o = []
    ix0 = np.arange(len(rows))[None]
    for ix in [ix0] + [rng.integers(0, len(rows), (min(20000, draws - i), len(rows))) for i in range(0, draws, 20000)]:
        R = [rk(v[ix]) for v in V]; o.append(np.array([(R[i] * R[j]).sum(1) for i in range(len(R)) for j in range(i, len(R))]))
    return np.concatenate(o, 1)
def low(parts, partial):
    t = sum(p for p in parts if p is not None)
    if partial:
        yy, ya, ys, aa, as_, ss = t; v = (ya - ys * as_ / ss) / np.sqrt((yy - ys ** 2 / ss) * (aa - as_ ** 2 / ss))
    else:
        yy, ys, ss = t; v = ys / np.sqrt(yy * ss)
    return float(v[0]), float(np.percentile(v[1:], 2.5)), float(np.percentile(v[1:], 97.5))
rng = np.random.default_rng(seed); out = {}
def run(rows0, partial):
    keys = ('y', 'a', 's') if partial else ('y', 's'); bar = 0. if partial else .30
    rows = [d for d in rows0 if not partial or d['a'] is not None]; C = {c: [d for d in rows if d['cat'] == c] for c in cats}
    full = {c: sums(C[c], keys, rng) for c in cats}; use = [c for c in cats if full[c] is not None]
    base = low(full.values(), partial); r = {}
    for c in use:
        for d in C[c]:
            p = sums([x for x in C[c] if x is not d], keys, rng); r[d['brand']] = low([p if k == c else full[k] for k in cats], partial)
    return base, r, sum(len(C[c]) for c in use)
b, r, m = run(D, False); u = [k for k, v in r.items() if v[1] <= .30]; out['sales_not_confirmed'] = sorted(u); print('SALES base', b, 'brands', m, '| not confirmed:', len(u), sorted(u))
b, r, m = run(D, True); u = [k for k, v in r.items() if v[1] > 0]; out['ads_main_interval_above_zero'] = sorted(u); print('ADS base', b, 'brands', m, '| main interval above zero:', len(u), sorted(u))
sec = [d for d in D if not d['sp']]; b2, r2, m2 = run(sec, True); print('ADS second condition, lowest lower end with one brand out:', min(v[1] for v in r2.values()))
T = {d['brand'] for d in D if d['tie']} | {'Crocs', 'Nike', 'Delta', 'Frontier'}; F = [d for d in D if d['brand'] not in T]
b, r, m = run(F, True); print('15 out, ADS', b, m, 'one more out above zero:', [k for k, v in r.items() if v[1] > 0])
b, r, m = run(F, False); print('15 out, SALES', b, m, 'one more out above the bar:', [k for k, v in r.items() if v[1] > .30])
json.dump({'label': 'post hoc, no verdict', 'made': 'December 23, 2026, after the result', 'draws': draws, 'seed': seed, **out}, open(HERE / 'posthoc_one_out_v0_73.json', 'w'), indent=1, ensure_ascii=False)
