"""Replay the actual wheel sockets and conditional K7 obstruction."""
import json
from pathlib import Path
from itertools import combinations
from rotation_replay import verify_pages,edge
A=json.loads(Path(__file__).with_name('tiles.json').read_text())
def faces(R):
    L={(u,v)for u,S in enumerate(R)for v in S};out=[]
    while L:
        p=u,v=min(L);Z=[]
        while (u,v)in L:
            L.remove((u,v));Z.append(u)
            u,v=v,R[v][(R[v].index(u)-1)%len(R[v])]
        assert (u,v)==p
        out.append(tuple(Z))
    return out
def alternates(w,a,b):
    return any(q in ([a,b,a,b],[b,a,b,a])for q in ([w[u]for u in X]for X in combinations(range(len(w)),4)))
for d in A:
    n=d['n'];T=set(range(11,18));old=set(range(11));s=d['sentinel'];assert n==18 and s==18
    B=d['boundary'];assert B==[list(range(6)),list(range(6,11))]
    W=d['oldword'];assert W==[0,1,2,0,1,2,0,1,0,1,2]
    assert all(alternates(W[:6],a,b)for a,b in combinations(range(3),2))
    raw=[{tuple(e)for e in Q}for Q in d['pages']]
    shell=[{tuple(e)for e in Q}for Q in d['socket']]
    real=raw[0]|raw[1];assert len(real)==42 and not (raw[0]&raw[1])
    assert {e for e in real if set(e)<=T}==set(combinations(sorted(T),2))
    for h,face in enumerate(B):
        assert all(e[1]in T and (e[0]in T or e[0]in face)for e in raw[h])
        expected={edge(u,v)for u,v in zip(face,face[1:]+face[:1])}|{edge(u,s)for u in face}
        assert shell[h]==expected
        q=verify_pages(dict(n=n+1,pages=[sorted(raw[h]|shell[h]),[]],rot=[d['rot'][h],[[] for v in range(n+1)]]))
        assert q[0]==raw[h]|shell[h]
        # The wheel triangles all remain actual faces; thus no module
        # vertex is inserted on the outside of its designated rim.
        exterior={frozenset(t)for t in faces(d['rot'][h])if s in t}
        assert exterior=={frozenset([s,u,v])for u,v in zip(face,face[1:]+face[:1])}
    for u in T:
        R=[v for v in old if edge(u,v)in real]
        assert len(R)==3 and {W[v]for v in R}=={0,1,2}
    g=tuple(d['held']);assert g in raw[d['held_page']] and set(g)<=T
    before=d['before']
    assert before[:11]==W and before[g[0]]==before[g[1]]
    assert all(before[u]!=before[v]for u,v in (real|{e for Q in shell for e in Q if e[1]!=s})-{g})
    print('native K7 with hexagon + pentagon apertures',list(map(len,raw)),g,d['held_page'])
