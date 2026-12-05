"""Check labelled orbit coverage and every necessary geometry model."""
from __future__ import annotations
import argparse,collections,gzip,itertools as it,json,time
from pathlib import Path
from layer_solver import run,edge

def verify_group(n,E,P):
    V=list(range(n))
    assert P
    for f in P:
        assert sorted(f)==V
        assert {edge(f[u],f[v]) for u,v in E}==E

def verify_orbits(n,E,P,ds,eq):
    verify_group(n,E,P)
    pairs=list(it.combinations(range(n),2));ids={e:i for i,e in enumerate(pairs)}
    N=len(pairs);A=[[ids[edge(f[u],f[v])] for u,v in pairs] for f in P]
    W=set(it.combinations(range(N),2))
    for x in ds:
        a,b=sorted(ids[tuple(e)] for e in x['pair'])
        assert a<b and (a,b) in W
        S={(a,b)};Q=[(a,b)]
        for i,j in Q:
            for f in A:
                u,v=edge(f[i],f[j])
                if (u,v) not in S:S.add((u,v));Q.append((u,v))
        assert S<=W and len(S)==x['orbit_size']
        W-=S
    assert not W
    W={i for i,e in enumerate(pairs) if e not in E}
    for x in eq:
        a,b=[ids[tuple(e)] for e in x['pair']]
        assert a==b and a in W
        S={a};Q=[a]
        for i in Q:
            for f in A:
                u=f[i]
                if u not in S:S.add(u);Q.append(u)
        assert S<=W and len(S)==x['orbit_size']
        W-=S
    assert not W

