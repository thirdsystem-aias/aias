#!/usr/bin/env python3
"""calibrate_z.py -- which line keeps the true first brand in the first group 95% of the time, and how small does the group get?
Same made-up lists as simulate_places.py (one run). Two z rules: plain one-sided 5% (1.645) and Bonferroni. Styles 0.03, 0.056, 0.125 in the world, 0.056 in the formula."""
import sys; sys.argv=[sys.argv[0]]
import numpy as np, pandas as pd
import simulate_places as S, groups_v0_80 as G
C=S.cubes(); rows=[]
F=0.056
def group(y,w,z,k):
    p=G.rates(y); q=y.mean(axis=2); l=int(np.argmax(p)); n=y.shape[1]
    v=lambda x: np.clip(x,0,1)*(1-np.clip(x,0,1))
    d=q[l][None]-q; s=d.var(axis=1,ddof=1)/n+F*(v(p[l])+v(p))/k
    zz=G.NormalDist().inv_cdf(1-0.05/max(1,(p>=.1).sum()-1)) if z=='bonf' else z
    g=set(np.flatnonzero((p[l]-p<=zz*np.sqrt(s)+1e-12)&(p>=.1)))|{l}
    p2=np.sort(p)
    lead= l if len(g)==1 and p2[-1]-p2[-2]>=.1-1e-9 else None
    return g,lead
for world in (0.03,0.056,0.125):
  for n,k in ((36,3),(36,4),(48,4),(72,4),(72,6)):
    for z in (1.645,2.0,'bonf'):
      R=[]
      for c,(nm,a) in C.items():
        t=a.mean(axis=(1,2,3)); T=set(np.flatnonzero(t>=t.max()-1e-9)); r=[]
        for _ in range(150):
            y,w=S.one(a,n,1,k,world,t); g,l=group(y,w,z,k)
            r.append((bool(T&g),len(g),l is not None,l is not None and l not in T))
        R.append(np.mean(r,axis=0))
      R=np.array(R)
      rows.append(dict(world=world,q=n,authors=k,z=z,covered=R[:,0].mean().round(3),worst=R[:,0].min().round(3),size=R[:,1].mean().round(2),clear=R[:,2].mean().round(3),wrong=R[:,3].mean().round(4),wrong_share_of_clear=round(R[:,3].sum()/max(R[:,2].sum(),1e-9),3)))
t=pd.DataFrame(rows); t.to_csv('calibrate_z.csv',index=False); print(t.to_string(index=False))
