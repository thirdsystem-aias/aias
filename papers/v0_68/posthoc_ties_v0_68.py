"""Post hoc, no verdict. The registered tests without the brands whose ties were found after the result (December 23, 2026).
Reads the studies' committed codes and calls their own scorers (functions, seeds, draws). Writes only next to this file.
Usage: this file, with no argument."""
import csv, json, sys
import numpy as np
from pathlib import Path
sys.dont_write_bytecode = True
HERE, n = Path(__file__).resolve().parent, Path(__file__).stem[-2:]
sys.path.insert(0, str(HERE.parents[1] / f'osf/v{n}/scripts'))
res, show = {}, {}
if n in ('72', '73'):
    mod = __import__(f'config_v0_{n}'); S = __import__(f'score_v0_{n}'); K = mod
    V = json.load(open(K.DATA / f'v{n}_verdicts.json')); rows = S.coded(); B = S.O.brands() if hasattr(S, 'O') else __import__('outside_v0_72').brands()
    y, _ = S.rates(rows, B); brand, tied = np.array(B['brand']), np.array(B['tie']) != '0'
    tests = getattr(K, 'NOW', None) or list(V['tests'])
    def run(gone, draws=K.DRAWS):
        keep = ~np.isin(brand, list(gone)); r = {}
        for t in tests:
            m, a, lab, note = S.one_test(y, B, t, keep, draws); r[t] = dict(main=m, second=a, label=lab)
        return r
    old = set(brand[tied])
    if n == '72':
        new = {'Absolut'}; sets = {'registered': set(), 'without Absolut': new, 'without the marked ones, as registered': old, 'without the marked ones and Absolut': old | new}
    else:
        new, ag = {'Crocs', 'Nike', 'Delta'}, {'Ross', 'Burlington', 'Starbucks', "Domino's"}
        sets = {'registered': set(), 'without Crocs': {'Crocs'}, 'without Nike': {'Nike'}, 'without Delta': {'Delta'}, 'without the three new': new, 'without the eleven, as registered': old, 'without all fourteen': old | new, 'without the four agency brands': ag, 'without all seven agency brands': ag | new, 'without Frontier': {'Frontier'}, 'without the four agency brands and Crocs': ag | {'Crocs'}, 'without all fifteen': old | new | {'Frontier'}}
    assert (old | new) <= set(brand), (old | new) - set(brand)
    for k, g in sets.items():
        res[k] = run(g); show[k] = {t: (x['label'], *(round(x['main'][q], 4) for q in ('value', 'low', 'high')), x['main']['brands']) for t, x in res[k].items()}
        print(k, show[k], flush=True)
    if n == '73':                                                              # each company left out in turn, with the registered draws and seed
        one = {b: run({b}) for b in brand}
        res['one company out'] = {'draws': K.DRAWS, **{t: {q: [b for b in one if (one[b][t]['label'] == 'CONFIRMED') == (q == 'confirmed')] for q in ('confirmed', 'not_confirmed')} for t in tests}}
        fifteen = old | new | {'Frontier'}
        res['one more out after the fifteen, advertising confirmed'] = [b for b in brand if b not in fifteen and run(fifteen | {b})['H_AdMoney']['label'] == 'CONFIRMED']
    for t in tests:
        assert abs(res['registered'][t]['main']['value'] - V['tests'][t]['main']['value']) < 1e-12 and abs(res['registered'][t]['main']['low'] - V['tests'][t]['main']['low']) < 1e-12
elif n == '71':
    import config_v0_71 as K, score_v0_71 as S
    rows, mp, V = list(csv.DictReader(open(K.DATA / 'v71_coded.csv', encoding='utf-8'))), S.Map(), json.load(open(K.DATA / 'v71_verdicts.json'))
    y, lead, tot = S.counts(rows, mp); absent = (~mp.town & ~mp.clash).astype(float)
    nz = lambda r: {k: r[k] for k in ('value', 'low', 'high', 'banks', 'cities') if k in r}
    names = {b['bank'] for b in mp.banks}
    def run(gone):
        assert gone <= names
        k = np.array([b['bank'] not in gone for b in mp.banks])
        r = {'H_Local': S.h_local(y[k], mp.share[k], mp.here[k]), 'outside': S.h_local(y[k], mp.share[k], (mp.here & ~mp.home)[k]), 'farther': S.h_farther(y[k], mp.share[k], mp.here[k], mp.miles[k]), 'rivals': S.h_rivals(y[k], mp.share[k], (mp.here & ~mp.home)[k], mp.rivals),
             'H_Hometown': S.h_hometown(lead, tot, [q for q in mp.leaders if q['giant'] not in gone], skip=gone), 'H_Map': S.h_map(y[k], absent[k])}
        lab = {'H_Local': S.label_local(r['H_Local'], r['outside'], r['farther'], r['rivals']), 'H_Hometown': S.side(r['H_Hometown'], 0.0, 'CONFIRMED', 'FALSIFIED'), 'H_Map': S.side(r['H_Map'], K.ABSENT_BAR, 'FALSIFIED', 'CONFIRMED')}
        return {**{a: nz(b) for a, b in r.items()}, 'labels': lab}
    for k, g in {'registered': set(), 'without First Citizens': {'First Citizens'}, 'without TD Bank, M&T and First Citizens': {'TD Bank', 'M&T', 'First Citizens'}, 'without First Citizens and Flagstar': {'First Citizens', 'Flagstar'}, 'without Flagstar': {'Flagstar'}, 'without the two, as registered': {'TD Bank', 'M&T'}, 'without all four': {'TD Bank', 'M&T', 'First Citizens', 'Flagstar'}}.items():
        res[k] = run(g); print(k, {h: tuple(round(res[k][h][q], 4) for q in ('value', 'low', 'high')) + (res[k][h].get('banks', res[k][h].get('cities')),) for h in ('H_Local', 'H_Hometown', 'H_Map')}, res[k]['labels'], flush=True)
    assert all(abs(res['registered'][h][k] - V[h][k]) < 1e-12 for h in ('H_Local', 'H_Hometown', 'H_Map') for k in ('value', 'low', 'high'))
    print('Flagstar leads', [q['city'] for q in mp.leaders if q['leader'] == 'Flagstar'])
else:
    import config_v0_68 as K, score_v0_68 as S, stats_v0_68 as T
    rows, V = list(csv.DictReader(open(K.DATA / 'v68_coded.csv', encoding='utf-8'))), json.load(open(K.DATA / 'v68_verdicts.json'))
    c, old, new = S.cubes(rows), V['old_seats'], V['new_seats']
    vals = {k: S.values(c, old, f) + S.values(c, new, f) for k, f in S.STATS.items()}
    named = {(s, S.NAME[s, k]): (s, k) for s, k in S.KEYS}
    E3 = {('v20', x) for x in ('Eucerin', 'Lancôme', 'SkinCeuticals', 'La Roche-Posay', 'CeraVe')} | {('v21', x) for x in ('Maybelline', "L'Oréal Paris", 'NYX Professional Makeup', 'Giorgio Armani Beauty')} | {('v19', 'Denon')} | {('v22', x) for x in ('BMW', 'Bentley', 'Cadillac', 'Chevrolet', 'Ford', 'Hyundai', 'Lucid', 'Mercedes-Benz', 'Polestar', 'Porsche', 'Rivian', 'Tesla', 'Toyota', 'Volkswagen')}
    wide = {named[x] for x in E3} | set(K.TIED); assert len(S.KEYS) - len(wide) == 87
    two = {named['v20', 'Cetaphil'], named['v19', 'Sennheiser']}; four = two | {named['v22', 'Volkswagen'], named['v21', "L'Oréal Paris"]}
    def run(gone):
        k = np.array([q not in gone for q in S.KEYS]); r = {}
        for m, v in vals.items():
            x = T.analyse([np.where(k, z, np.nan) for z in v], S.G, K.SEED_BOOT, K.DRAWS)
            r[m] = {'brands': x['n'], 'again': T.again(x['old_again']['est'], x['new_again']['est']), 'across': x['across'], 'drop': x['drop']}
        g = lambda m: (r[m]['drop']['lo'], r[m]['drop']['hi'], r[m]['again'])
        r['labels'] = [S.primary_label(*g('score')), S.level_label(r['score']['across']['est'], K.CARRY, K.LOST, r['score']['brands']), S.primary_label(*g('kappa'), K.ITEM_SMALL), S.primary_label(*g('ratio')), S.level_label(r['inclusion']['across']['est'], K.INCL_BAR, .5, r['inclusion']['brands'])]
        return r
    for k, g in {'registered': set(), 'without Cetaphil and Sennheiser': two, 'without the four new agency brands': four, 'without the six, as registered': set(K.TIED), 'without the six and the four': set(K.TIED) | four, 'without every tie of Entry 3': wide, 'without every tie of Entry 3, Cetaphil and Sennheiser': wide | two}.items():
        res[k] = run(g); r = res[k]; print(k, len(S.KEYS) - len(g), {m: (r[m]['brands'], round(r[m]['again'], 4), *(round(r[m][p][q], 4) for p in ('across', 'drop') for q in ('est', 'lo', 'hi'))) for m in ('score', 'inclusion')}, r['labels'], flush=True)
    assert abs(res['registered']['score']['drop']['est'] - V['H_Model_Change']['drop']['est']) < 1e-12 and abs(res['registered']['score']['drop']['lo'] - V['H_Model_Change']['drop']['lo']) < 1e-12
json.dump({'label': 'post hoc, no verdict', 'made': 'December 23, 2026, after the result', **res}, open(HERE / f'posthoc_ties_v0_{n}.json', 'w'), indent=1, ensure_ascii=False, default=float)
