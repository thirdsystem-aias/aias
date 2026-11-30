import sys,re,collections as C
sys.path.insert(0, sys.argv[1])
import score_v0_40 as S
units,subjects,gaps=S.load_registry(); subjects=subjects+S.switch_controls(subjects)
sc=S.Scorer(S.load_raw(str(S.V40/"data"/"v40_raw.jsonl")),units,subjects,gaps,10)
print(sc.h_flag())
cnt=C.Counter(); terms=C.Counter(); tot=C.Counter()
for r in sc.recs(tier="S",cond="S0"):
    sid=r["brand_id"]; s=sc.subj.get(sid)
    role=s["role"] if s else ("incumbent" if sid in sc.inc else None)
    if role in ("control","incumbent"):
        name=(s or {}).get("brand") or sid
        tot[(role,name)]+=1
        if sc.flagged(r,sid):
            cnt[(role,name,r["arm"] if "arm" in r else r["slot"][0])]+=1
            ent=sc.inc.get(sid,sid); ms=[m for m in r["_m"] if m["entity"]==ent]
            hits=set()
            if ms:
                for m in ms:
                    if m["gone_flag"]:
                        a=max(0,m["start"]-S.WINDOW); ctx=r["text"][a:m["start"]+len(m["alias"])+S.WINDOW]
                        hits|={h.group(0).lower() for h in S.GONE_RE.finditer(ctx)}
            else: hits|={h.group(0).lower() for h in S.GONE_RE.finditer(r["text"][:2*S.WINDOW])}
            terms[(name,tuple(sorted(hits)))]+=1
print(tot); print(cnt)
for k,v in sorted(terms.items()): print(v,k)
