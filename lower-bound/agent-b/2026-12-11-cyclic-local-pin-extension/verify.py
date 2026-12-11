#!/usr/bin/env python3
"""Replay each named foreign-hue inventory with only the standard library."""
from functools import lru_cache
from itertools import combinations
import json
from pathlib import Path
from rotation_replay import edge, verify_pages

def word(n,E,w):
    assert len(w)==n and set(w)==set(range(9)) and w[:3]==[0,1,2]
    assert all(w[u]!=w[v] for u,v in E)

def inventory(V,i,E):
    @lru_cache(None)
    def matching(R,s):
        if not R:
            return s==0
        h,T=R[0],R[1:]
        if s and matching(T,s-1):
            return True
        return any(edge(h,v) not in E and matching(T[:j]+T[j+1:],s)
                   for j,v in enumerate(T))
    for k in (1,2):
        for S in combinations(V,k):
            if any(edge(i,v) in E for v in S):
                continue
            if k==2 and S in E:
                continue
            if matching(tuple(u for u in V if u not in S),k-1):
                yield S

def replay(d,E):
    assert {0,1,2}==set(d['foreign_pins'])
    assert all(e in E for e in combinations(range(3),2))
    assert sorted(sum(d['parts'],[]))==list(range(3,d['n']))
    for V,i,W in zip(d['parts'],d['foreign_pins'],d['words'],strict=True):
        assert len(V)==13 and sorted(V)==V
        assert all(any(e in E for e in combinations(S,2)) for S in combinations(V,3))
        assert all(edge(j,v) in E for v in V for j in range(3) if j!=i)
        # Each body needs exactly seven colours, so six pairs plus one singleton.
        # Conversely these matchings extend locally, and the stored witnesses
        # establish the entire whole-board projection without solving SAT.
        keys=set(inventory(V,i,E))
        assert keys=={tuple(map(int,k.split(','))) for k in W}
        for k,w in W.items():
            word(d['n'],E,w)
            assert tuple(v for v in V if w[v]==i)==tuple(map(int,k.split(',')))
    return [len(W) for W in d['words']]

def hall_extension(d,E):
    # A column may have two vertices in each earlier body; a row at
    # most two vertices in the new body. Distinct forbidden cells each
    # need at least one distinct cross edge. Ignore all pin-coloured
    # vertices when using this bound; leaving them in only overcounts.
    earlier=[]
    m=6
    for V in d['parts']:
        R={u for Q in earlier for u in Q}
        cross=sum(edge(u,v) in E for u in R for v in V)
        row=sum(sorted((sum(edge(u,v) in E for u in R) for v in V),reverse=True)[:2])
        col=sum(sum(sorted((sum(edge(u,v) in E for v in V) for u in Q),
                           reverse=True)[:2]) for Q in earlier)
        assert all(cross<r*(m+1-r) or row<m+1-r or col<r for r in range(1,m+1))
        print('Hall rectangle screen: edges,row,column bounds',cross,row,col)
        earlier.append(V)

def main():
    d=json.loads(Path(__file__).with_name('certificate.json').read_text())
    E0=verify_pages(d['baseline']); E=verify_pages(d['chart'])
    assert E0<E
    for name,F in [('baseline',E0),('chart',E)]:
        G=d[name]
        print(name,G['n'],list(map(len,G['pages'])),replay(G,F))
    hall_extension(d['chart'],E)
    print('added edges between distinct bodies',sum(any(u in A and v in B or v in A and u in B
            for A,B in combinations(d['chart']['parts'],2)) for u,v in E-E0))

if __name__=='__main__':
    main()
