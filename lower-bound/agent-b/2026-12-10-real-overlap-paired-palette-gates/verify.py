"""Verify actual sphere rotations and every boundary mode of a paired-palette gate."""
import json
from pathlib import Path
from itertools import combinations
from rotation_replay import edge,verify_pages

def partitions(n):
    def f(w,k):
        if len(w)==n:
            yield w
        else:
            for a in range(k+1):
                yield from f(w+(a,),max(k,a+1))
    return f((),0)

def match(L):
    owner={}
    def route(u,T):
        for c in sorted(L[u]):
            if c in T:
                continue
            T.add(c)
            if c not in owner or route(owner[c],T):
                owner[c]=u
                return True
        return False
    return all(route(u,set()) for u in L)

def replay(d):
    n=d['n'];E=verify_pages(d);R=d['receiver'];P=d['ports']
    old=sorted({v for q in P for v in q});light=[b for a,b in P]
    assert set(R).isdisjoint(old)
    if not d.get("mounted"):
        assert set(R)|set(old)==set(range(n))
    else:
        assert len(d["word9"])==n and set(d["word9"])==set(range(9))
        assert all(d["word9"][a]!=d["word9"][b]for a,b in E)
    t=len(P);k=len(R)
    assert k+t==10
    q0={edge(a,b) for a,b in combinations(R,2)}
    q1={edge(a,b)for a,b in combinations(light,2)}
    types=[tuple(s)for s in d['types']]
    assert set(types)>={tuple(0 for _ in P)}|{tuple(int(i==j)for j in range(t))for i in range(t)}
    assert len(types)==k and all(len(s)==t and set(s)<={0,1} for s in types)
    F={edge(u,P[j][h])for u,s in zip(R,types)for j,h in enumerate(s)}
    if d.get("mounted"):
        assert q1<=E and {e for e in E if set(e)&set(R)}==q0|F
    else:
        assert E==q0|q1|F
    ref=sorted(q0|F)
    failed=0;checked=0
    for p in partitions(len(old)):
        W=dict(zip(old,p))
        if len({W[v] for v in light})<t:
            continue
        checked+=1
        L={u:set(range(9))-{W[v]for v in old if edge(u,v) in F} for u in R}
        h=all(W[a]==W[b]for a,b in P)
        assert match(L)==(not h)
        failed+=h
    assert failed==1
    print('Native gate',n,len(E),'paired equalities',t,'boundary states',checked,'exactly one blocked mode')

if __name__=='__main__':
    for d in json.loads(Path(__file__).with_name('certificate.json').read_text()):
        replay(d)
