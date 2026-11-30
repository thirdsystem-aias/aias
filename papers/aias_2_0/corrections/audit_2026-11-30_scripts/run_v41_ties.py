import os,sys,json
sys.argv=[os.path.abspath(__file__)]+sys.argv[1:]
sys.path.insert(0, os.environ["AIAS_ROOT"]+"/osf/v41/scripts")
import numpy as np
from scipy import stats
orig=stats.rankdata
TIES=os.environ.get("TIES")=="1"
import score_v41 as S
if TIES:
    g=S.run_gates
    def rg(*a,**k):
        stats.rankdata=orig
        try: return g(*a,**k)
        finally: stats.rankdata=lambda x,*aa,**kk: orig(np.round(np.asarray(x,float),9),*aa,**kk)
    S.run_gates=rg
    stats.rankdata=lambda x,*aa,**kk: orig(np.round(np.asarray(x,float),9),*aa,**kk)
out,waves=S.score(S._layout(S.DATA3,S.DATA3/"v23"))
def walk(d,p=""):
    if isinstance(d,dict):
        for k,v in d.items(): walk(v,p+"/"+str(k))
    elif isinstance(d,(int,float)) and not isinstance(d,bool):
        if any(s in p for s in ("rho","D","decay","obs")) and "draw" not in p: print(p,round(d,4))
walk(out["verdicts"])
print("DRIFT", out["verdicts"]["H_Drift_Dissociation"]["rho"])
for k,v in out["verdicts"].items():
    print("V",k, v.get("verdict") or {kk:vv.get("verdict") for kk,vv in v.items() if isinstance(vv,dict) and "verdict" in vv})
