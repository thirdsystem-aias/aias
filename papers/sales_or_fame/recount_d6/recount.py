"""Recount, own code, Sales or Fame: 777 of 1,000, one company out, Appendix A, Appendix D row by row, the simulations. argv: part"""
import ast, json, re, sys, time
from collections import Counter, defaultdict
import numpy as np
from statistics import NormalDist
from lib import *
X = ''
P = Counter()


def load(v):
    B = rd(f'{X}osf/v{v}/prereg/brands_v0_{v}.csv')
    acc = defaultdict(dict)
    for r in rd(f'{X}osf/v{v}/prereg/names_v0_{v}.csv'):
        acc[r['category']][key(r['name'])] = (r['brand'], r['whole_line'] == '1')
    n, m, diff, cod = Counter(), Counter(), 0, {r['call_id']: r for r in rd(f'{X}osf/v{v}/data/v{v}_coded.csv')}
    for l in open(f'{X}osf/v{v}/data/v{v}_raw.jsonl', encoding='utf-8'):
        r = json.loads(l)
        c = cod[r['call_id']]
        got = set()
        for x in r['text'].splitlines():
            x = re.split(r'\s\(|\s[-\u2013\u2014]\s', re.sub(r'^[\s\d.)*#\-]+', '', x))[0]
            k = key(x)
            for y in (k, k[3:] if k.startswith('the') else k):
                z = [(len(a), b) for a, (b, w) in acc[c['category']].items() if y and (y == a or (not w and y.startswith(a)) or 'the' + y == a)]
                if z:
                    got.add(max(z)[1])
                    break
        diff += got != set(c['codes'].split('|')) - {'OTHER', 'NONE'}
        n[c['category']] += 1
        for b in got:
            m[c['category'], b] += 1
    print(f'v{v}: answers', sum(n.values()), 'answers where my reader and the codes differ:', diff)
    cat = np.array([b['category'] for b in B])
    nm = np.array([b['brand'] for b in B])
    y = np.array([m[c, b] / n[c] for c, b in zip(cat, nm)])
    num = lambda c: np.array([float(b[c]) if b[c] != '' else np.nan for b in B])
    return B, cat, nm, y, num


part_ = sys.argv[1]
f3 = lambda t: '%.3f (%.4f to %.4f) n %d' % t
nd = np.vectorize(NormalDist().inv_cdf)


def z(x, cat):
    o = np.zeros(len(x))
    for c in dict.fromkeys(cat):
        i = np.where((cat == c) & np.isfinite(x))[0]
        if len(i) > 1:
            s = nd((below(x[i]).sum(0)) / len(i))
            o[i] = (s - s.mean()) / max(s.std(), 1e-9)
    return o


if part_ == 'seeds':
    B, cat, nm, y, num = load('73')
    S, A = num('sales'), num('ads')
    print('registered', f3(pooled([y, S], cat, seed=730010)))
    g = [np.where(cat == c)[0] for c in dict.fromkeys(cat)]
    lows = []
    for s in range(730011, 731011):
        rng = np.random.default_rng(s)
        lows.append(np.percentile(part(sum(sums(np.array([y, S])[:, i], wts(rng, len(i), 4000)) for i in g)), 2.5))
    lows = np.array(lows)
    print('starting numbers 730011 to 731010, 4,000 draws: confirmed', int((lows > .3).sum()), 'of', len(lows), 'lower ends %.4f to %.4f' % (lows.min(), lows.max()), flush=True)
    out = [nm[i] for i in range(len(nm)) if pooled([y, S], cat, np.arange(len(nm)) != i, seed=730010)[1] <= .3]
    print('one company out, registered draws: undetermined without any of', len(out), 'of', len(nm), out, flush=True)
    h = np.isfinite(A)
    fo = (num('franchised') + num('online')) == 0
    base = pooled([y, A, S], cat, seed=730010); sec = pooled([y, A, S], cat, fo, seed=730010)
    print('advertising', f3(base), 'second', f3(sec), flush=True)
    tip, only = [], []
    for i in np.where(h)[0]:
        k = np.arange(len(nm)) != i
        a, b = pooled([y, A, S], cat, k, seed=730010), pooled([y, A, S], cat, k & fo, seed=730010)
        if a[3] >= 50 and a[1] > 0:
            only.append(nm[i])
            if b[1] > 0:
                tip.append(nm[i])
    print('one company out, advertising: main interval above zero', len(only), 'both', len(tip), tip, 'used', base[3], flush=True)
if part_ == 'long':
    B, cat, nm, y, num = load('73')
    S = num('sales'); V = np.array([y, S])
    cats = list(dict.fromkeys(cat))

    def block(i, rng, D):
        return np.concatenate([sums(V[:, i], wts(rng, len(i), 50000)) for _ in range(D // 50000)])
    for D, seeds in ((100000, (441, 442, 443)), (1000000, (444,))):
        for s in seeds:
            t = time.time(); rng = np.random.default_rng(s)
            full = {c: block(np.where(cat == c)[0], rng, D) for c in cats}; tot = sum(full.values())
            c0 = np.percentile(part(tot), 2.5); n = []
            for i in range(len(nm)):
                j = np.where((cat == cat[i]) & (np.arange(len(nm)) != i))[0]
                own = block(j, rng, D) if len(j) >= 5 else 0
                if np.percentile(part(tot - full[cat[i]] + own), 2.5) <= .3:
                    n.append(nm[i])
            print('draws', D, 'seed', s, 'all 107 lower end %.4f' % c0, 'undetermined without', len(n), 'sec', round(time.time() - t), flush=True)
if part_ == 'fame':
    lit = lambda p: next(ast.literal_eval(n.value) for n in ast.parse(open(p, encoding='utf-8').read()).body if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'FAME')
    B, cat, nm, y, num = load('72')
    L, Pr = num('liters'), num('price')
    F = lit(X + 'papers/v0_72/posthoc_v0_72.py')
    fa = np.array([b in F[c].split('|') for c, b in zip(cat, nm)]) * 1.0
    print('listed', int(fa.sum()), 'price at equal liters', f3(pooled([y, Pr, L], cat, seed=720010)), 'and the list held constant', f3(pooled([y, Pr, L, fa], cat, seed=720010)))
    r = []
    for w in range(300):
        g = np.random.default_rng([441, w]); u = np.zeros(len(y))
        for c in dict.fromkeys(cat):
            i = np.where(cat == c)[0]
            s = np.r_[8 * fa[i], np.full(8, 2.0)]
            for _ in range(60):
                t = np.argsort(-(s + g.gumbel(size=len(s))))[:5]
                u[i[t[t < len(i)]]] += 1 / 60
        r.append(pooled([u, Pr, L], cat, draws=600, seed=w)[:2])
    r = np.array(r); print('made-up model that names the listed: mean %.3f passes %.3f of 300; lowest of the first 100 passes: %s' % (r[:, 0].mean(), (r[:, 1] > 0).mean(), (r[:100, 1] > 0).all()), flush=True)
    B, cat, nm, y, num = load('73')
    S, A = num('sales'), num('ads'); fo = (num('franchised') + num('online')) == 0
    F = {(c, x.rsplit(' ', 1)[0]): float(x.rsplit(' ', 1)[1]) for c, t in lit(X + 'papers/v0_73/posthoc_v0_73.py').items() for x in t.split('|')}
    fa = np.array([F[k] for k in zip(cat, nm)])
    print('sales', f3(pooled([y, S], cat, seed=730010)), 'scores held constant', f3(pooled([y, S, fa], cat, seed=730010)))
    cod = rd(X + 'osf/v73/data/v73_coded.csv'); o, t = Counter(), Counter()
    for c in cod:
        k = c['codes'].split('|'); o[c['category']] += k.count('OTHER'); t[c['category']] += len(k)
    zf, ask = z(fa, cat), {c: 10 if c in ('restaurants', 'clothing', 'furniture', 'investing') else 5 for c in set(cat)}
    for name, f in (('fame only', lambda g: zf), ('fame and chance', lambda g: .7 * zf + .7 * g.normal(size=len(zf))), ('any well-known brand', lambda g: np.where(fa >= 4, 2, -2) + g.normal(size=len(zf)))):
        r = []
        for w in range(200):
            g = np.random.default_rng([442, w]); sc = f(g); u = np.zeros(len(y))
            for c in dict.fromkeys(cat):
                i = np.where(cat == c)[0]; lean = g.normal(0, .3, (3, len(i)))
                for a in range(60):
                    n = min(g.binomial(ask[c], 1 - o[c] / t[c]), len(i))
                    u[i[np.argsort(-(1.6 * sc[i] + lean[a % 3] + .5 * g.gumbel(size=len(i))))[:n]]] += 1 / 60
            a = pooled([u, A, S], cat, draws=1000, seed=w); b = pooled([u, A, S], cat, fo, draws=1000, seed=w)
            r.append((pooled([u, S], cat, draws=1000, seed=w)[1] > .3, a[1] > 0 and b[1] > 0))
        print(name, 'passes sales %.2f, advertising %.2f of 200' % tuple(np.mean(r, 0)), flush=True)
if part_ == 'table':
    t = open(X + 'papers/sales_or_fame/sales_or_fame_draft.md', encoding='utf-8').read().split('# Appendix D.')[1]
    un = lambda s: re.sub(r'\\textdagger(dbl)?\{\}|\\S\{\}', '', s).replace('\\&', '&').strip()
    for v, blk in (('72', t.split('Study 2: listed')[0]), ('73', t.split('Study 2: listed')[1])):
        B, cat, nm, y, num = load(v); size = num('liters' if v == '72' else 'sales'); tie = num('tie') == 1
        ex = {'Absolut', 'Crocs', 'Delta', 'Nike', 'Frontier'}
        H = {'Vodka': 'vodka', 'Bourbon': 'bourbon', 'Canadian whisky': 'canadian', 'Scotch whisky': 'scotch', 'Tequila': 'tequila', 'Rum': 'rum', 'Gin': 'gin', 'Brandy and cognac': 'brandy', 'Restaurant and coffee chains': 'restaurants', 'Clothing and shoes': 'clothing', 'Stores': 'stores', 'Furniture and mattresses': 'furniture', 'Airlines': 'airlines', 'Investment firms': 'investing', 'Car insurance': 'insurance', 'Supermarkets': 'supermarkets'}
        c = None; seen = []; bad = []; last = None
        for l in blk.splitlines():
            m = re.match(r'\\multicolumn\{3\}\{@\{\}l\}\{\\textbf\{(.+?)\}\}', l)
            if m:
                c = H[m[1]]; last = None; continue
            m = re.match(r'(.+?) & (\d+) & ([\d.]+)\\% \\\\', l)
            if not m:
                continue
            b = un(m[1]); i = np.where((cat == c) & (nm == b))[0]
            if len(i) != 1:
                bad.append(('no brand', c, m[1])); continue
            i = i[0]; seen.append(i)
            k, s = round(60 * y[i]), 100 * size[i] / size[cat == c].sum()
            if k != int(m[2]) or f'{s:.1f}' != m[3]:
                bad.append((c, b, k, f'{s:.3f}', l))
            if ('textdagger' in m[1]) != bool(tie[i] or b in ex):
                bad.append(('mark', c, b))
            if last is not None and int(m[2]) > last:
                bad.append(('order', c, b))
            last = int(m[2])
        print('Appendix D, study', v, 'rows', len(seen), 'distinct', len(set(seen)), 'registry', len(nm), 'errors', bad, flush=True)
if part_ == 'worlds':
    ask1 = lambda cat: {c: 10 if c in ('restaurants', 'clothing', 'furniture', 'investing') else 5 for c in set(cat)}

    def answers(g, u, cat, ask):
        y = np.zeros(len(u))
        for c in dict.fromkeys(cat):
            i = np.where(cat == c)[0]; o = max(4, len(i) // 3)
            s = 1.6 * np.r_[u[i], g.normal(.8, 1, o)]; lean = g.normal(0, .5, (3, len(s)))
            for m in range(3):
                t = np.argsort(-(s + lean[m] + .5 * g.gumbel(size=(20, len(s)))), 1)[:, :ask[c]]
                h = np.bincount(t.ravel(), minlength=len(s))[:len(i)]
                y[i] += h / 60
        return y
    N = int(sys.argv[2]); D = 500
    for v in ('72', '73'):
        SKIP = len(sys.argv) > 3 and v == '72'
        B, cat, nm, y, num = load(v); ask = ask1(cat); n = len(y); e = lambda g: g.normal(size=n)
        if v == '72':
            L, Pr, Do, St = num('liters'), num('price'), num('dollars'), num('stores'); zl, zp, zd, zs = (z(x, cat) for x in (L, Pr, Do, St))
            T = {'liters': ([L], .3, .3, None), 'price': ([Pr, L], 0, .2, None)}
            W = {'no regard to anything': lambda g: e(g), 'fame with sales and price': lambda g: .6 * zl + .3 * zp + .75 * e(g), 'what most stores carry': lambda g: .8 * zs + .6 * e(g), 'dollars, sees no price': lambda g: .7 * zd + .7 * e(g)}
            F = {'no regard to sales': {}, 'price only': {'price': .7}, 'liters 0.3': {'liters': .3}, 'liters 0.5': {'liters': .5}, 'liters 0.8': {'liters': .8}, 'liters 0.4': {'liters': .4}, 'liters 0.4 and past 0.5': {'liters': .4, 'past': .5}, 'liters 0.4 and recent 0.5': {'liters': .4, 'recent': .5}, 'avoids home and store brands': {'iowa': -.4, 'store_brand': -.4}}
            cols = {c: z(num(c), cat) for c in ('liters', 'price', 'past', 'recent', 'iowa', 'store_brand')}; hid = {'liters 0.4, hidden 0.4': ({'liters': .4}, .4)}
        else:
            S, A = num('sales'), num('ads'); fo = (num('franchised') + num('online')) == 0; zs = z(S, cat)
            reg = set("Publix|Ingles|Weis|Natural Grocers|Sprouts|Grocery Outlet|Mercury|Safety Insurance|Donegal|Havertys|Portillo's|El Pollo Loco|Jack in the Box|Black Rock Coffee|GEN Korean BBQ|Kura Sushi|BJ's Restaurant|BJ's Wholesale|Dillard's|Dutch Bros|Allegiant|Sun Country|Cracker Barrel|Boot Barn|Citi Trends|Ollie's|Bassett|Flexsteel|Burlington|Red Robin|Noodles & Company|First Watch|Frontier".split('|'))
            q = np.array([1. if b not in reg else -1. for b in nm]); assert (q < 0).sum() == len(reg)
            T = {'sales': ([S], .3, .3, None), 'advertising': ([A, S], 0, .3, fo)}
            W = {'no regard to money': lambda g: e(g), 'fame with sales': lambda g: .6 * zs + .8 * e(g), 'passes over regional names': lambda g: .4 * zs + .6 * q + .6 * e(g), 'the same, strongly': lambda g: .3 * zs + 1.2 * q + .3 * e(g)}
            mult = {"McDonald's": 5, "Domino's": 4, "Wendy's": 6, 'Papa Johns': 2.5, 'Wingstop': 7, 'Jack in the Box': 3.5, 'El Pollo Loco': 2.3}
            sysm = S * np.array([mult.get(b, 1) for b in nm])
            F = {'no regard to money': {}, 'sales 0.5': {'sales': .5}, 'sales at all shops 0.7': {'system': .7}, 'sales 0.4, online 0.5': {'sales': .4, 'online': .5}, 'sales 0.4 and past 0.5': {'sales': .4, 'past': .5}, 'sales 0.8': {'sales': .8}, 'sales 0.4': {'sales': .4}}
            cols = {'sales': zs, 'system': z(sysm, cat), 'online': z(num('online'), cat), 'past': z(num('past'), cat)}; hid = {}

        def test(u, sd):
            o = []
            for t, (V, bar, fl, also) in T.items():
                a = pooled([u] + V, cat, draws=D, seed=sd); ok = a[1] > bar; al = ok
                if ok and also is not None:
                    ok = pooled([u] + V, cat, also, draws=D, seed=sd)[1] > bar
                o.append((a[0], ok, al))
            return o
        if SKIP:
            W, F, hid = {}, {k: x for k, x in F.items() if 'avoids' in k}, hid
        for w, f in W.items():
            r = np.array([test(answers(np.random.default_rng([443, k]), f(np.random.default_rng([444, k])), cat, ask), k) for k in range(N)], float)
            print(f'v{v} review world | {w:32s}', {t: 'mean %.2f passes %.3f (main interval alone %.3f)' % tuple(r[:, i].mean(0)) for i, t in enumerate(T)}, flush=True)
        for w, (sp, h) in {**{a: (b, 0) for a, b in F.items()}, **hid}.items():
            r = []
            for k in range(N):
                g = np.random.default_rng([445, k]); u = sum((x * cols[c] for c, x in sp.items()), np.zeros(n))
                u = u + h * e(g) + np.sqrt(max(1 - u.var() - h * h, .05)) * e(g)
                r.append(test(g.binomial(60, 1 / (1 + np.exp(2.5 - 3 * u))) / 60, k))
            r = np.array(r, float)
            print(f'v{v} registered world | {w:28s}', {t: 'mean %.2f passes %.3f (main interval alone %.3f)' % tuple(r[:, i].mean(0)) for i, t in enumerate(T)}, flush=True)
