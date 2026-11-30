#!/usr/bin/env python3
"""
site_explorer_v45.py -- adds the v0.45 (t5) study explorer to a WEBSITE worktree, following the v0.42 pattern
(claude/study-explorers.md steps 1-3): a reader in scripts/explorer_fixtures.py (v45(), '--only v0-45'), the labels in
scripts/explorers.py (PLAIN['v0.45'] = v0.42's labels with t5's collection date; ORDER), and the study in
tests/unit/explorers.test.ts (IDS, scoped list, figures from the paper).

  python3 rehearsal/scripts/site_explorer_v45.py SITE_WORKTREE

Idempotent edits by exact anchors (refuses if an anchor is missing or occurs twice). REHEARSAL: the site worktree
must be on a rehearsal-* branch. The reader itself reads the research repo (git show) or, with --t5-dir, a folder
holding t5_raw.jsonl and coded/ (the rehearsal's SYNTHETIC case).
"""
import subprocess
import sys
from pathlib import Path

site = Path(sys.argv[1])
br = subprocess.run(["git", "-C", str(site), "branch", "--show-current"], capture_output=True, text=True).stdout.strip()
if not br.startswith("rehearsal-"):
    raise SystemExit(f"REFUSED: rehearsal-* branches only (this is {br!r})")

READER = r'''

T5_REF = 'v0.45-scored'                                  # tag on v0.45's scored commit (RUNBOOK_t5 step 9; not yet created)
T5_CODED_DIR = 'osf/v45/sensitivity/out/coded_t5'        # S-Q coded tables (the v0.42 explorer shows the corrected coding)
T5_RAW = 'osf/v45/data/t5_raw.jsonl'


def v45(repo, ref=T5_REF, t5_dir=None):
    """v0.45 (t5): v0.42's three models, 112 brands and questions asked again three weeks later, search off (S0). Same
    shape and checks as v42(): named[brand][question] counts answers (model x run) out of 9. Read with git show at
    T5_REF (probes, registry, coded tables, raw call times), or, with t5_dir (REHEARSAL), the coded tables and the raw
    file from that folder (t5_dir/coded, t5_dir/t5_raw.jsonl) and the rest from ref."""
    def show(p):
        if t5_dir and p.startswith(T5_CODED_DIR + '/'):
            return open(os.path.join(t5_dir, 'coded', p.rsplit('/', 1)[1]), 'rb').read()
        if t5_dir and p == T5_RAW:
            return open(os.path.join(t5_dir, 't5_raw.jsonl'), 'rb').read()
        return subprocess.run(['git', '-C', repo, 'show', f'{ref}:{p}'], capture_output=True, check=True).stdout
    commit = subprocess.run(['git', '-C', repo, 'rev-parse', ref], capture_output=True, check=True, text=True).stdout.strip()
    hashes = {}

    def get(p):
        b = show(p)
        hashes[p] = hashlib.sha256(b).hexdigest()
        return b

    def rows(p):
        return list(csv.DictReader(io.StringIO(get(p).decode('utf-8'))))
    ids = [m[1] for m in T4_MODELS]
    probes = [json.loads(l) for l in get('osf/v45/prereg/probes_v0_45.jsonl').decode('utf-8').splitlines() if l.strip()]
    reg19 = rows('osf/v19/panel_registry_v0_19.csv')
    groups, brands, questions, probe_by_set, registry = [], [], [], {}, {}
    for sub, sid, short in T4_CATS:
        pa = [p for p in probes if p['substrate'] == sub and p['phase'] == 'A']
        pb = [p for p in probes if p['substrate'] == sub and p['phase'] == 'B']
        if len(pb) != 6:
            fail(f'v0.45: {sub} has {len(pb)} open questions, expected 6')
        probe_by_set[sid] = pa[0]['prompt'].replace(pa[0].get('brand') or pa[0]['brand_id'], '{brand}')
        if pa[0].get('spirit_type'):
            probe_by_set[sid] = probe_by_set[sid].replace(pa[0]['spirit_type'], '{spirit_type}')
        if sub == 'v19':
            cells = {r['brand']: r['cell'][0] for r in reg19}
            registry[sub] = [(p['brand_id'], f'{sid}/{p["brand_id"]}', short + '-' + cells[p['brand_id']]) for p in pa]
            gs = ['A', 'B']
        elif sub == 'v23':
            gs = []
            for p in pa:
                if p['tier'] not in gs:
                    gs.append(p['tier'])
            registry[sub] = [(p['brand_id'], f'{sid}/{p["brand"]}', f'{short}-{p["tier"]}') for p in pa]
        else:
            gs = sorted({p['cell'] for p in pa})
            registry[sub] = [(p['brand'], f'{sid}/{p["brand"]}', f'{short}-{p["cell"]}') for p in pa]
        groups += [[f'{short}-{g}', g] for g in gs]
        brands += [[name, g] for _, name, g in registry[sub]]
        for p in pb:
            questions.append([f'{sub}:{p["probe_id"].split("__")[-1]}', sid, p['prompt']])
    if len(brands) != 112 or len({n for n, _ in brands}) != 112:
        fail('v0.45: expected 112 distinct brands')
    qid = {(q[0].split(':')[0], q[0].split(':')[1]): q[0] for q in questions}
    recognized, named_by = {}, {}
    for sub, sid, short in T4_CATS:
        name_of = {i: n for i, n, _ in registry[sub]}
        a = rows(f'{T5_CODED_DIR}/{sub}_phase_a.csv')
        b = rows(f'{T5_CODED_DIR}/{sub}_phase_b.csv')
        for n in name_of.values():
            recognized[n] = [None] * 3
            named_by[n] = {q[0]: None for q in questions}
            for q in questions:
                if q[1] == sid:
                    named_by[n][q[0]] = [0, 0, 0]
        seen = set()
        for r in a:
            if r['condition'] != 'S0':
                fail('v0.45: a recognition row is not S0')
            n = name_of[r['brand']]
            j = ids.index(r['model'])
            if recognized[n][j] is not None:
                fail(f'v0.45: {n} has two recognition answers from one model')
            if r['recognized'] not in ('0', '1'):
                fail(f'v0.45: a recognition answer for {n} is not coded')
            recognized[n][j] = int(r['recognized'])
        cnt = {}
        for r in b:
            if r['condition'] != 'S0':
                continue
            n = name_of[r['brand']]
            key = (n, r['model'], r['run'], r['frame_id'])
            if key in seen:
                fail(f'v0.45: duplicate answer {key}')
            seen.add(key)
            if r['mentioned'] not in ('0', '1'):
                fail(f'v0.45: a naming code for {n} is not 0 or 1')
            named_by[n][qid[(sub, r['frame_id'])]][ids.index(r['model'])] += int(r['mentioned'])
            cnt[(n, r['model'], r['frame_id'])] = cnt.get((n, r['model'], r['frame_id']), 0) + 1
        if len(seen) != len(name_of) * 3 * 3 * 6 or any(v != 3 for v in cnt.values()):
            fail(f'v0.45: {sub} does not have every brand x model x question x 3 runs in S0 (a model lost at t5 '
                 'needs its own explorer rule)')
    if any(x is None for v in recognized.values() for x in v):
        fail('v0.45: a recognition answer is missing')
    named = {n: {q: (None if v is None else sum(v)) for q, v in by.items()} for n, by in named_by.items()}
    stamps = sorted(r['started_utc'][:16] for r in (json.loads(l) for l in get(T5_RAW).decode('utf-8').splitlines() if l.strip()) if r['status'] == 'ok' and r['condition'] == 'S0')
    synthetic = bool(t5_dir)
    return {
        'id': 'v0.45',
        'source': ('SYNTHETIC REHEARSAL, NOT RESULTS: ' if synthetic else '') +
                  f'AIAS v0.45 (osf/v45 at {ref} of the research repo, commit {commit[:7]}), compacted from the coded S0 files '
                  f'{T5_CODED_DIR}/v19..v23_phase_a.csv and _phase_b.csv (typographic apostrophes read as straight ones, '
                  'DEVIATIONS Entry 2, as on the v0.42 explorer), data/t5_raw.jsonl (call times), prereg/probes_v0_45.jsonl '
                  'and osf/v19/panel_registry_v0_19.csv for the site’s explorer and fact checks.',
        'commit': commit,
        'sha256': hashes,
        'collected': [stamps[0], stamps[-1]],
        'models': [list(m) for m in T4_MODELS],
        'runs': 3,
        'probe': '',
        'probes': probe_by_set,
        'groups': groups,
        'brands': brands,
        'questions': questions,
        'recognized': recognized,
        'named': named,
        'namedBy': named_by,
    }
'''


def edit(path, pairs):
    t = path.read_text(encoding="utf-8")
    for a, b in pairs:
        if b in t:
            continue
        if t.count(a) != 1:
            raise SystemExit(f"{path.name}: anchor {a[:70]!r} found {t.count(a)} times")
        t = t.replace(a, b, 1)
    path.write_text(t, encoding="utf-8")


ef = site / "scripts/explorer_fixtures.py"
t = ef.read_text(encoding="utf-8")
if "def v45(" not in t:
    anchor = "\n\nV44_REF = 'v0.44'"
    if t.count(anchor) != 1:
        raise SystemExit("explorer_fixtures.py: V44_REF anchor")
    t = t.replace(anchor, READER.rstrip("\n") + anchor, 1)
    ef.write_text(t, encoding="utf-8")
edit(ef, [
    ("    ap.add_argument('--only', help=",
     "    ap.add_argument('--t5-git', help='v0.45: the research repo (git show at T5_REF)')\n"
     "    ap.add_argument('--t5-ref', default=T5_REF)\n"
     "    ap.add_argument('--t5-dir', help='v0.45 REHEARSAL: a folder with t5_raw.jsonl and coded/ (SYNTHETIC)')\n"
     "    ap.add_argument('--only', help="),
    ("        if args.only != 'v0-42':\n",
     "        if args.only == 'v0-45':\n"
     "            if not args.t5_git:\n"
     "                fail('--only v0-45 needs --t5-git')\n"
     "            write('v0-45', v45(args.t5_git, args.t5_ref, args.t5_dir))\n"
     "            return\n"
     "        if args.only != 'v0-42':\n"),
])
ex = site / "scripts/explorers.py"
edit(ex, [("ORDER = ['v0-18', 'v0-19', 'v0-20', 'v0-21', 'v0-22', 'v0-24', 'v0-42', ",
           "ORDER = ['v0-18', 'v0-19', 'v0-20', 'v0-21', 'v0-22', 'v0-24', 'v0-42', 'v0-45', ")])
print("explorer reader and ORDER added; next: PLAIN['v0.45'] (site_plain_v45 step), fixture, explorers.py, tests")
