"""Counts for named examples, single-question influence, share of size (post hoc)."""
import json
import numpy as np
from recompute import *
A,names,tier,extra=load()
cats=list(dict.fromkeys(a['cat'] for a in A)); D={c:Cat([a for a in A if a['cat']==c]) for c in cats}
P=[('HOT','Wyndham','Best Western'),('HOT','Wyndham','Four Seasons'),('HOT','Choice Hotels','Best Western'),('CVF',"Love's",'Pilot Flying J'),('CVF','7-Eleven','Circle K'),('FAS','Cartier','Tiffany & Co.'),('v0.23','Grey Goose',"Hendrick's"),('v0.23','Hennessy','Clase Azul'),('v0.23','Clase Azul','Nikka'),('APR','Gap','American Eagle'),('APR','Saks Fifth Avenue',"Dillard's"),('APR','American Eagle',"Dillard's"),('APR','Urban Outfitters','Abercrombie & Fitch'),('QSR','Starbucks',"Dunkin'"),('QSR','Chipotle','Subway'),('QSR','Subway','Panda Express'),('PHA','Express Scripts','Optum Rx'),('v0.20',"Paula's Choice",'SkinCeuticals'),('v0.20',"Paula's Choice",'Eucerin'),('v0.19','ZMF Headphones','Dan Clark Audio'),('v0.19','ZMF Headphones','Audio-Technica'),('v0.22','Honda','Toyota'),('INS','Auto-Owners Insurance','Erie Insurance')]
ex=[]
for c,p,q in P:
    d=D[c]; ix=lambda n:[i for i in d.h2 if names[c,d.br_all[i]]==n][0]; i,j=ix(p),ix(q); row=dict(cat=c,a=p,b=q)
    for x in('all','A','B'):
        m=np.ones(len(d.Y),bool) if x=='all' else d.half==x; S=d.Y[m][:,d.h2 if x!='all' else d.h1]; k=[d.br_all[t] for t in (d.h2 if x!='all' else d.h1)]
        O,E=oe(S,d.model[m]); u,v=k.index(d.br_all[i]),k.index(d.br_all[j]); both=(S[:,u]*S[:,v])>0
        row[x]=dict(n=int(m.sum()),na=int(S[:,u].sum()),nb=int(S[:,v].sum()),both=int(both.sum()),expected=round(float(E[u,v]),2),questions=len(set(d.probe[m][both])),models=len(set(d.model[m][both])))
    ex.append(row); print(c,p,'+',q,'|',row['all'],'| A',row['A']['both'],row['A']['expected'],'B',row['B']['both'],row['B']['expected'])
M={x:[pull(d.Y[d.half==x][:,d.h2],d.model[d.half==x]) for d in D.values()] for x in 'AB'}
inf=[]
for ci,(c,d) in enumerate(D.items()):
    for q in np.unique(d.probe):
        x='A' if d.half[d.probe==q][0]=='A' else 'B'; m=(d.half==x)&(d.probe!=q); N={k:list(v) for k,v in M.items()}; N[x][ci]=pull(d.Y[m][:,d.h2],d.model[m]); inf.append((float(sb(rho(N['A'],N['B']))),c,q))
inf.sort(); print('one question left out: lowest',inf[:4],'highest',inf[-2:],'below .5:',sum(v[0]<.5 for v in inf),'of',len(inf))
# how far pairs depart from size: share of pairs within 25% and beyond 1.5x either way, whole set
f=[]
for c,d in D.items():
    O,E=oe(d.Y[:,d.h1],d.model); t=np.triu_indices(len(O),1); f.append(np.abs(np.log((O[t]+.5)/(E[t]+.5))))
f=np.concatenate(f); s=dict(pairs=len(f),within25=float((f<=np.log(1.25)).mean()),beyond150=float((f>=np.log(1.5)).mean()),beyond2=float((f>=np.log(2)).mean())); print(s)
# same sign in both sets
sg=[];hi=0
for c,d in D.items():
    L=[lp(*oe(d.Y[d.half==x][:,d.h2],d.model[d.half==x])) for x in 'AB']; t=np.triu_indices(len(L[0]),1); a,b=L[0][t],L[1][t]; sg+=list(zip(a,b))
sg=np.array(sg); u=sg[:,0]; w=sg[:,1]
q=dict(same_sign=float((u*w>0).mean()),up150_A=int((u>=np.log(1.5)).sum()),up150_both=int(((u>=np.log(1.5))&(w>=np.log(1.5))).sum()),up150_A_above1_B=int(((u>=np.log(1.5))&(w>0)).sum()),dn150_A=int((u<=-np.log(1.5)).sum()),dn150_both=int(((u<=-np.log(1.5))&(w<=-np.log(1.5))).sum())); print(q)
json.dump(dict(examples=ex,influence_low=inf[:4],influence_below_half=sum(v[0]<.5 for v in inf),spread=s,signs=q),open(HERE/'examples.json','w'),indent=1,ensure_ascii=False)
