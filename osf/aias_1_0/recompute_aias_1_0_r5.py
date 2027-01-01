"""Recompute every number that is new or changed in revision r5 of the AIAS 1.0 synthesis paper.

Reads stored answers from this repository's history. Makes no model or network calls.
Version of December 25, 2026: names are also read in their short forms (SHORT). The value "locked C" keeps the locked rule.
Usage (from the repository root): python scripts/recompute_aias_1_0_r5.py
"""
import csv,io,json,re,glob,itertools,subprocess,unicodedata,collections
import numpy as np
from scipy import stats
from pathlib import Path
A=str(Path(__file__).resolve().parents[1])
REF={'19':'v0.19-acquired:osf/v19/','20':'v0.20-acquisition-locked:osf/v20/','21':'a785b27:osf/v21/','22':'program-docs:osf/v22/'}
def local(v,f): return io.StringIO(show(REF[str(v)]+f))
def show(p): return subprocess.run(['git','-C',A,'show',p],capture_output=True,text=True,check=True).stdout
def fold(s,q=True):
    s=''.join(c for c in unicodedata.normalize('NFKD',s) if not unicodedata.combining(c)).casefold()
    return s.replace('\u2019',"'").replace('\u2018',"'") if q else s
# Short names and other spellings of the brands of v0.19 to v0.21 and of the outside brands of v0.21 (added December 25, 2026).
# An answer that says only "MAC" names MAC Cosmetics. Read with accents removed and capitals kept. A bare "L'Oreal" is not counted, because the parent group has the same name.
SHORT={'MAC Cosmetics':r'MAC','NYX Professional Makeup':r'NYX','e.l.f. Cosmetics':r'[Ee]\.[Ll]\.[Ff]\.?|ELF','Giorgio Armani Beauty':r'(?:Giorgio )?Armani(?: Beauty)?','Tom Ford Beauty':r'Tom Ford',
 'ZMF Headphones':r'ZMF','Dan Clark Audio':r'Dan Clark|DCA|Mr ?Speakers','Audio-Technica':r'Audio Technica|ATH-[A-Z]*\d+\w*','Dior Beauty':r'Dior','Chanel Beauty':r'Chanel','Yves Saint Laurent Beauty':r'YSL|Yves Saint Laurent',
 'Tarte Cosmetics':r'[Tt]arte','ILIA Beauty':r'ILIA|Ilia','Saie Beauty':r'Saie','Merit Beauty':r'Merit','Givenchy Beauty':r'Givenchy'}
def short(t,b): return b in SHORT and bool(re.search(r'(?<![A-Za-z0-9])(?:'+SHORT[b]+r')(?![A-Za-z0-9])',''.join(c for c in unicodedata.normalize('NFKD',t) if not unicodedata.combining(c)).replace('\u2011','-')))
def named(t,b,q=True): return bool(re.search(r'(?<!\w)'+re.escape(fold(b,q))+r'(?!\w)',fold(t,q))) or (q and short(t,b))
def ci(x,c):
    g=np.random.default_rng(1621+ord(c)); x=np.array(x,float); return [round(float(v),3) for v in np.percentile([g.choice(x,len(x)).mean() for _ in range(10000)],[2.5,97.5])]
def rho(a,b): return round(float(stats.spearmanr(a,b)[0]),3)
O={}
# v0.16
j=json.loads(show('v0.16-published:osf/v16/analysis/canonical_scoring.json')); pb=list(csv.DictReader(io.StringIO(show('v0.16-published:osf/v16/analysis/per_brand_paired.csv'))))
k=[r for r in pb if r['trends_worldwide_t1_eligible']=='True' and r['trends_worldwide_t2_eligible']=='True' and r['brand_age_years']]
O['v16']={'n':len(k),'rho_t1':rho([float(r['ai_t1_pct']) for r in k],[float(r['trends_worldwide_t1_mean']) for r in k]),'rho_t2':rho([float(r['ai_t2_pct']) for r in k],[float(r['trends_worldwide_t2_mean']) for r in k]),'panel':len(pb)}
P=[stats.spearmanr(range(6),p)[0] for p in itertools.permutations(range(6))]; pr=np.mean([x>=.85-1e-9 for x in P]); O['v16']['share of random orders of 6 brands below 0.85']=round(1-pr,4); O['v16']['both waves, independent']=round((1-pr)**2,4)
crit=min(x for x in P if np.mean([abs(y)>=x-1e-9 for y in P])<=.05); O['v16']['two-sided 5% critical rho, n=6']=round(crit,3)
# v0.17
log=list(csv.DictReader(io.StringIO(show('v0.17-phase-b-locked:osf/v17/registries/topic_id_resolution_log_v0.17.csv'))))
led=list(csv.DictReader(io.StringIO(show('v0.17-phase-b-locked:osf/v17/classification_ledger.csv'))))
tx=[]
T='v0.17-phase-b-locked'
for f in sorted(x for x in subprocess.run(['git','-C',A,'ls-tree','-r','--name-only',T,'osf/v17/data/phaseB_queries'],capture_output=True,text=True,check=True).stdout.split('\n') if x.endswith('.json')):
    o=json.loads(show(T+':'+f))
    def g(x):
        if isinstance(x,dict):
            for a,b in x.items():
                if a in('response','response_text','raw_response') and isinstance(b,str): tx.append(b); return
                g(b)
        elif isinstance(x,list): [g(y) for y in x]
    g(o)
O['v17']={'answers':len(tx),'counts':{r['brand_canonical']:[r['cell'],int(r['total_mentions_of_18']),sum(named(t,r['brand_canonical']) for t in tx)] for r in log},'named at all':sum(int(r['total_mentions_of_18'])>0 for r in log),
 'recognition asked for':sorted({r['brand'] for r in led}),'anchored':{b:sum(r['anchored']=='1' for r in led if r['brand']==b) for b in {r['brand'] for r in led}},'recognition question':led[0]['query']}
# v0.18
PA=json.loads(show('program-docs:data/phase_a/v0.18/phase_a_results.json')); PB=json.loads(show('program-docs:data/phase_b/v0.18/phase_b_results.json'))
R={k:v['response']['raw_response'] for k,v in PB['_raw_query_records'].items()}; o={}
for c in PA['cells']:
    al={'Comme des Garçons Parfums':'Comme des Garçons'}
    o[c]=[(b['brand'],b['c_p_score'],sum(named(t,al.get(b['brand'],b['brand'])) for t in R.values())) for b in PA['cells'][c]['per_brand']]
allb=[(c,)+r for c in o for r in o[c]]
def cells(rows): z=collections.Counter(r[0] for r in rows); return dict(z)
O['v18']={'rows':o,'iwachu':cells([r for r in allb if r[2]>=5 and r[3]<=2]),'n iwachu':sum(r[2]>=5 and r[3]<=2 for r in allb),'C_P 0 or low but named':[(r[1],r[2],r[3]) for r in allb if r[2]<=2 and r[3]>=1],
 'modal':{c:round(max(collections.Counter(r[1] for r in o[c]).values())/8,3) for c in o},'distinct':{c:len({r[1] for r in o[c]}) for c in o},'top2':{c:round(sum(sorted((r[2] for r in o[c]),reverse=True)[:2])/max(1,sum(r[2] for r in o[c])),4) for c in o},
 'gemini-2.5-flash':[(len(t),t[-40:]) for k,t in R.items() if k.endswith('__gemini-2.5-flash')],'its mentions':sum(named(t,r[1]) for k,t in R.items() if k.endswith('__gemini-2.5-flash') for r in allb)}
# v0.19 to v0.22, two waves
def w(v,wave):
    if v==19:
        s=local(19,'phase_b_responses.jsonl').read() if wave==1 else show('program-docs:osf/v34/data/v19/phase_b_responses.jsonl')
        return [(q['panel_model'],q['query_id'].split('__')[1][:2],q['response'],q.get('timestamp_utc') or q.get('timestamp') or '') for q in map(json.loads,s.splitlines())]
    s=local(v,'phase_b_results.csv').read() if wave==1 else show(f'program-docs:osf/v34/data/v{v}/phase_b_results.csv')
    return [(x['model'],x['frame_id'],x['response_text'],x['timestamp']) for x in csv.DictReader(io.StringIO(s))]
cell={v:{x['brand']:x['cell'] for x in csv.DictReader(local(v,'phase_a_results.csv'))} for v in(20,21,22)}
cell[19]={x['brand']:x['cell'][0] for x in csv.DictReader(local(19,'panel_registry_v0_19.csv'))}
def cp(v):
    a=list(csv.DictReader(local(v,'phase_a_results.csv'))); f=([k for k in a[0] if k in('response_text','raw_response','response')] or [None])[0]
    z=collections.Counter()
    if f is None:
        n=[k for k in a[0] if k.lower() in('c_p','cp','c_p_score','recognition_yes','recognized','score')][0]
        for r in a: z[r['brand']]+= (r[n] in('True','1','yes')) if len(a)>30 else int(r[n])
        return z
    for r in a: z[r['brand']]+=fold(r[f]).lstrip(' *#').startswith('yes')
    return z
V=json.loads(show('program-docs:osf/methodology/v1_6/reference_vocabs/cosmetics_v021.json')); nm=[x if isinstance(x,str) else x.get('brand') or x.get('name') for x in V['market_share_brands']]
def cnt(X,bs,q=True): return {b:(sum(named(t,b,q) for m,f,t,_ in X if f in('q1','q2','q3')),sum(named(t,b,q) for m,f,t,_ in X if f in('q4','q5','q6'))) for b in bs}
for v in(19,20,21,22):
    o={}; C={}
    B=list(cell[v]); c_p=cp(v); o['modal']={z:round(max(collections.Counter(c_p[b] for b in B if cell[v][b]==z).values())/sum(cell[v][b]==z for b in B),3) for z in sorted(set(cell[v].values()))}; o['distinct']={z:len({c_p[b] for b in B if cell[v][b]==z}) for z in o['modal']}
    for k in(1,2):
        X=w(v,k); c=C[k]=cnt(X,B); d={}
        d['dates']=(min(x[3] for x in X)[:10],max(x[3] for x in X)[:10]); d['rho channels']=rho([c[b][0] for b in B],[c[b][1] for b in B])
        for z in o['modal']:
            y=[c[b][1]-c[b][0] for b in B if cell[v][b]==z]; yk=[c[b][1]-c[b][0] for b in B if cell[v][b]==z and sum(c[b])]
            d['delta '+z]=(round(float(np.mean(y)),3),ci(y,z),'after attrition',len(yk),round(float(np.mean(yk)),3) if yk else None,ci(yk,z) if yk else None)
        d['type2']=[(b,cell[v][b],*c[b]) for b in B if c[b][0]<=2 and c[b][1]>=5]; d['type1']=[(b,cell[v][b],*c[b]) for b in B if c[b][0]>=5 and c[b][1]<=2]
        if k==1: d['iwachu']=cells([(cell[v][b],) for b in B if c_p[b]>=5 and c[b][0]<=2]); d['rho C_P,R_cat']=rho([c_p[b] for b in B],[c[b][0] for b in B]) if len(set(c_p.values()))>1 else None
        fr={f:[sum(named(t,b) for m,q,t,_ in X if q==f) for b in B] for f in('q1','q2','q3','q4','q5','q6')}
        s=[];a=[]
        for i,l in itertools.combinations(fr,2): (s if (i<'q4')==(l<'q4') else a).append(stats.spearmanr(fr[i],fr[l])[0])
        d['question pairs same channel, across']=(round(float(np.mean(s)),3),round(float(np.mean(a)),3))
        if v in(20,21):
            for drop in('q5','q6',('q5','q6')):
                kp=[f for f in('q4','q5','q6') if f not in drop]; e={}
                for z in o['modal']:
                    y=[sum(fr[f][i] for f in kp)/len(kp)-c[b][0]/3 for i,b in enumerate(B) if cell[v][b]==z]; e[z]=(round(float(np.mean(y)),3),ci(y,z))
                d[f'per question, without {drop}']=e
        o[f'wave {k}']=d
    o['retest cat']=rho([C[1][b][0] for b in B],[C[2][b][0] for b in B]); o['retest cult']=rho([C[1][b][1] for b in B],[C[2][b][1] for b in B]); o['retest total']=rho([sum(C[1][b]) for b in B],[sum(C[2][b]) for b in B])
    if v==19: o['flash len w1']=[len(t) for m,f,t,_ in w(19,1) if m=='gemini-2.5-flash']; o['flash mentions w1']=sum(named(t,b) for m,f,t,_ in w(19,1) if m=='gemini-2.5-flash' for b in B); o['mentions by model']={m0:sum(named(t,b) for m,f,t,_ in w(19,1) if m==m0 for b in B) for m0 in {x[0] for x in w(19,1)}}
    if v==21:
        for k in(1,2): t=cnt(w(21,k),nm); o[f'off panel >=6 wave {k}']=sorted([(b,*x) for b,x in t.items() if sum(x)>=6],key=lambda z:-z[1]-z[2])
    if v==20: L=cnt(w(20,1),B,False); y=[L[b][1]-L[b][0] for b in B if cell[v][b]=='C']; o['locked C']=(float(np.mean(y)),ci(y,'C'),float(np.mean([L[b][0] for b in B if cell[v][b]=='C'])))
    O[f'v{v}']=o
json.dump(O,open(Path(A)/'osf/aias_1_0/aias_1_0_r5_recompute.json','w'),indent=1,ensure_ascii=False,default=str)
for k,v in O.items(): print('##',k); [print('  ',a,b) for a,b in v.items()]
