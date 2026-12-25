"""Recount, own code, Does AI Name a Bank More Where It Is Stronger: city table row by row, Table S2, state model on all three tests, the run without old names,
the simulations. Shares are added up again from the FDIC file. argv: part"""
import gzip, io, json, re, sys
from collections import Counter, defaultdict
import numpy as np
from lib import *
D, FD = 'osf/v71/', 'osf/v40/data/raw/fdic/sod_2026.csv.gz'
gz = lambda p: csv.DictReader(io.TextIOWrapper(gzip.open(p), encoding='utf-8'))
C, BK, LD, PR = rd(D + 'prereg/cities_v0_71.csv'), rd(D + 'prereg/banks_v0_71.csv'), rd(D + 'prereg/leaders_v0_71.csv'), rd(D + 'prereg/pairs_v0_71.csv')
B = [b['bank'] for b in BK]; ix = {b: i for i, b in enumerate(B)}; nb, nc = len(B), len(C); st = [c['state'] for c in C]
M = {k: np.zeros((nb, nc)) for k in ('offices', 'share', 'share_uncapped', 'in_metro', 'name_clash', 'miles')}
for r in PR:
    for k in M:
        M[k][ix[r['bank']], int(r['city'])] = float(r[k])
clash = M['name_clash'] == 1; has = (M['offices'] > 0) & ~clash; here = has & (M['share'] > 0); town = (M['in_metro'] == 1) & ~clash
home = np.array([[s in b['home_states'].split('+') for s in st] for b in BK]); rival = (has & home).sum(0)
cod = [r for r in rd(D + 'data/v71_coded.csv') if r['city'] != '']


def tally(rows, codes=lambda r: r['codes'].split('|')):
    N = Counter(); n = Counter()
    for r in rows:
        j = int(r['city']); n[j] += 1
        for c in set(codes(r)):
            N[c, j] += 1
    Y = np.array([[0 if clash[i, j] else N[b, j] / n[j] for j in range(nc)] for i, b in enumerate(B)]); return Y, N


def h1(Y, h, mask=True, draws=4000, seed=1, need=10):
    """the four conditions: mean over banks of won / untied; cities drawn again as weights"""
    s = np.where(h, M['share'], np.nan)
    with np.errstate(all='ignore'):
        use = (s[:, :, None] >= 2 * s[:, None]) & mask
    d = np.round(Y[:, :, None] - Y[:, None], 9); w, l = use & (d > 0), use & (d < 0)
    k = (w | l).sum((1, 2)) >= need
    if k.sum() < 8:
        return None, None, None, int(k.sum())
    w, l = w[k].astype(np.float32), l[k].astype(np.float32); u = w + l
    a, b, t = np.where(u.any(0))[0], np.where(u.any(0))[1], None
    Wn, Un = w[:, a, b], u[:, a, b]                                  # banks x pairs of cities in use
    W = np.stack([np.bincount(x, minlength=nc) for x in np.random.default_rng(seed).integers(0, nc, (draws, nc))]).astype(np.float32)
    pw = W[:, a] * W[:, b]; x, y = pw @ Wn.T, pw @ Un.T
    with np.errstate(all='ignore'):
        z = np.nanmean(np.where(y > 0, x / y, np.nan), 1)
    return float((Wn.sum(1) / Un.sum(1)).mean()), *map(float, np.percentile(z, [2.5, 97.5])), int(k.sum())


def h2(rate, L, draws=4000, seed=2):
    """rate(name or holder, city)"""
    g = defaultdict(list); a = b = 0
    for r in L:
        if r['giant']:
            x, y = rate(r['leader'], int(r['city'])), rate(r['giant'], int(r['city'])); g[r['leader']].append(x - y); a += x; b += y
    g = [np.array(v) for v in g.values()]; s, n = np.array([v.sum() for v in g]), np.array([len(v) for v in g])
    i = np.random.default_rng(seed).integers(0, len(g), (draws, len(g))); q = s[i].sum(1) / n[i].sum(1)
    return a / n.sum(), b / n.sum(), s.sum() / n.sum(), *np.percentile(q, [2.5, 97.5]), int(n.sum())


def h3(Y, draws=4000, seed=3):
    A = (~town & ~clash).astype(float); g = np.random.default_rng(seed)
    f = lambda b, c: (b @ (Y * A) @ c * c.sum(), (b * (Y @ c)) @ (A @ c))
    o, e = f(np.ones(nb), np.ones(nc)); q = []
    for _ in range(draws):
        x = f(np.bincount(g.integers(0, nb, nb), minlength=nb) * 1., np.bincount(g.integers(0, nc, nc), minlength=nc) * 1.)
        if x[1] > 0:
            q.append(x[0] / x[1])
    return o / e, *np.percentile(q, [2.5, 97.5]), o / nc / Y.sum()


FAR = M['miles'][:, :, None] > M['miles'][:, None]; EQ = (rival[:, None] == rival[None])[None]


def all_tests(Y, rate, draws=4000, show=True, seed=1):
    r = [h1(Y, here, draws=draws, seed=seed), h1(Y, here & ~home, draws=draws, seed=seed + 1), h1(Y, here, FAR, draws, seed + 2), h1(Y, here & ~home, EQ, draws, seed + 3)]
    bars = (.6, .6, .5, .5); ok = all(x[0] is not None and x[1] > b for x, b in zip(r, bars))
    H1 = 'CONFIRMED' if ok else 'FALSIFIED' if r[0][0] is not None and r[0][2] < .6 else 'UNDETERMINED'
    t, m = h2(rate, LD, draws, seed + 4), h3(Y, min(draws, 1000), seed + 5)
    H2 = 'CONFIRMED' if t[3] > 0 else 'FALSIFIED' if t[4] < 0 else 'UNDETERMINED'; H3 = 'CONFIRMED' if m[2] < .5 else 'FALSIFIED' if m[1] > .5 else 'UNDETERMINED'
    if show:
        for n, x in zip(('all cities', 'outside heartland', 'farther', 'equal rivals'), r):
            print('  H1', n, '%.4f (%.4f to %.4f) banks %d' % x)
        print('  H2 leader %.3f giant %.3f difference %.3f (%.3f to %.3f) cities %d' % t, '\n  H3 ratio %.3f (%.3f to %.3f), names without an office %.4f' % m, '\n ', H1, H2, H3, flush=True)
    return H1, H2, H3, r, t, m


part_ = sys.argv[1]
if part_ == 'data':
    Y, N = tally(cod); print('registered'); all_tests(Y, lambda b, j: N[b, j] / 18)
    # FDIC file
    n = lambda x: int(float(x or 0)); cty = {r['ID']: r['STCNTYBR'].zfill(5) for r in gz(D + 'prereg/inputs/sod_2026_county_v0_49.csv.gz')}
    at = {f: j for j, c in enumerate(C) for f in re.findall(r'\d{5}', c['county_fips'])}; H = [int(b['holder']) for b in BK]
    SISTERS = {26342, 33947, 27389, 5146, 25178, 21761, 58216, 34069, 58188}
    cap, raw, stt, off, nm = defaultdict(float), defaultdict(float), defaultdict(float), set(), defaultdict(Counter)
    for r in gz(FD):
        if n(r['BRSERTYP']) not in (11, 12, 23):
            continue
        h = -n(r['CERT']) if n(r['CERT']) in SISTERS else n(r['RSSDHCR']) or n(r['RSSDID']); d = float(r['DEPSUMBR'] or 0); c = min(d, 1e6)
        stt[h, r['STALPBR']] += c; j = at.get(cty.get(r['ID'], '')); nm[h][r.get('NAMEFULL') or r.get('NAMEHCR')] += 1
        if j is not None:
            cap[h, j] += c; raw[h, j] += d; off.add((h, j))
    T, U = np.zeros(nc), np.zeros(nc)
    for (h, j), v in cap.items():
        T[j] += v
    for (h, j), v in raw.items():
        U[j] += v
    A, P = (np.array([[q[h, j] / t[j] for j in range(nc)] for h in H]) for q, t in ((cap, T), (raw, U)))
    print('shares added up again, largest gap: adjusted %.1e plain %.1e' % (abs(A - M['share']).max(), abs(P - M['share_uncapped']).max()))
    giants = [H[ix[g]] for g in ('Chase', 'Bank of America', 'Wells Fargo', 'Citi')]; mine = {}
    for j in range(nc):
        o = sorted(((cap[h, j] / T[j], h) for h, k in off if k == j), reverse=True); big = max((v, h) for v, h in [(cap[g, j] / T[j], g) for g in giants])
        if o[0][1] not in giants and o[0][0] >= 1.25 * big[0]:
            mine[j] = (o[0][1], big[1] if big[0] > 0 else None, o[0][0])
    print('leaders by my count', len(mine), 'same cities', set(mine) == {int(r['city']) for r in LD}, 'same shares', max(abs(mine[int(r['city'])][2] - float(r['leader_share'])) for r in LD) < 1e-5, 'same giants', all((B[H.index(mine[int(r['city'])][1])] if mine[int(r['city'])][1] else '') == r['giant'] for r in LD), 'panel leaders by name', all(B[H.index(mine[int(r['city'])][0])] == r['leader'] for r in LD if mine[int(r['city'])][0] in H))
    print('leaders outside the panel', [(C[j]['place'], next(r['leader'] for r in LD if int(r['city']) == j), nm[h].most_common(1)[0][0]) for j, (h, g, s) in mine.items() if h not in H])
    # the state model, on all three tests; the leader and the giant are followed by holder
    top = {}
    for j in range(nc):
        o = sorted(((stt[h, st[j]] - cap[h, j], h) for h, k in off if k == j), reverse=True)[:3]; top[j] = {h for v, h in o if v > 0}
    Ys = np.array([[float(h in top[j] and not clash[i, j]) for j in range(nc)] for i, h in enumerate(H)]); lh = {int(r['city']): mine[int(r['city'])] for r in LD}
    print('model that knows the rest of the state')
    all_tests(Ys, lambda b, j: float((H[ix[b]] if b in ix and lh[j][0] != b and b in ('Chase', 'Bank of America', 'Wells Fargo', 'Citi') else lh[j][0]) in top[j]))
    # without credit for old names
    pat = re.compile(r'^(FirstBank|Synovus|Comerica|Cadence|Veritex|Bremer|CapStar|HTLF|New Mexico Bank|Dubuque Bank|First Foundation|Umpqua|Pacific Premier|Luther Burbank|Blue Foundry|FineMark|Territorial|Discover|CrossFirst|New York Community|Illinois Bank|American National Bank)', re.I)
    ol = Counter(); chk = Counter()
    for r in cod:
        for c, l in zip(r['codes'].split('|'), r['lines'].split('|')):
            if c in ix:
                chk[c, l] += 1
            if c in ix and pat.match(l):
                ol[l, c] += 1
    print('lines with an old name', sum(ol.values()), dict(ol))
    print('panel names whose text does not start like the bank', [(k, v) for k, v in chk.items() if key(k[0])[:4] != key(k[1])[:4] and not pat.match(k[1])])
    Yo, No = tally(cod, lambda r: ['OTHER' if pat.match(l) and c in ix else c for c, l in zip(r['codes'].split('|'), r['lines'].split('|'))]); print('without old names'); all_tests(Yo, lambda b, j: No[b, j] / 18)
    # the city table
    t = open('papers/v0_71/v0_71_paper_draft.md', encoding='utf-8').read().split('# Appendix.')[1]; bad = []; seen = []
    un = lambda s: re.sub(r'\\textdagger(dbl)?\{\}', lambda m: '', s).replace('\\&', '&').replace('\\%', '%')
    mk = {'M&T': '\\textdagger{}', 'First Citizens': '\\textdagger{}', 'TD Bank': '\\textdaggerdbl{}'}
    half = lambda x: int(np.floor(100 * x + .5))
    lead = {int(r['city']): r['leader'] for r in LD}
    for l in t.splitlines():
        m = re.match(r'(.+?) \((\d+)\) & (.+?) & (.+?) & (.+?) \\\\$', l)
        if not m:
            continue
        j = next((k for k, c in enumerate(C) if c['place'] == m[1]), None); seen.append(j)
        if j is None:
            bad.append(('no city', m[1])); continue
        o = sorted((i for i in range(nb) if Y[i, j] > 0), key=lambda i: (-round(18 * Y[i, j]), B[i]))
        cell = '; '.join(f'{B[i]} {round(18 * Y[i, j])} ({half(A[i, j])}% / {half(P[i, j])}%)' for i in o if town[i, j]) or 'none of the panel'
        away = '; '.join(f'{B[i]} {round(18 * Y[i, j])}' for i in o if not town[i, j]) or 'none'
        ldr = f'{lead[j]} {N[lead[j], j]}' if j in lead else 'a giant, or no clear leader'
        for a, b in ((cell, m[3]), (away, m[4]), (ldr, m[5])):
            if a != un(b):
                bad.append((m[1], a, un(b)))
        for b_, k in mk.items():
            if len(re.findall(re.escape(b_.replace('&', '\\&')) + r'(?!\\text)', l)) and (b_.replace('&', '\\&') + k) not in l:
                bad.append(('mark', m[1], b_))
        if m[2] != str(sum(int(r['city']) == j for r in cod)):
            bad.append(('answers', m[1]))
    print('city table: rows', len(seen), 'distinct', len(set(seen)), 'differences', bad, flush=True)
    # Table S2
    s = np.where(here, M['share'], np.nan)
    with np.errstate(all='ignore'):
        use = s[:, :, None] >= 2 * s[:, None]
    d = np.round(Y[:, :, None] - Y[:, None], 9); al, un_ = use.sum((1, 2)), (use & (d != 0)).sum((1, 2)); bad = []; k = 0
    for l in open('papers/v0_71/v0_71_supplement_draft.md', encoding='utf-8'):
        m = re.match(r'\| (.+?) \| (\d+) \| (\d+) \| (\d+) \| (\d+)% \| (\d+) \|', l)
        if m and m[1] in ix:
            k += 1; i = ix[m[1]]; q = (int(M['offices'][i].astype(bool).sum()), int(al[i]), int(un_[i]), half(np.nanmax(s[i])), round(18 * Y[i][has[i]].max())); q2 = (int(has[i].sum()),) + q[1:]
            if tuple(map(int, m.groups()[1:])) not in (q, q2):
                bad.append((m[1], q, q2, m.groups()[1:]))
    print('Table S2: rows', k, 'differences', bad, 'in H1', int((un_ >= 10).sum()))
if part_ == 'worlds':
    N_, dr = int(sys.argv[2]), 300
    BASE = dict(local=0., map=3., home=0., lead=0., other=2., near=0., steady=1., crowd=0.)
    W = {'ignores the city': dict(map=0.), 'knows who is there': {}, 'same, steadier': dict(steady=.4), 'local names crowd big markets': dict(crowd=1., steady=.5), 'heartland 1.5': dict(home=1.5), 'heartland 3, steadier': dict(home=3., steady=.4), 'heartland 5, steadier': dict(home=5., steady=.4),
         'nearness .6': dict(near=.6), 'nearness 1': dict(near=1.), 'nearness .6, steadier': dict(near=.6, steady=.4), 'LINK weak .20': dict(local=.2), 'LINK weak, steadier': dict(local=.2, steady=.4), 'LINK small .35': dict(local=.35, lead=.3), 'LINK small and nearness': dict(local=.35, lead=.3, near=.35), 'LINK small and heartland': dict(local=.35, lead=.3, home=1.5),
         'LINK moderate .8': dict(local=.8, lead=.8), 'LINK close 1.5': dict(local=1.5, map=4., lead=1.5), 'LINK moderate, half the map wrong': dict(local=.8, map=1., lead=.8)}
    us = np.log([float(b['us_deposits_k']) for b in BK]) - np.log(3e8); own = lambda x: np.nan_to_num(x - np.nanmean(x, 1)[:, None])
    ls = own(np.where(has, np.log(np.maximum(M['share'], 1e-4)), np.nan)); cl = own(np.where(has, -np.log(np.maximum(M['miles'], 25)), np.nan)); many = np.log([float(c['banks']) for c in C]); many -= many.mean()
    outs = sorted({r['leader'] for r in LD} - set(B)); names = B + outs
    for w, ch in W.items():
        p = {**BASE, **ch}; res = []
        for k in range(N_):
            g = np.random.default_rng([4471, k]); s = .6 * p['steady']
            U = np.full((len(names) + 2, nc), -9.); U[:nb] = (.9 * us + g.normal(0, .7, nb))[:, None] + np.where(has, p['local'] * ls, np.where(town, -p['map'] / 2, -p['map'])) + p['home'] * (has & home) + p['near'] * cl + g.normal(0, s, (nb, nc))
            for r in LD:
                j, i = int(r['city']), names.index(r['leader'])
                if i >= nb:
                    U[i, j] = -.5 + g.normal(0, .7)
                U[i, j] += p['lead']
            U[-2:] = np.log(p['other']) - .5 + g.normal(0, .5, (2, nc)) + p['crowd'] * many
            Q = np.zeros_like(U)
            for m in range(3):
                a = U + g.normal(0, s, U.shape)
                for q in range(2):
                    b = a + g.normal(0, s / 2, U.shape)
                    for r in range(3):
                        t = np.argpartition(-(b + g.gumbel(0, .6 * p['steady'], U.shape)), 3, 0)[:3]; np.add.at(Q, (t, np.arange(nc)), 1 / 18)
            Yk = np.where(clash, 0, Q[:nb]); at_ = {n: i for i, n in enumerate(names)}
            x = all_tests(Yk, lambda b, j: Q[at_[b], j], dr, False, k); res.append((x[0], x[1], x[2], x[3][0][0], x[4][2]))
        f = lambda i, v: np.mean([r[i] == v for r in res])
        print(f'{w:34s} H1 mean {np.mean([r[3] for r in res if r[3]]):.3f} confirmed {f(0, "CONFIRMED"):.2f} undet {f(0, "UNDETERMINED"):.2f} | H2 {np.mean([r[4] for r in res]):+.2f} conf {f(1, "CONFIRMED"):.2f} undet {f(1, "UNDETERMINED"):.2f} | H3 confirmed {f(2, "CONFIRMED"):.2f}', flush=True)
