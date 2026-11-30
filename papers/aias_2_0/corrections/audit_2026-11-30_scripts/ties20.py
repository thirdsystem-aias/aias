import os,sys,json
sys.argv=[os.path.abspath(__file__)]+sys.argv[1:]
R=os.environ["AIAS_ROOT"]
sys.path.insert(0,R+"/scripts")
import aias_2_0_synthesis_data as B
S=B.S; V19=B.V19
import score_v33 as S33, score_v0_31 as S31
NORM=os.environ.get("NORM")=="1"
import numpy as np
from scipy import stats as _st
_o=_st.rankdata
_st.rankdata=lambda x,*a,**k: _o(np.round(np.asarray(x,float),9),*a,**k)
Q=str.maketrans({"’":"\x27","‘":"\x27"})
if NORM:
    for sub in ("v0.20","v0.21"):
        mod=S33.RECON_CFG[sub][2]
        o=mod.detect_mention
        if getattr(o,"_p",0): continue
        def f(t,b,o=o): return o((t or "").translate(Q),b)
        f._p=1; mod.detect_mention=f
t1=S.load_wave(S.LAYOUT["t1"]); t2=S.load_wave(S.LAYOUT["t2"]); t3=S.load_wave(S._layout(S.DATA3,S.DATA3/"v23"))
v19=json.load(open(B.V19_VERDICTS)); used=v19.get("panel_used") or S31.PANEL
keep=[i for i,m in enumerate(S31.PANEL) if m in used]; full=list(range(S.M))
w1,w2=S.wave_metrics(t1,full),S.wave_metrics(t2,full)
r1,r2=B.wave_rows(w1),B.wave_rows(w2)
w2k,w3k=S.wave_metrics(t2,keep),S.wave_metrics(t3,keep)
r2k,r3=B.wave_rows(w2k),B.wave_rows(w3k)
print("NORM",NORM,"keep",len(keep))
for lab,rows in (("t1",r1),("t2",r2),("t3",r3)): print("rhoCP",lab,V19._rho(rows,"C","P"))
print("retest C 3wk",V19.retest(r1,r2,"C"),"P 3wk",V19.retest(r1,r2,"P"))
print("retest C 5mo",V19.retest(r2k,r3,"C"),"P 5mo",V19.retest(r2k,r3,"P"))
print("Hphi",S.h_phi_long(w2,S.wave_metrics(t3,full))["rho"])
