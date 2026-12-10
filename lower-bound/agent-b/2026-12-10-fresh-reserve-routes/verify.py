"""Replay actual fresh reserve, both planar layers, and exact rooted two-step escapes."""
from pathlib import Path
import itertools as I
import json
from rotation_replay import verify_pages

def component(N,w,a,b,x):
    S={x};stack=[x];assert w[x] in (a,b)
    while stack:
        u=stack.pop()
        for v in N[u]:
            if w[v] in (a,b) and v not in S:
                S.add(v);stack.append(v)
    return S

def check(d):
    n=d["n"];E=verify_pages(d);r=tuple(d["reserve"]);x,y=r
    assert r==(n-2,n-1) and r in set(map(tuple,d["pages"][d["reserve_owner"]]))
    assert d["old_order"]==n-2
    E0=E-{r};N=[set() for _ in range(n)]
    for a,b in E0:N[a].add(b);N[b].add(a)
    w=d["before"]
    assert len(w)==n and set(w)==set(range(9)) and all(w[a]!=w[b] for a,b in E0)
    t=w[x];assert w[y]==t
    paths=d["paths"];assert set(map(int,paths))==set(range(9))-{t}
    used=set()
    for c0,q in paths.items():
        c=int(c0);assert q[0]==x and q[-1]==y and len(q)==len(set(q))
        assert all(w[a] in (t,c) for a in q)
        P={tuple(sorted((a,b))) for a,b in zip(q,q[1:])}
        assert P<=E0 and not (used&P)
        used|=P
        assert y in component(N,w,t,c,x)
    # If a first swap involves neither root, their hues agree; otherwise
    # any first swap involving one root necessarily swaps both.
    v=list(w)
    for a,b,S0 in d["moves"]:
        S=set(S0);assert S and S==component(N,v,a,b,min(S))
        for u in S:v[u]=b if v[u]==a else a
    assert len(d["moves"])==2 and v[x]!=v[y]
    assert v==d["after"] and all(v[a]!=v[b] for a,b in E)
    M=set(d["marker"])
    assert M<=set(range(n-2)) and all(any(p in E for p in I.combinations(q,2)) for q in I.combinations(sorted(M),3))
    if len(M)<17:
        A=set(range(6));B=set(range(6,11));assert A|B<=M
        assert all(p in E for p in I.combinations(sorted(A),2)) and all((a,b) in E for a in A for b in B)
        assert all(sum(tuple(sorted((a,b))) in E for b in B-{a})==2 for a in B)
    print(d["name"], n, [len(q) for q in d["pages"]], "8 edge-disjoint routes, 2-step escape")

if __name__=="__main__":
    for d in json.loads(Path(__file__).with_name("certificate.json").read_text()):
        check(d)
