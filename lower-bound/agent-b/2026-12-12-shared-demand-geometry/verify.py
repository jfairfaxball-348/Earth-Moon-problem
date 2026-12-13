"""Literal geometry obstructions for the five named candidates."""
import json
from pathlib import Path
from itertools import combinations
data=json.loads(Path(__file__).with_name('graphs.json').read_text())
for d in data:
    n=d['n'];E=set(map(tuple,d['edges']));W=d['word10'];slack=6*n-12-len(E)
    assert len(E)==len(d['edges']) and all(0<=x<y<n for x,y in E)
    assert len(W)==n and all(0<=w<10 for w in W) and all(W[x]!=W[y] for x,y in E)
    if 'dense' in d:
        V=set(d['dense'])
        m=sum(x in V and y in V for x,y in E);cap=6*len(V)-12
        assert len(V)>=3 and m>cap
        print(n,len(E),'not biplanar: induced',len(V),m,'> cap',cap)
        continue
    arms=[set(c['arm']) for c in d['cuts']];V=set.union(*arms)
    assert len(arms)==5 and len(V)==sum(map(len,arms)) and slack<6
    for j,(U,c) in enumerate(zip(arms,d['cuts'],strict=True)):
        S={b for a,b in E if a in U and b not in U}|{a for a,b in E if b in U and a not in U}
        assert U and S==set(c['cut']) and not S&V and len(U|S)<n
        F={e for e in E if set(e)<=S};assert F==set(map(tuple,c['induced']))
        P={a:{a} for a in S}
        for a,b in F:
            assert b not in P[a]
            Q=P[a]|P[b]
            for x in Q:P[x]=Q
        if j<4:assert all(len(Q)<=2 for Q in P.values())
    print(n,len(E),'not biplanar: five forest-cut arms need >=6 total fill edges, slack',slack)
