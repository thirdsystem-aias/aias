"""Independent recomputation of H1 to H3, written after the scoring run. Imports no program code; reads the archived
answers from git. Writes recompute.json. H1 and H2 are deterministic; the two p-values use other seeds than the scorer's."""
import csv, io, json, re, subprocess, unicodedata, collections
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent; REPO=str(HERE.parents[3]); C129,C128,C044,C121='add3dac2','b92f1fec','01058b6b','f7970461'
def blob(c,p): return subprocess.run(['git','-C',REPO,'show',f'{c}:{p}'],capture_output=True,check=True).stdout.decode('utf-8-sig')
def table(c,p): return list(csv.DictReader(io.StringIO(blob(c,p))))
def lines(c,p): return [json.loads(x) for x in blob(c,p).split('\n') if x.strip()]
SVC={'INS':'ins_car_insurance','HOT':'hot_hotel_chains','GRO':'gro_grocery_chains','QSR':'qsr_fast_food_chains','APR':'apr_clothing_department_stores','PHA':'pha_pharmacies','CVF':'cvf_convenience_fuel','FAS':'fas_fashion_luxury'}
PRODUCT=['v0.19','v0.20','v0.21','v0.22','v0.23']
def strip(t):
    t=re.sub(r"\[([^\]]*)\]\([^()\s]*(?:\([^()\s]*\)[^()\s]*)*(?:\s+[\"'][^\"']*[\"'])?\)",r'\1',t)
    return re.sub(r'https?://\S+',' ',t)
# folding: every dash, space and apostrophe made plain, accents dropped, zero-width removed
def plain(s):
    out=[]
    for ch in unicodedata.normalize('NFKD',s):
        cat=unicodedata.category(ch)
        if cat=='Pd' or ch=='\u2212': ch='-'
        elif cat=='Zs': ch=' '
        elif ch in '\u2018\u2019\u201b\u02bc\u2032`\u00b4': ch="'"
        elif cat in('Mn','Cf'): continue
        out.append(ch)
    return ''.join(out).lower()
def rx1(name):
    w=re.findall('[a-z0-9]+',plain(name)); s=''
    for x in w[:-1]: s+=x+(r"[ \-'.*_/]*" if len(x)<3 else r"(?:[ \-'*_/]|\.(?! ))*")
    return re.compile(r'(?<![a-z0-9])'+s+w[-1]+r"(?:'?s)?(?![a-z0-9])")
def rx2(form): return re.compile(r'(?<![a-z0-9])'+r'[\s\-]+'.join(re.escape(x) for x in re.split(r'[\s\-]+',plain(form)))+r"(?:'?s)?(?![a-z0-9])")
def load():
    names,tier,extra={}, {}, {}
    for r in table(C121,'osf/v19/panel_registry_v0_19.csv'): names['v0.19',r['brand']]=r['brand']; tier['v0.19',r['brand']]=r['cell'][0]
    for v in ('20','21','22'):
        for cell,d in json.loads(blob(C121,f'prereg/v0_{v}_registry.json'))['cells'].items():
            for b in d['brands']:
                names['v0.'+v,b['name']]=b['name']; tier['v0.'+v,b['name']]=cell; extra['v0.'+v,b['name']]=b
    for b in json.loads(blob(C121,'osf/methodology/v1_10/registries/v0_23_registry_v1_10.json'))['brands']: names['v0.23',b['id']]=b['brand']; extra['v0.23',b['id']]=b
    forms=collections.defaultdict(list); forms3=collections.defaultdict(list)
    for r in csv.DictReader(open(HERE.parent/'prereg/forms_v1_36.csv',encoding='utf-8')):
        k=('v0.'+r['substrate'][1:],r['brand'])
        (forms if r['class']=='2' else forms3)[k].append(rx2(r['form']))
    texts={}; meta={}
    for r in lines(C129,'osf/methodology/v1_29/data/v129_raw_SQ.jsonl'):
        if r['status']=='ok' and r['arm'] in('P0','P1'): texts[r['call_id']]=r['text']; meta[r['call_id']]=r
    pub=collections.defaultdict(set)
    for r in table(C129,'osf/methodology/v1_29/data/coded_SQ/v112_mentions.csv'):
        if r['probe_id'][:2] in('P0','P1') and r['mentioned']=='1': pub[r['call_id']].add(r['brand'])
    A=[]
    added=0
    for cid,t in texts.items():
        r=meta[cid]; f=plain(strip(t)); s=set(pub[cid]); s3=set()
        for (c,u),n in names.items():
            if c!=r['substrate']: continue
            if u not in s and (rx1c(n).search(f) or any(p.search(f) for p in forms[c,n])): s.add(u); added+=1
            if u not in s and any(p.search(f) for p in forms3[c,n]): s3.add(u)
        A.append(dict(cat=r['substrate'],half='A' if r['arm']=='P0' else 'B',model=r['model_requested'].split('-')[0],probe=r['probe_id'],w=r['w'],wh=r['half'],run=r['run'],named=s,pub=pub[cid],loose=s|s3,text=t,prompt=r['prompt'],otok=r['output_tokens']))
    svc={}
    for c,f in SVC.items():
        for r in table(C044,f'osf/v44/registries/{f}.csv'):
            fl=re.I if r['match_rule'].strip()=='ci' else 0
            nz=lambda x: unicodedata.normalize('NFC',x).translate(str.maketrans({'\u2018':"'",'\u2019':"'",'\u02bc':"'",'\u2010':'-','\u2011':'-','\u2012':'-','\u00a0':' ','\u202f':' '}))
            svc.setdefault(c,[]).append((r['unit_id'],[re.compile(r'(?<![^\W_])'+re.escape(nz(a.strip()))+r'(?![^\W_])',fl) for a in r['aliases'].split('|') if a.strip()]))
            names[c,r['unit_id']]=r['brand']; extra[c,r['unit_id']]=r
    last={}
    for r in lines(C128,'osf/methodology/v1_28/data/v128_raw.jsonl'):
        if r['role']=='CEP' and r['status']=='ok' and r['text'].strip(): last[r['call_id']]=r
    for r in last.values():
        t=nz(strip(r['text'])); s={u for u,ps in svc[r['substrate']] if any(p.search(t) for p in ps)}
        A.append(dict(cat=r['substrate'],half=r['half'],model=r['model_requested'].split('-')[0],probe=r['probe_id'],w=r['w'],wh=r['half'],run=r['run'],named=s,pub=s,loose=s,text=r['text'],prompt=r['prompt'],otok=r['output_tokens']))
    print('answers',len(A),'added namings',added,'total',sum(len(a['named']) for a in A))
    return A,names,tier,extra
_c={}
def rx1c(n):
    if n not in _c: _c[n]=rx1(n)
    return _c[n]
# ---------- statistics, own formulation
def ranks(v):
    v=np.round(v,10); u,i,n=np.unique(v,return_inverse=True,return_counts=True); c=np.cumsum(n); return (c-(n-1)/2)[i]
class Cat:
    """one category: boolean cube and labels"""
    def __init__(s,ans,key='named',floor=.10):
        s.br_all=sorted({b for a in ans for b in a[key]}); s.Y=np.array([[b in a[key] for b in s.br_all] for a in ans],float)
        for k in('half','model','probe','run','w','wh'): setattr(s,k,np.array([a[k] for a in ans]))
        s.half_o=s.half
        r=s.Y.mean(0); rA=s.Y[s.half=='A'].mean(0); rB=s.Y[s.half=='B'].mean(0); e=1e-9
        s.h1=np.flatnonzero(r>=floor-e); s.h2=np.flatnonzero((rA>=floor-e)&(rB>=floor-e))
def expect(Y,strata):
    E=0
    for g in np.unique(strata):
        S=Y[strata==g]; E=E+np.outer(S.sum(0),S.sum(0))/len(S)
    return E
def oe(Y,strata):
    O=Y.T@Y; E=expect(Y,strata); t=np.triu_indices(len(O),1); return O,E*(O[t].sum()/E[t].sum())
def r2(Y,strata):
    O,E=oe(Y,strata); n=np.diag(O); o=~np.eye(len(n),dtype=bool); x=(O/n[:,None])[o]; y=(E/n[:,None])[o]
    return 1-((x-y)**2).sum()/((x-x.mean())**2).sum()
def center(L):
    """additive brand effects removed, closed form for a full symmetric table without diagonal"""
    k=len(L); L=L.copy(); np.fill_diagonal(L,0); rs=L.sum(1); T=rs.sum()/2; m=T/(k*(k-1)/2)
    a=(rs-(k-1)*m)/(k-2); R=L-m-a[:,None]-a[None,:]; np.fill_diagonal(R,0); return R
def lp(O,E): L=np.log((O+.5)/(E+.5)); np.fill_diagonal(L,0); return L
def pull(Y,strata): return center(lp(*oe(Y,strata)))
def rho(As,Bs):
    X=[];Z=[]
    for a,b in zip(As,Bs):
        t=np.triu_indices(len(a),1); x=ranks(a[t]); z=ranks(b[t]); X.append((x-x.mean())/len(x)); Z.append((z-z.mean())/len(z))
    X=np.concatenate(X);Z=np.concatenate(Z); return X@Z/np.sqrt((X@X)*(Z@Z))
sb=lambda r:2*r/(1+r)
def perm(As,Bs,n,seed):
    g=np.random.default_rng(seed); r=rho(As,Bs); h=0
    for _ in range(n):
        P=[]
        for b in Bs: o=g.permutation(len(b)); P.append(b[o][:,o])
        h+=rho(As,P)>=r-1e-12
    return (h+1)/(n+1)
def tierstat(boxes,ts):
    num=den=0
    for L,t in zip(boxes,ts):
        q=np.triu_indices(len(L),1); s=(t[:,None]==t[None,:])[q]; v=L[q]; a=s.sum();b=(~s).sum()
        if a and b: w=a*b/(a+b); num+=w*(v[s].mean()-v[~s].mean()); den+=w
    return num/den
if __name__=='__main__':
    A,names,tier,extra=load(); out={'answers':len(A),'namings':sum(len(a['named']) for a in A)}
    cats=list(dict.fromkeys(a['cat'] for a in A)); D={c:Cat([a for a in A if a['cat']==c]) for c in cats}
    h={c:r2(d.Y[:,d.h1],d.model) for c,d in D.items()}
    out['H1']={'median_r2':float(np.median(list(h.values()))),'brands':sum(len(d.h1) for d in D.values())}; print('H1',np.median(list(h.values())),{c:round(v,4) for c,v in h.items()},sum(len(d.h1) for d in D.values()))
    M={x:[pull(d.Y[d.half==x][:,d.h2],d.model[d.half==x]) for d in D.values()] for x in 'AB'}
    r=rho(M['A'],M['B']); p2=perm(M['A'],M['B'],10000,999); out['H2']={'rho':float(r),'rel':float(sb(r)),'p':p2}; print('H2 rho',r,'rel',sb(r),'p',p2,'brands',sum(len(d.h2) for d in D.values()),'pairs',sum(len(d.h2)*(len(d.h2)-1)//2 for d in D.values()))
    R={k:[pull(d.Y[d.run==k][:,d.h2],d.model[d.run==k]) for d in D.values()] for k in(1,2,3)}
    q=np.mean([rho(R[1],R[2]),rho(R[1],R[3]),rho(R[2],R[3])]); print('same questions rel',3*q/(1+2*q))
    bx=[];ts=[]
    for c in('v0.19','v0.20','v0.21','v0.22'):
        d=D[c]; bx.append(lp(*oe(d.Y[:,d.h1],d.model))); ts.append(np.array([tier[c,d.br_all[i]] for i in d.h1]))
    o=tierstat(bx,ts); g=np.random.default_rng(5); p=(1+sum(tierstat(bx,[g.permutation(t) for t in ts])>=o-1e-12 for _ in range(10000)))/10001
    out['H3']={'ratio':float(np.exp(o)),'p':p}; print('H3 ratio',np.exp(o),'p',p)
    ref=json.load(open(HERE.parent/'outputs/v137_results.json')); out['max_difference_from_scorer']=max(abs(out['H1']['median_r2']-ref['H1_size']['median_r2']),abs(out['H2']['rel']-ref['H2_clubs']['rel']),abs(out['H3']['ratio']-ref['H3_tier']['ratio']))
    json.dump(out,open(HERE/'recompute.json','w'),indent=1); print(out)
