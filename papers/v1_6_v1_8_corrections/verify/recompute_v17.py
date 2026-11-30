import csv,json,numpy as np
from scipy import stats
import sys; T=sys.argv[1].rstrip("/")+"/"  # folder holding the inputs listed in the draft (Sources)
R=list(csv.DictReader(open(T+"v1_7_cpc.csv")))
inm=[r for r in R if r["in_market"]=="True"]
df=[r for r in inm if r["cpc_status"]=="defined"]; na=[r for r in inm if r["cpc_status"]!="defined"]
print("rows",len(R),"inmarket",len(inm),"defined",len(df),round(len(df)/len(inm),4),"NA",len(na),round(len(na)/len(inm),4))
print("NA with C_P==6",sum(r["C_P"]=="6" for r in na), "NA C_P values",sorted(r["C_P"] for r in na))
print("23/67",23/67)
for s in ("v0.20","v0.21","v0.22"):
    a=[r for r in inm if r["substrate"]==s]; print(s,len(a),sum(r["cpc_status"]=="defined" for r in a))
for r in R:
    if r["brand"] in("Lancôme","Chanel Beauty","Dior Beauty"): print(r["brand"],r["substrate"],"C_P",r["C_P"],r["r_per_model"],r["R_cat_total"],r["R_cult_total"])
# independent CV from r_per_model
mu=[];cv=[]
for r in df:
    v=np.array(json.loads(r["r_per_model"]),float); m=v.mean(); s=v.std(); mu.append(m); cv.append(s/m)
mu=np.array(mu);cv=np.array(cv); ratio=cv/(1/np.sqrt(mu))
print("n",len(mu),"median ratio",np.median(ratio),"IQR",np.percentile(ratio,[25,75]),"min/max",ratio.min(),ratio.max())
print("rho cv,mu",stats.spearmanr(cv,mu).statistic)
# fraction within 20% of curve
print("within +-25%",np.mean(abs(ratio-1)<0.25))
