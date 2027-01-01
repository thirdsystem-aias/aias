"""Cold check of v1.37 H3 with own arithmetic. Only the study's pinned loader is used for the answers (named sets) and the registry (tiers)."""
import sys, itertools, math, json
from collections import defaultdict
import numpy as np
sys.dont_write_bytecode = True
S = sys.argv[1]  # the folder osf/methodology/v1_37 of a checkout of tag v1.37-prereg-r1 or later
sys.path.insert(0, S + '/scripts')
import archive_inputs as I
reg = I.product_registry(); tier = {(c, u): d['tier'] for c, us in reg.items() for u, d in us.items() if d['tier']}
def cat(ans, c, floor=.10):
    names = sorted({b for a in ans for b in a['named']}); n = len(ans)
    br = [b for b in names if sum(b in a['named'] for a in ans) / n >= floor - 1e-12 and (c, b) in tier]
    if len(br) < 5 or len({tier[c, b] for b in br}) < 2: return None
    models = sorted({a['model'] for a in ans}); P = list(itertools.combinations(br, 2)); obs, ex = {}, {}
    for x, y in P:
        obs[x, y] = sum(x in a['named'] and y in a['named'] for a in ans); e = 0
        for m in models:
            s = [a for a in ans if a['model'] == m]; e += len(s) * (sum(x in a['named'] for a in s) / len(s)) * (sum(y in a['named'] for a in s) / len(s))
        ex[x, y] = e
    D = sum(obs.values()) / sum(ex.values()); L = {p: math.log((obs[p] + .5) / (D * ex[p] + .5)) for p in P}
    # additive brand effects by the closed form of the two-way layout without diagonal (own algebra, no matrix solver)
    k = len(br); tot = sum(L.values()); mu = tot / len(P); row = {b: sum(v for p, v in L.items() if b in p) for b in br}
    eff = {b: (row[b] - (k - 1) * mu) / (k - 2) for b in br}; R = {p: L[p] - mu - eff[p[0]] - eff[p[1]] for p in P}
    assert max(abs(sum(v for p, v in R.items() if b in p)) for b in br) < 1e-9
    same = {p: tier[c, p[0]] == tier[c, p[1]] for p in P}; return br, P, L, R, same
for coding in ('corrected', 'published'):
    data = I.naming(coding); box = {c: r for c, a in data.items() if (r := cat(a, c))}; print(coding, {c: (len(r[0]), sum(r[4].values()), len(r[1])) for c, r in box.items()})
    for nm, ix in (('as the program ran it (step left out)', 2), ('as the plan says (brand tendency removed)', 3)):
        d, w = [], []; per = {}; pa, pb = [], []
        for c, r in box.items():
            a = [r[ix][p] for p in r[1] if r[4][p]]; b = [r[ix][p] for p in r[1] if not r[4][p]]; d.append(np.mean(a) - np.mean(b)); w.append(len(a) * len(b) / (len(a) + len(b))); per[c] = round(math.exp(d[-1]), 3); pa += a; pb += b
        d, w = np.array(d), np.array(w); n = np.array([len(r[1]) for r in box.values()])
        print(' ', nm, 'ratio', round(math.exp((d * w).sum() / w.sum()), 4), '| equal weights', round(math.exp(d.mean()), 4), '| by pairs', round(math.exp((d * n).sum() / n.sum()), 4), '| one pool', round(math.exp(np.mean(pa) - np.mean(pb)), 4), per)
j = json.load(open(S + '/outputs/v137_results.json')); print('stored', j['H3_tier'], j['H1_size']['verdict'], j['H1_size']['median_r2'], j['H2_clubs']['verdict'], j['H2_clubs']['rel'])
