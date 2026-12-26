"""rule_v1_05.py N -- how often a yes gets through, by the rule for the second gap (its low end above zero, above half a place, above zero and half of the door, above one place). Made-up answers only. Output: rule_v1_05.txt"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import numpy as np, power_v1_05 as P, door_v1_05 as D
W=[("writers a little",{"writer":1.0}),("writers a lot",{"writer":2.5}),("writers enorm",{"writer":4.0}),("writers a lot, needs very weak",{"writer":2.5,"special":.4}),("writers a lot, needs weak",{"writer":2.5,"special":.7}),("writers a lot, middling",{"writer":2.5,"special":1.4}),("writers a lot, strong",{"writer":2.5,"special":2.5}),("writers a lot, money",{"writer":2.5,"money":1.5}),("writers mid, weak",{"writer":1.5,"special":.7}),
("mid-strong",{"special":1.8}),("strong",{"special":2.5}),("strong+money",{"special":2.5,"money":1.5}),("strong writers little",{"special":2.5,"writer":1.0}),("very strong half",{"special":3.5,"some":2}),("strong spread",{"special":2.5,"spread":1})]
qs=P.shape(); n=int(sys.argv[1])
print('world door gap ncat | plain>1 | low2>0 | low2>.5 | low2>0&mean2>=half | low2>1')
for i,(nm,w) in enumerate(W):
    g=np.random.default_rng(99000+i); c=np.zeros(5); d=[];s=[]
    for _ in range(n):
        r,_z=D.study({c_:P.category(g,q,j,**w) for j,(c_,q) in enumerate(qs.items())})
        o=r['low']>1; q=r['same_writers']; d.append(r['door']); s.append(q['mean'])
        c+=[o,o and q['low']>0,o and q['low']>.5,o and q['low']>0 and q['mean']>=r['door']/2,o and q['low']>1]
    print(nm,'%.2f %.2f'%(np.mean(d),np.mean(s)),q['categories'],'|',*(np.round(100*c/n)),flush=True)
