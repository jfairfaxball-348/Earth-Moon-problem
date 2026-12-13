#!/usr/bin/env python3
"""Verify finite simple graphs, explicit spherical sheets, and exact rank nine."""
from itertools import combinations
import json
from pathlib import Path

def edge(u,v):
    assert u != v
    return tuple(sorted((u,v)))

def edges(rows,n):
    e = {edge(u,v) for u,v in rows}
    assert len(e) == len(rows) and all(0<=u<v<n for u,v in e)
    return e

def sheet(n,E,R):
    assert len(R)==n
    A=[set() for _ in range(n)]
    for u,v in E:
        A[u].add(v); A[v].add(u)
    assert all(set(r)==A[i] and len(r)==len(A[i]) for i,r in enumerate(R))
    f={(j,i):(i,r[t-1]) for i,r in enumerate(R) for t,j in enumerate(r)}
    done=set()
    faces=[]
    for d in f:
        if d in done:continue
        z=d
        while z not in done:
            done.add(z); z=f[z]
        assert z==d
        faces.append(d[0])
    left=set(range(n))
    while left:
        V={min(left)}
        stack=list(V)
        while stack:
            v=stack.pop()
            for u in A[v]-V:
                V.add(u); stack.append(u)
        left-=V
        m=sum(len(A[u]) for u in V)//2
        if m:assert len(V)-m+sum(u in V for u in faces)==2

def chart(d):
    n=d['n']
    Q=[edges(p,n) for p in d['pages']]
    assert len(Q)==len(d['rot'])==2 and not Q[0]&Q[1]
    for q,r in zip(Q,d['rot']):sheet(n,q,r)
    E=Q[0]|Q[1]
    w=d['word9']
    assert len(w)==n and all(0<=c<9 for c in w)
    assert all(w[u]!=w[v] for u,v in E)
    return E

def clique(n):
    return set(combinations(range(n),2))

def sulanke(E):
    F=clique(11)-E
    U={v for f in F for v in f}
    assert E<=clique(11) and len(U)==len(F)==5
    assert all(sum(u in f for f in F)==2 for u in U)
    # The five missing edges form C5. Its complement is itself C5.
    # Thus the graph K6 joined to C5 needs nine colours.
