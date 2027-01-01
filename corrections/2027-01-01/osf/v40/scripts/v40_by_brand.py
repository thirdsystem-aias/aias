"""v0.40 without each brand that has a tie with the author's corporate group, one at a time: every result of the verdict file and of the post-scoring file.
Computed after publication, not pre-registered (DEVIATIONS Entry 0 promised every result with and without the brand concerned).
Imports the committed post-scorer, which imports the locked scorer unchanged. usage: v40_by_brand.py STUDY_ROOT OUT_FOLDER"""
import sys, json
from pathlib import Path
sys.dont_write_bytecode = True
ROOT, OUT = Path(sys.argv[1]).resolve(), Path(sys.argv[2])
sys.path.insert(0, str(ROOT / 'osf/v40/scripts'))
import postscore_v0_40 as P, score_v0_40 as S
P.check_inputs(ROOT)
base = P.frozen_scorer(ROOT, S.PERMS)
P.closure_checks(base, ROOT, S.PERMS)
raw = (ROOT / P.REL['verdicts']).read_bytes()
pub = json.loads(raw)
pps = json.loads((ROOT / P.OUT_JSON).read_text())
d4 = list(pub['sensitivity']['S-D4']['excluded'])
assert json.dumps(base.run(expected=P.EXPECTED_CALLS), indent=2, default=str).encode() == raw, 'the full run differs from v40_verdicts.json'
want = {'ceiling': pps['ceiling'], 'd1_ai_share': pps['prereg']['d1_ai_share'], 'per_test': pps['prereg']['per_test']}
assert P._same(P.line_postscore(base, d4), want)
print('closure ok', flush=True)
_co = P.ceiling_of
P.ceiling_of = lambda v, c: P.not_evaluable(v.leader[c]) if v.leader[c] not in v.unit_of else _co(v, c)
H = ('H_Reinforce', 'H_Amplify', 'H_Afterlife', 'H_Decay', 'H_Flag', 'H_Search')
DEF = [('TD Bank', '1238565', ()), ('Chase', '1039502', ('JPMC',)), ('American Express', '1275216', ()), ('M&T', '1037003', ()), ('First Citizens', '1075612', ()), ('Delta', 'DL', ('DL',))]
L = {}
for name, u, gone in DEF:
    v = P.scoi_without(base, {u}, gone)
    if gone: v.__class__ = P.RegisteredLeaderGuard
    run = P._cleaned(v.run(expected=P.EXPECTED_CALLS))
    try:
        ps = P.line_postscore(v, d4)
    except KeyError:  # without Chase the leader test has no subject among the banks, so the by-test block can't be made
        ps = P._cleaned({'ceiling': P.ceiling(v), 'd1_ai_share': P.d1_ai_share(v, d4), 'per_test': {}})
    L[name] = {'removed': P.scoi_unit_rows(base, [u]), 'verdicts': run, 'postscore': ps, 'diff': {'verdict_file': P.value_diff(pub, run), 'postscore': {q: P.value_diff(want[q], ps[q]) for q in want if ps[q]}}}
    if gone:
        w = P.scoi_without(base, {u})
        L[name]['H_Flag_with_its_status_answers_kept'] = P._cleaned({'H_Flag': w.h_flag()})
    print(name, [run[h]['verdict'] for h in H], L[name]['diff']['verdict_file']['labels_changed'], flush=True)
doc = {'_meta': {'phase': 'v0.40', 'what': 'computed after publication, not pre-registered', 'script': 'v40_by_brand.py', 'permutations': S.PERMS, 'seed': S.SEED, 'inputs': {n: {'file': P.REL[n], 'sha256': P.sha256(ROOT / P.REL[n])} for n in P.REL}}, 'lines': L}
OUT.mkdir(parents=True, exist_ok=True)
(OUT / 'v40_by_brand.json').write_text(json.dumps(doc, indent=1, ensure_ascii=False, default=str) + '\n')
get, row = P._get, P._row
R = [pub] + [L[k]['verdicts'] for k in L]
def line(label, f): return row([label] + [f(r) for r in R])
T = ['# v0.40 without each brand that has a tie, one at a time', '',
     'Computed after publication and not pre-registered. Entry 0 of the deviations record promised that a tie found later would come with every result with and without the brand. The locked scorer runs again on the same coded answers with one brand taken out. The registered verdicts stand as published.', '',
     row(['Result', 'Published'] + ['Without ' + k for k in L]), '|' + '---|' * (len(R) + 1)]
T += [line(h, lambda r, h=h: get(r, h, 'verdict')) for h in H]
for c, cn in (('airline', 'airlines'), ('bank', 'banks')):
    T.append(line(f'H_Reinforce, {cn}: rho', lambda r, c=c: P._rho(get(r, 'H_Reinforce', c))))
    T.append(line(f'H_Amplify, {cn}: ratio of the leader', lambda r, c=c: 'no leader' if get(r, 'H_Amplify', c, 'evaluable') is False else P._amp(get(r, 'H_Amplify', c))))
T.append(line('H_Flag: living brands flagged', lambda r: P._flag(get(r, 'H_Flag'))))
T.append(row(['Values of the verdict file that change', '-'] + [str(len(L[k]['diff']['verdict_file']['changed'])) for k in L]))
T += ['', '**Verdict words and flags that change, sensitivities included**', '']
for k in L:
    d = L[k]['diff']['verdict_file']['labels_changed']
    T.append(f'- {k}: ' + ('none.' if not d else '; '.join(f'`{a}` {b} to {c}' for a, b, c in d) + '.'))
T += ['', 'Every value, with every sensitivity and every post-scoring result, is in `v40_by_brand.json`, beside its difference from the published files. Without Chase the by-model results aren\'t there, because the leader test of the banks has no leader.']
(OUT / 'v40_by_brand.md').write_text('\n'.join(T) + '\n')
print('\n'.join(T))
