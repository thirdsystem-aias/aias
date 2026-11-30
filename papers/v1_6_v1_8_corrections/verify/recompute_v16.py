import csv,json,re,unicodedata,numpy as np,sys
import sys; T=sys.argv[1].rstrip("/")+"/"  # folder holding the inputs listed in the draft (Sources)
def nz(s): return "".join(c for c in unicodedata.normalize("NFKD",s) if not unicodedata.combining(c)).lower()
def boot(v,seed,n=10000):
    rng=np.random.default_rng(seed);a=np.array(v,float)
    m=np.array([rng.choice(a,len(a)).mean() for _ in range(n)])
    return round(a.mean(),3),round(np.percentile(m,2.5),3),round(np.percentile(m,97.5),3)
for v in ("20","21"):
    reg=json.load(open(T+f"v{v}_reg.json")); B=list(csv.DictReader(open(T+f"v{v}_b.csv")))
    texts=[(r["channel"],nz(r["response_text"])) for r in B]
    print("== v0."+v,len(B),{c:sum(1 for x in texts if x[0]==c) for c in ("R_cat","R_cult")})
    for cid,c in reg["cells"].items():
        rows=[]
        for b in c["brands"]:
            n=b["name"]; p=r"\b"+re.escape(nz(n))+r"\b"
            rc=sum(1 for ch,t in texts if ch=="R_cat" and re.search(p,t)); ru=sum(1 for ch,t in texts if ch=="R_cult" and re.search(p,t))
            rows.append((n,rc,ru))
        kept=[r for r in rows if r[1]+r[2]>0]
        print(cid,c["label"],"n",len(rows),"zero:",[r[0] for r in rows if r[1]+r[2]==0])
        print("   ",[(r[0],r[1],r[2]) for r in rows])
        print("   full",boot([r[2]-r[1] for r in rows],1621+ord(cid)),"post-attr n",len(kept),boot([r[2]-r[1] for r in kept],1621+ord(cid)) if kept else None)
