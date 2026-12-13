#!/usr/bin/env python3
"""Independently check physical omissions, effective hue covers, and planar drawings."""
import json
from pathlib import Path
from rotation_replay import edge,verify_pages

def word(n,E,k):
    # Deterministic exact search.  Existing colours first, followed by one
    # unused representative, exhausts all colourings up to permutation.
    A=[set()for _ in range(n)]
    for u,v in E:A[u].add(v);A[v].add(u)
    C=[-1]*n
    def search(U,used):
        if not U:return tuple(C)
        Q={u:{C[v]for v in A[u]if C[v]>=0}for u in U}
        u=max(U,key=lambda v:(len(Q[v]),len(A[v]&U),len(A[v]),-v))
        for c in range(min(k,used+1)):
            if c in Q[u]:continue
            C[u]=c
            w=search(U-{u},max(used,c+1))
            if w:return w
        C[u]=-1
    return search(set(range(n)),0)

def pocket(d,trace=False):
    P=verify_pages(d);F=P[0]|P[1];n=d['n'];x=d['root'];T=set(d['effective'])
    S=set(range(n))-{x}-{u for u in range(n) if u!=x and edge(u,x) in F}
    assert T < S and sorted(S)==sorted(d['omissions'])
    w=d['word'];assert len(w)==n and all(0<=v<9 for v in w) and all(w[a]!=w[b]for a,b in F)
    Q={edge(x,u)for u in T};assert not Q&F and not word(n,F|Q,9)
    # The virtual edges all meet x.  Were F 8-colourable, a fresh hue at x
    # would make F union Q 9-colourable, so the displayed nine is exact.
    for u in T:
        w=word(n,F|{edge(x,v)for v in T-{u}},9)
        if w:assert w[u]==w[x]
    if trace:print('native exact nine',n,len(F),'covers',len(T),'of',len(S),'physical omissions:',sorted(T))
    return F,n,x,T

if __name__=='__main__':
    D=Path(__file__).with_name('drawings.json')
    with D.open() as f:cases=json.load(f)
    for d in cases:pocket(d,trace=True)
