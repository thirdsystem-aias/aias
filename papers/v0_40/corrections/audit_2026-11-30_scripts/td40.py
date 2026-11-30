import sys,json
sys.path.insert(0, sys.argv[1])
import score_v0_40 as S
def run(drop):
    units,subjects,gaps=S.load_registry(); subjects=subjects+S.switch_controls(subjects)
    if drop:
        for u in units:
            if u["id"]=="1238565": u["aliases"]=[a for a in u["aliases"] if a!="TD"]
    sc=S.Scorer(S.load_raw(str(S.V40/"data"/"v40_raw.jsonl")),units,subjects,gaps,S.PERMS)
    return json.loads(json.dumps(sc.run(expected={"L": 1786, "C": 1035}),default=str))
a=run(False); b=run(True)
pub=json.load(open(str(S.V40/"v40_verdicts.json")))
def flat(d,p=""):
    if isinstance(d,dict):
        for k,v in d.items(): yield from flat(v,p+"/"+str(k))
    elif isinstance(d,list):
        for i,v in enumerate(d): yield from flat(v,p+f"[{i}]")
    else: yield p,d
fa=dict(flat(a)); fb=dict(flat(b)); fp=dict(flat(pub))
print("base==published:", sum(1 for k in fp if fa.get(k)!=fp[k]), "diffs of", len(fp))
print([ (k,fp[k],fa.get(k)) for k in fp if fa.get(k)!=fp[k]][:10])
d=[(k,fa.get(k),fb.get(k)) for k in set(fa)|set(fb) if fa.get(k)!=fb.get(k)]
print("noTD diffs:",len(d))
for x in sorted(d): print(x)
