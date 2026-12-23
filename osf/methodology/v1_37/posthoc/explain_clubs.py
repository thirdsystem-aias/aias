"""Post hoc attempts to explain the clubs away. Nothing here is registered."""
import json, itertools, collections
import numpy as np
from recompute import *
A,names,tier,extra=load()
cats=list(dict.fromkeys(a['cat'] for a in A)); out={}
TYPE={'v0.19':[['Audio-Technica','Beyerdynamic','Sennheiser'],['Audeze','ZMF Headphones','Dan Clark Audio','Meze','HiFiMan','Focal','Grado']],
'v0.22':[['Ford','Honda','Toyota','Hyundai'],['BMW','Mercedes-Benz']],
'v0.20':[['CeraVe','Cetaphil','Eucerin','La Roche-Posay'],["Paula's Choice",'SkinCeuticals','The Ordinary']],
'v0.21':[["L'Oréal Paris",'Maybelline','NYX Professional Makeup','e.l.f. Cosmetics'],['Charlotte Tilbury','Fenty Beauty','MAC Cosmetics','NARS','Rare Beauty']],
'v0.23':[['Hennessy','Rémy Martin'],["Hendrick's",'Monkey 47'],['Lagavulin','Woodford Reserve','The Balvenie','Nikka','Redbreast'],['Clase Azul','Fortaleza','Del Maguey'],['Grey Goose']],
'INS':[['State Farm','Progressive','GEICO','Allstate','USAA','Travelers','Nationwide'],['Auto-Owners Insurance','Erie Insurance','Amica']],
'HOT':[['Choice Hotels','Wyndham','Best Western'],['Hilton','Marriott','Hyatt','IHG'],['Four Seasons']],
'GRO':[['Kroger','Albertsons','Publix','H-E-B','Hy-Vee','Wegmans'],['Aldi'],['Sprouts Farmers Market']],
'QSR':[['Starbucks',"Dunkin'"],["McDonald's","Wendy's",'Burger King','In-N-Out Burger'],['Chick-fil-A','Popeyes'],['Chipotle','Subway','Panda Express','Panera Bread'],['Taco Bell']],
'APR':[["Macy's",'Nordstrom','Saks Fifth Avenue',"Dillard's",'JCPenney',"Kohl's"],['Gap','Lululemon','American Eagle','Urban Outfitters','Abercrombie & Fitch'],['T.J. Maxx']],
'PHA':[['Express Scripts','Optum Rx'],['CVS Pharmacy','Walgreens','Rite Aid'],['Walmart Pharmacy','Kroger Pharmacy','Publix Pharmacy','Albertsons Pharmacy','Costco Pharmacy']],
'CVF':[["Love's",'Pilot Flying J'],['7-Eleven','Circle K'],["Casey's",'QuikTrip','Wawa','Kwik Trip','Maverik','Sheetz','RaceTrac']],
'FAS':[['Cartier','Tiffany & Co.'],['Hermès','Louis Vuitton','Gucci','Prada','Saint Laurent'],['Ralph Lauren','The Row']]}
OWNER=[{'CeraVe','La Roche-Posay','SkinCeuticals'},{"L'Oréal Paris",'Maybelline','NYX Professional Makeup'},{"Hendrick's",'The Balvenie'},{'Gucci','Saint Laurent'},{'Louis Vuitton','Tiffany & Co.'},{'Burger King','Popeyes'}]
def build(answers,key='named',floor=.1,drop=()):
    D={}
    for c in cats:
        a=[x for x in answers if x['cat']==c]
        if a:
            d=Cat(a,key,floor); d.h2=np.array([i for i in d.h2 if names[c,d.br_all[i]] not in drop],int)
            if len(d.h2)>=5: D[c]=d
    return D
def maps(D,strata=lambda d:d.model,sel=None):
    R={}
    for x in 'AB':
        R[x]=[]
        for d in D.values():
            m=(d.half==x) if sel is None else sel(d,x)
            R[x].append(pull(d.Y[m][:,d.h2],strata(d)[m]))
    return R['A'],R['B']
def report(tag,a,b,n=1000):
    r=rho(a,b); o=dict(rel=float(sb(r)),rho=float(r),p=float(perm(a,b,n,7))); out[tag]=o; print(tag,o,flush=True); return o
D=build(A); MA,MB=maps(D); report('0 registered',MA,MB)
nm={c:[names[c,d.br_all[i]] for i in d.h2] for c,d in D.items()}
for c in cats:
    k={n:i for i,g in enumerate(TYPE[c]) for n in g}; assert set(nm[c])==set(k),(c,set(nm[c])^set(k)); D[c].type=np.array([k[n] for n in nm[c]])
print('per category rho',{c:round(float(rho([a],[b])),2) for c,a,b in zip(D,MA,MB)}); out['per_category_rho']={c:float(rho([a],[b])) for c,a,b in zip(D,MA,MB)}
# 1 situation: same-run company against cross-run company, same model and question
def within(D,x):
    R=[]
    for d in D.values():
        m=d.half==x; Y=d.Y[m][:,d.h2]; key=np.char.add(d.model[m],d.probe[m]); O=E=0
        for g in np.unique(key):
            S=Y[key==g]; o=S.T@S; O=O+o; E=E+(np.outer(S.sum(0),S.sum(0))-o)/(len(S)-1)
        R.append(center(lp(O,E)))
    return R
report('1a company left once question and model are fixed',within(D,'A'),within(D,'B'))
# 1b simulate: every brand named independently at its own rate for that model and question
g=np.random.default_rng(1)
def simulate(rate):
    v=[]
    for _ in range(60):
        R={'A':[],'B':[]}
        for x in 'AB':
            for d in D.values():
                m=d.half==x; Y=d.Y[m][:,d.h2]; key=rate(d)[m]; P=np.zeros_like(Y)
                for q in np.unique(key): P[key==q]=Y[key==q].mean(0)
                R[x].append(pull((g.random(P.shape)<P).astype(float),d.model[m]))
        v.append(sb(rho(R['A'],R['B'])))
    return [float(z) for z in np.percentile(v,[2.5,50,97.5])]
for t,f in {'1b independent naming, rate by model x question':lambda d:np.char.add(d.model,d.probe),'1c independent naming, rate by model only':lambda d:d.model,'1d independent naming, rate by model x cue type':lambda d:np.char.add(d.model,d.w)}.items():
    out[t]=simulate(f); print(t,out[t],flush=True)
# 1e rates conditional on model x cue type in the expectation itself
report('1e expectation by model x cue type',*maps(D,lambda d:np.char.add(d.model,d.w)))
# 1f cue types: set A on some cue types against set B on the other cue types
W=sorted({a['w'] for a in A}); same=[];diff=[]
for S in itertools.combinations(W,3):
    s=np.array(S); a,_=maps(D,sel=lambda d,x:(d.half=='A')&np.isin(d.w,s)); b1,b2=maps(D,sel=lambda d,x:(d.half=='B')&(np.isin(d.w,s) if x=='A' else ~np.isin(d.w,s)))
    same.append(rho(a,b1)); diff.append(rho(a,b2))
out['1f']={'rho 3 cue types A vs same 3 in B':float(np.mean(same)),'vs other 4 in B':float(np.mean(diff))}; print('1f',out['1f'],flush=True)
# 2 list length: margins held (answer totals and brand totals per model), curveball-free: IPF Bernoulli
def ipf(Y,strata):
    E=0
    for q in np.unique(strata):
        S=Y[strata==q]; r=S.sum(1); c=S.sum(0); k=S.shape[1]; keepc=(c>0); a=np.zeros(len(S)); b=np.where(keepc,0.,-30.)
        for _ in range(200):
            P=1/(1+np.exp(-(a[:,None]+b))); a=np.clip(a+(r-P.sum(1))/np.maximum((P*(1-P)).sum(1),.05)*.7,-12,12)
            P=1/(1+np.exp(-(a[:,None]+b))); b=np.where(keepc,np.clip(b+(c-P.sum(0))/np.maximum((P*(1-P)).sum(0),.05)*.7,-12,12),-30)
        P=1/(1+np.exp(-(a[:,None]+b))); E=E+P.T@P
    return E
R={x:[center(lp((Y:=d.Y[d.half==x][:,d.h2]).T@Y,ipf(Y,d.model[d.half==x]))) for d in D.values()] for x in 'AB'}
report('2a expectation holds each answer\'s list length',R['A'],R['B']); LL=R
# 2b shorter and longer answers apart (word count, median within model and set)
for c,d in D.items():
    d.words=np.array([len(a['text'].split()) for a in A if a['cat']==c]); d.short=np.zeros(len(d.words),bool)
    for m in np.unique(d.model):
        for x in 'AB': q=(d.model==m)&(d.half==x); d.short[q]=d.words[q]<=np.median(d.words[q])
report('2b short answers only',*maps(D,sel=lambda d,x:(d.half==x)&d.short)); report('2c long answers only',*maps(D,sel=lambda d,x:(d.half==x)&~d.short))
# 3 owner, tier, product type
def mask_rel(tag,bad):
    X=[];Z=[]
    for (c,d),a,b in zip(D.items(),MA,MB):
        t=np.triu_indices(len(a),1); k=~bad(c,d)[t]; x=ranks(a[t][k]); z=ranks(b[t][k]); X.append((x-x.mean())/len(x)); Z.append((z-z.mean())/len(z))
    X=np.concatenate(X);Z=np.concatenate(Z); r=float(X@Z/np.sqrt((X@X)*(Z@Z))); out[tag]=dict(rel=float(sb(r)),rho=r,pairs=len(X)); print(tag,out[tag],flush=True)
def owned(c,d):
    n=nm[c]; return np.array([[any(p in o and q in o for o in OWNER) for q in n] for p in n])
ty=lambda c,d:d.type[:,None]==d.type[None,:]
mask_rel('3a without same-owner pairs',owned)
mask_rel('3b pairs of different product type only',ty); mask_rel('3c pairs of one product type only',lambda c,d:~ty(c,d))
def resid(Ls,T):
    R=[]
    for (c,d),L in zip(D.items(),Ls):
        t=np.triu_indices(len(L),1); s=T(c,d)[t].astype(float); v=L[t].copy()
        if s.std()>0: v-=np.polyval(np.polyfit(s,v,1),s)
        Z=np.zeros_like(L); Z[t]=v; R.append(Z+Z.T)
    return R
report('3d same-type effect removed',resid(MA,ty),resid(MB,ty))
# 3e full type x type block means removed: what is left is particular brands
def block(Ls):
    R=[]
    for d,L in zip(D.values(),Ls):
        Z=L.copy(); u=np.unique(d.type); o=~np.eye(len(L),dtype=bool)
        for i in u:
            for j in u:
                q=np.outer(d.type==i,d.type==j)&o
                if q.any(): Z[q]-=L[q].mean()
        R.append(Z*o)
    return R
report('3e type by type block means removed',block(MA),block(MB))
raw={x:[lp(*oe(d.Y[d.half==x][:,d.h2],d.model[d.half==x])) for d in D.values()] for x in 'AB'}
def typeratio():
    ts=[d.type for d in D.values()]; o={x:float(np.exp(tierstat(raw[x],ts))) for x in 'AB'}; allm=[lp(*oe(d.Y[:,d.h2],d.model)) for d in D.values()]; s=tierstat(allm,ts); g=np.random.default_rng(3)
    p=(1+sum(tierstat(allm,[g.permutation(t) for t in ts])>=s for _ in range(2000)))/2001; return dict(ratio=float(np.exp(s)),p=p,**o)
out['3f same product type over different type']=typeratio(); print('3f',out['3f same product type over different type'],flush=True)
T4=['v0.19','v0.20','v0.21','v0.22']
def tres(Ls): return resid(Ls,lambda c,d:np.array([[tier.get((c,d.br_all[i]))==tier.get((c,d.br_all[j])) and c in T4 for j in d.h2] for i in d.h2]))
report('3g price tier removed (4 categories have one)',tres(MA),tres(MB))
# 4 name forms
report('4a loose coding, ambiguous short names added',*maps(build(A,'loose')))
bad=('MAC Cosmetics',"L'Oréal Paris",'e.l.f. Cosmetics','NYX Professional Makeup','Milani Cosmetics','ZMF Headphones','Giorgio Armani Beauty','Mercedes-Benz')
report('4b brands with missed short names dropped',*maps(build(A,drop=bad)))
# 5 one model, one category, a few pairs
for m in('claude','gpt','gemini'): report(f'5a without {m}',*maps(build([a for a in A if a['model']!=m])))
X={}
for m in('claude','gpt','gemini'):
    for x in 'AB': X[m,x]=[pull(d.Y[q][:,d.h2],d.model[q]) for d in D.values() for q in[(d.model==m)&(d.half==x)]]
cr=[float(rho(X[m,'A'],X[n,'B'])) for m in('claude','gpt','gemini') for n in('claude','gpt','gemini') if m!=n]; sm=[float(rho(X[m,'A'],X[m,'B'])) for m in('claude','gpt','gemini')]
sq=[float(rho(X[m,x],X[n,x])) for x in 'AB' for m,n in itertools.combinations(('claude','gpt','gemini'),2)]
out['5b']=dict(other_model_other_questions=np.mean(cr),same_model_other_questions=np.mean(sm),other_model_same_questions=np.mean(sq)); print('5b rho',out['5b'],flush=True)
contrib=[]
for (c,d),a,b in zip(D.items(),MA,MB):
    t=np.triu_indices(len(a),1); x=ranks(a[t]);z=ranks(b[t]);x=(x-x.mean())/len(x);z=(z-z.mean())/len(z)
    contrib+=[(float(u*v),c,nm[c][i],nm[c][j]) for u,v,i,j in zip(x,z,*t)]
contrib.sort(reverse=True); print('top pairs',contrib[:12])
for k in(10,30,58):
    drop={x[1:] for x in contrib[:k]}
    def bd(c,d): n=nm[c]; return np.array([[(c,p,q) in drop or (c,q,p) in drop for q in n] for p in n])
    mask_rel(f'5c the {k} strongest pairs removed (harsh)',bd)
# 6 recited lists and order
seen=set(); keep=[]
for a in A:
    k=(a['cat'],a['half'],a['model'],frozenset(a['named']))
    if k not in seen: seen.add(k); keep.append(a)
report(f'6a repeated identical lists counted once ({len(keep)} of {len(A)})',*maps(build(keep)))
one=[a for a in A if a['run']==1]; report('6b one answer per model and question',*maps(build(one)))
# 7 thin pairs
def thin(c,d):
    e=np.minimum(*[oe(d.Y[d.half==x][:,d.h2],d.model[d.half==x])[1] for x in 'AB']); return e<5
mask_rel('7 pairs expected together at least 5 times in each set',thin)
# 8 interval by leaving out one situation (jackknife), and random re-splits
base=sb(rho(MA,MB)); th=[]
qs={x:{c:list(np.unique(d.probe[d.half==x])) for c,d in D.items()} for x in 'AB'}
for ci,(c,d) in enumerate(D.items()):
    for x in 'AB':
        for q in qs[x][c]:
            m=(d.half==x)&(d.probe!=q); N={'A':list(MA),'B':list(MB)}; N[x][ci]=pull(d.Y[m][:,d.h2],d.model[m]); th.append((len(qs[x][c]),(c,x),sb(rho(N['A'],N['B']))))
var=0
for k in {t[1] for t in th}:
    v=np.array([t[2] for t in th if t[1]==k]); n=len(v); var+=(n-1)/n*((v-v.mean())**2).sum()
se=float(np.sqrt(var)); out['8 jackknife']=dict(rel=float(base),se=se,lo=float(base-1.96*se),hi=float(base+1.96*se)); print('8',out['8 jackknife'],flush=True)
lo=[]
for ci in range(len(D)): lo.append(sb(rho([a for i,a in enumerate(MA) if i!=ci],[b for i,b in enumerate(MB) if i!=ci])))
v=np.array(lo);n=len(v);sc=float(np.sqrt((n-1)/n*((v-v.mean())**2).sum())); out['8b jackknife over categories']=dict(se=sc,lo=float(base-2.18*sc),hi=float(base+2.18*sc)); print('8b',out['8b jackknife over categories'])
g=np.random.default_rng(11); v=[]
for _ in range(300):
    pick={c:set(g.permutation(np.unique(d.probe))[:len(np.unique(d.probe))//2]) for c,d in D.items()}
    for c,d in D.items(): d.pk=np.isin(d.probe,list(pick[c]))
    a,b=maps(D,sel=lambda d,x:d.pk if x=='A' else ~d.pk); v.append(sb(rho(a,b)))
out['8c random halves of all situations']=[float(z) for z in np.percentile(v,[2.5,50,97.5])]+[float(np.mean(np.array(v)>=.5))]; print('8c',out['8c random halves of all situations'])
json.dump(out,open(HERE/'explain_clubs.json','w'),indent=1,ensure_ascii=False,default=float)
