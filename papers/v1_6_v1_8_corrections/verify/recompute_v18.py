import csv,json,numpy as np
from scipy import stats
import sys; T=sys.argv[1].rstrip("/")+"/"  # folder holding the inputs listed in the draft (Sources)
R=list(csv.DictReader(open(T+"v1_8_instrument_table.csv")))
print(len(R),list(R[0].keys()))
M=F=6
U=[]
for r in R:
    k=np.array(json.loads(r["k_per_model"]),float); pi=k.sum()/36
    if 0<pi<1:
        phi=((k-F*pi)**2).sum()/(F*pi*(1-pi))/(M-1)
        U.append(dict(r=r,k=k,pi=pi,phi=phi,low=k.mean()<1))
print("defined",len(U),"low",sum(u["low"] for u in U))
phi=np.array([u["phi"] for u in U]); pi=np.array([u["pi"] for u in U]); low=np.array([u["low"] for u in U])
print("max|phi-table|",max(abs(u["phi"]-float(u["r"]["phi"])) for u in U))
sp=lambda a,b: stats.spearmanr(a,b).statistic
# ties: round floats
phr=np.round(phi,10); pir=np.round(pi,10)
print("84 raw",sp(phi,pi),"tie-resolved",sp(phr,pir)); print("29",sp(phi[low],pi[low]),sp(phr[low],pir[low])); print("55",sp(phr[~low],pir[~low]))
print("distinct phi raw/rounded",len(set(phi)),len(set(phr)))
def pooled(p,m,center):
    A=[];B=[]
    for idx in (np.ones(len(p),bool),np.ones(len(p),bool),low):
        a=stats.rankdata(p[idx]);b=stats.rankdata(m[idx])
        if center: a=a-a.mean(); b=b-b.mean()
        A.append(a);B.append(b)
    return np.corrcoef(np.concatenate(A),np.concatenate(B))[0,1]
print("pooled uncentered",pooled(phi,pi,False),"centered",pooled(phi,pi,True),"centered rounded",pooled(phr,pir,True))
# J
Jd=np.array([u["r"]["J_defined"]=="True" for u in U]); J=np.array([float(u["r"]["J"]) if u["r"]["J_defined"]=="True" else np.nan for u in U])
print("J n",Jd.sum(),"rho(J,mu)",sp(np.round(J[Jd],10),pir[Jd]),"rho(phi,J)",sp(phr[Jd],np.round(J[Jd],10)))
# CV
cvd=~low; cv=np.array([u["k"].std()/u["k"].mean() for u in U])
print("rho cv,mu 55",sp(np.round(cv[cvd],10),pir[cvd]))
# corrected CV defined?
print("cpc_corr col sample", [ (u["r"].get("cpc_corr"),u["r"].get("cpc_corr_defined")) for u in U[:3]])
print("v0.22 brands",[r["brand"] for r in R if r["substrate"]=="v0.22"])
print("any samsung/harman",[ (r["substrate"],r["brand"]) for r in R if any(x in r["brand"].lower() for x in ("samsung","harman","akg"))])
def pooledz(p,m):
    A=[];B=[]
    for idx in (np.ones(len(p),bool),np.ones(len(p),bool),low):
        a=stats.rankdata(p[idx]);b=stats.rankdata(m[idx]); A.append((a-a.mean())/a.std()); B.append((b-b.mean())/b.std())
    return stats.pearsonr(np.concatenate(A),np.concatenate(B))[0]
print("pooled z-centered raw",pooledz(phi,pi),"rounded",pooledz(phr,pir))
