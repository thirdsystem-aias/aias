"""Figures of the AIAS 1.0 synthesis paper, revision r5, that recompute_aias_1_0_r5.py does not cover.

1. Section 4.1: the range of the v0.16 correlation once missing brands are put back.
2. Section 4.3: the difference between the two headphone groups, with its interval and exact p.
3. Section 5.1: second-wave rank correlations without the brands never named.
4. Section 5.5: the v0.24 values.
Intervals are exact bootstrap percentiles (every resample counted, no random seed).
Usage, from the repository root: python recompute_aias_1_0_r5_additions.py OUTPUT.json
Reads stored answers from the repository's history. Makes no model or network calls.
"""
import csv, io, json, re, sys, itertools, subprocess, unicodedata, collections
import numpy as np
from scipy import stats

show = lambda p: subprocess.run(['git', 'show', p], capture_output=True, text=True, check=True).stdout
table = lambda p: list(csv.DictReader(io.StringIO(show(p))))
def fold(s):
    s = ''.join(c for c in unicodedata.normalize('NFKD', s) if not unicodedata.combining(c)).casefold()
    return s.replace('\u2019', "'").replace('\u2018', "'")
# Short names and other spellings of the brands of v0.19 to v0.21 and of the outside brands of v0.21 (added December 25, 2026).
# An answer that says only "MAC" names MAC Cosmetics. Read with accents removed and capitals kept. A bare "L'Oreal" is not counted, because the parent group has the same name.
SHORT={'MAC Cosmetics':r'MAC','NYX Professional Makeup':r'NYX','e.l.f. Cosmetics':r'[Ee]\.[Ll]\.[Ff]\.?|ELF','Giorgio Armani Beauty':r'(?:Giorgio )?Armani(?: Beauty)?','Tom Ford Beauty':r'Tom Ford',
 'ZMF Headphones':r'ZMF','Dan Clark Audio':r'Dan Clark|DCA|Mr ?Speakers','Audio-Technica':r'Audio Technica|ATH-[A-Z]*\d+\w*','Dior Beauty':r'Dior','Chanel Beauty':r'Chanel','Yves Saint Laurent Beauty':r'YSL|Yves Saint Laurent',
 'Tarte Cosmetics':r'[Tt]arte','ILIA Beauty':r'ILIA|Ilia','Saie Beauty':r'Saie','Merit Beauty':r'Merit','Givenchy Beauty':r'Givenchy'}
def short(t,b): return b in SHORT and bool(re.search(r'(?<![A-Za-z0-9])(?:'+SHORT[b]+r')(?![A-Za-z0-9])',''.join(c for c in unicodedata.normalize('NFKD',t) if not unicodedata.combining(c)).replace('\u2011','-')))
def named(t, b): return bool(re.search(r'(?<!\w)' + re.escape(fold(b)) + r'(?!\w)', fold(t))) or short(t, b)
def sums(x):
    d = {0: 1.0}
    for _ in x:
        e = collections.defaultdict(float)
        for s, p in d.items():
            for v in x: e[s + v] += p / len(x)
        d = e
    return d
def ends(d, n):
    k = sorted(d); c = np.cumsum([d[i] for i in k])
    return [round(float(k[int(np.searchsorted(c, q))]) / n, 3) for q in (.025, .975)]
O = {}

# 1. v0.16. Mac, Global and Made In take the top three search ranks, Mac above Global. Shun and Miyabi can stand
# at any rank between Wuesthof (100) and those three. Misen and New West KnifeWorks can stand anywhere.
R = {r['brand']: r for r in table('v0.16-published:osf/v16/analysis/per_brand_paired.csv')}
O['v0.16 range'] = {}
for w in ('t1', 't2'):
    ok = lambda b: all(R[b][f'trends_worldwide_{t}_eligible'] == 'True' for t in ('t1', 't2'))
    s = lambda b: float(R[b][f'trends_worldwide_{w}_mean'])
    low = sorted((b for b in R if ok(b)), key=s); cut = sum(s(b) <= 100 for b in low)
    S = [low + list(t) for t in itertools.permutations(['Mac', 'Global', 'Made In']) if t.index('Mac') > t.index('Global')]
    for b in ('Shun', 'Miyabi'): S = [o[:i] + [b] + o[i:] for o in S for i in range(cut, len(o) - 2)]
    for b in ('Misen', 'New West KnifeWorks'): S = [o[:i] + [b] + o[i:] for o in S for i in range(len(o) + 1)]
    ix = {b: i for i, b in enumerate(S[0])}; ra = stats.rankdata([float(R[b][f'ai_{w}_pct']) for b in S[0]]); ra -= ra.mean()
    v = []
    for k in range(0, len(S), 50000):
        t = np.argsort(np.array([[ix[b] for b in o] for o in S[k:k + 50000]]), axis=1) - (len(S[0]) - 1) / 2
        v.append((t @ ra) / np.sqrt((ra ** 2).sum() * (t[0] ** 2).sum()))
    v = np.concatenate(v); O['v0.16 range'][w] = {'brands': len(S[0]), 'orders tried': len(S), 'lowest': round(float(v.min()), 3), 'highest': round(float(v.max()), 3)}

# 2. v0.19. Gap = answers to the "best" questions minus answers to the "popular" questions
cell = {x['brand']: x['cell'][0] for x in table('v0.19-acquired:osf/v19/panel_registry_v0_19.csv')}
P = [json.loads(x) for x in show('v0.19-acquired:osf/v19/phase_b_responses.jsonl').splitlines()]
gap = {b: sum((1 if q['query_id'].split('__')[1][:2] in ('q1', 'q2', 'q3') else -1) * named(q['response'], b) for q in P) for b in cell}
a = [gap[b] for b in cell if cell[b] == 'A']; b = [gap[x] for x in cell if cell[x] == 'B']; al = np.array(a + b, float); d = np.mean(b) - np.mean(a)
perm = np.array([al[list(i)].mean() - np.delete(al, list(i)).mean() for i in itertools.combinations(range(16), 8)])
ea, eb = sums(a), sums(b); dd = collections.defaultdict(float)
for i, p in eb.items():
    for j, q in ea.items(): dd[i - j] += p * q
O['v0.19 headphones'] = {'gaps, heritage': a, 'gaps, boutique': b, 'mean, heritage': np.mean(a), 'interval, heritage': ends(ea, 8), 'mean, boutique': np.mean(b), 'interval, boutique': ends(eb, 8),
    'difference': d, 'interval, difference': ends(dd, 8), 'exact two-sided p': round(float((abs(perm) >= abs(d) - 1e-9).mean()), 4)}

# 3. Second wave, total mentions per brand
def answers(v, wave):
    if v == 19:
        t = show(('v0.19-acquired:osf/v19' if wave == 1 else 'program-docs:osf/v34/data/v19') + '/phase_b_responses.jsonl')
        return [json.loads(x)['response'] for x in t.splitlines()]
    ref = {20: 'v0.20-acquisition-locked:osf/v20', 21: 'a785b27:osf/v21'}[v] if wave == 1 else f'program-docs:osf/v34/data/v{v}'
    return [x['response_text'] for x in table(ref + '/phase_b_results.csv')]
brands = {19: list(cell), 20: sorted({x['brand'] for x in table('v0.20-acquisition-locked:osf/v20/phase_a_results.csv')}), 21: sorted({x['brand'] for x in table('a785b27:osf/v21/phase_a_results.csv')})}
O['second wave'] = {}
for v, B in brands.items():
    W = [answers(v, w) for w in (1, 2)]; X, Y = ([sum(named(t, b) for t in T) for b in B] for T in W); z = [(x, y) for x, y in zip(X, Y) if x + y]
    O['second wave'][f'v0.{v}'] = {'all brands': round(float(stats.spearmanr(X, Y)[0]), 3), 'n': len(B), 'without brands never named': round(float(stats.spearmanr(*zip(*z))[0]), 3), 'n without': len(z)}

# 4. v0.24. Delta = answers in the cultural channel minus answers in the category channel, 36 of each
C = json.loads(show('cc36d7a9:osf/v24/registries/v24_registry.json'))['cells']; T = [json.loads(x) for x in show('cc36d7a9:osf/v24/data/v24_phase_b_raw.jsonl').splitlines()]
O['v0.24'] = {}
for c in 'ABC':
    x = [sum((1 if t['channel'] == 'R_cult' else -1) * named(t['response_full'], b['name']) for t in T) for b in C[c]['brands']]
    O['v0.24'][C[c]['label']] = {'deltas': x, 'mean': round(float(np.mean(x)), 3), 'interval': ends(sums(x), len(x))}
json.dump(O, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False, default=float); print(json.dumps(O, ensure_ascii=False, default=float))
