"""Small made-up tests of the second scorer. No real answer is read."""
import itertools, sys, numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import score2_v1_09 as S
n = 0
def ok(name, c):
    global n; n += 1; print('ok  ' if c else 'FAIL', name)
    if not c: raise SystemExit(1)
# by-share chances against every order written out
w = [5, 3, 1.5, .4, .1]
P = np.zeros((6, 5))
for o in itertools.permutations(range(5)):
    pr, left = 1.0, sum(w)
    for i in o: pr *= w[i] / left; left -= w[i]
    for k in range(1, 6):
        for i in o[:k]: P[k, i] += pr
ok('chances of a draw equal all 120 orders', np.abs(P - S.draw_chances(w, 5)).max() < 1e-10)
ok('one name gives the share', np.allclose(S.draw_chances(w, 1)[1], np.array(w) / 10))
x = np.array([1e6, 1e3, 50, 2, 1]) ** 2.0
ok('very unequal weights add up', np.allclose(S.draw_chances(x, 5).sum(1), range(6), atol=1e-8))
# registration table 1, airlines, 4 names: 75.9%, 6 names: 95.5%
air = [21.1115, 19.7994, 19.2194, 17.0835, 8.5110, 4.6282, 3.8619, 2.1220, .7997, .5453]
p = S.draw_chances(air, 8); ok('table 1, airlines', [round(100 * p[k, 0], 1) for k in (1, 2, 3, 4, 5, 6, 8)] == [21.6, 41.8, 60.1, 75.9, 88.0, 95.5, 99.8])
ok('table 1, three largest', [round(100 * p[k, :3].sum() / k, 1) for k in (1, 4, 6, 8)] == [61.6, 55.6, 47.5, 37.4])
# exponent comes back
rng = np.random.default_rng(3); size = np.array([30, 20, 12, 9, 7, 5, 4, 2.]); nm = list('abcdefgh')
def draw(pow_, k, N, ms=3, qs=4, runs=5):
    A = []
    for i in range(N):
        v = size ** pow_; s = rng.choice(8, k, replace=False, p=v / v.sum())
        A.append(dict(model='m%d' % (i % ms), question='q%d' % (i // ms % qs), run=str(i // (ms * qs) % runs), named={nm[j] for j in s}, all_names=k + 1, outside_names=1))
    return A
for a in (0.0, 1.0, 1.7):
    r = S.one_group(S.Group('g', 'C', 's', nm, size, draw(a, 3, 6000))); ok('exponent %.1f comes back as %.3f' % (a, r['exponent']), abs(r['exponent'] - a) < .06)
    if a == 1: ok('by-share AI is level', abs(r['largest_diff']) < 2 and abs(r['three_diff']) < 1)
ok('names outside the list', abs(r['outside'] - .25) < 1e-12)
# shuffled rows give the same figures
A = draw(1, 3, 60); g1 = S.one_group(S.Group('g', 'C', 's', nm, size, A)); g2 = S.one_group(S.Group('g', 'C', 's', nm[::-1], size[::-1], A[::-1]))
ok('order of rows and list', all(g1[k] == g2[k] or abs(np.subtract(g1[k], g2[k])).max() < 1e-7 for k in ('largest_diff', 'three_diff', 'exponent', 'exponent_range', 'three_diff_range')))
# by hand: 2 runs... 15 runs x 4 answers, brand a in every answer, brand b in one of four, c never
A = [dict(model='m%d' % m, question='q%d' % q, run=str(r), named={'a'} | ({'b'} if q == 0 else set())) for m in range(3) for r in range(5) for q in range(4)]
g = S.one_group(S.Group('g', 'C', 's', nm, size, A)); b = g['buyers']
ok('reach by hand: b is 1 against 1 - 0.75^4 on the curve, so over', b['over'] == 1 and b['under'] == 0)
ok('largest named in all', g['largest_named'] == 1 and abs(g['three_real'] - 1) < 1e-12)
ok('too few runs give no buyers', S.one_group(S.Group('g', 'C', 's', nm, size, A[:20]))['buyers'] is None)
ok('empty group in words', 'left_out' in S.one_group(S.Group('g', 'C', 's', nm, size, [])))
ok('seven brands in words', 'left_out' in S.one_group(S.Group('g', 'C', 's', nm[:7], size[:7], A)))
for t, al, e in (('the United States', 'United', False), ("United's fares", 'United', True), ('North American carriers', 'American', False),
                 ('fly to Alaska now', 'Alaska', False), ('the Southwest region', 'Southwest', False), ('Delta (best)', 'Delta', True), ('**Alaska** and United', 'Alaska', True)):
    ok('short name: ' + t, S.short_name_counts(t, t.index(al), al) == e)
print('ALL', n, 'PASSED')
