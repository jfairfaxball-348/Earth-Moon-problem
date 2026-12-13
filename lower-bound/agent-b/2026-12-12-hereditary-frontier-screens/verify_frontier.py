#!/usr/bin/env python3
"""Replay the six labelled parity exclusions and every reader-kernel merger profile."""
from pathlib import Path
from itertools import combinations, product
from collections import Counter
import json
D=Path(__file__).parent

def edge(u,v):return tuple(sorted((u,v)))

def audit_parity():
    for d in json.loads((D/'agent-a-parity-parents.json').read_text()):
        n=d['n'];E={tuple(e)for e in d['edges']};u=d['odd'][0]
        assert n==20 and len(E)==len(d['edges'])==107 and all(0<=a<b<n for a,b in E)
        w=d['word10'];assert len(w)==20 and all(0<=c<10 for c in w) and all(w[a]!=w[b]for a,b in E)
        V=set(range(n))-{u}
        a=[t for t in combinations(range(20),3)if not E.intersection(combinations(t,2))]
        assert len(a)==19 and all(u in t for t in a)
        assert sum(u in e for e in E)==8
        F={e for e in E if u not in e}
        assert len(V)==19 and len(F)==99
        assert any(e not in F for e in combinations(sorted(V),2))
        assert all(F.intersection(combinations(t,2))for t in combinations(sorted(V),3))
        print('20/107 parent; delete',u,'for a literal 19/99 alpha-two core (Szeider Theorem 2)')

def audit_reader():
    d=json.loads((D/'reader-core-1106.json').read_text());E={tuple(e)for e in d['core']}
    U={u for u in range(17)if sum(u in e for e in E)==16}
    assert len(U)==2 and len(E)==91
    N=[{v for v in range(17) if edge(u,v)in E}|{u}for u in range(17)]
    F=sorted({frozenset(v for v in range(17)if N[v]==N[u]) for u in set(range(17))-U},key=min)
    assert len(F)==5 and all(len(a)==3 for a in F)
    P=[s for s in __import__('itertools').permutations(F) if
       all((edge(a,b)in E)==(min(j-i,5-(j-i))==1)
           for i,j in combinations(range(5),2)for a,b in product(s[i],s[j]))]
    assert P
    B=P[0]
    assert all(all(edge(a,b)in E for a,b in combinations(C,2))for C in B)
    assert all(any(e in E for e in combinations(c,2))for c in combinations(range(17),3))
    for d0 in d['targets']:
        full={tuple(e)for e in d0['edges']};M=d0['core_labels']
        assert len(M)==len(set(M))==17
        assert {edge(M[u],M[v])for u,v in E}<=full
    # Check the elementary interaction bound (at most one extra edge loss
    # per pair of pair fibres beyond the independent-fold estimate).
    types=[(i,j)for i,j in combinations(range(5),2)if min(j-i,5-(j-i))==2]
    assert len(types)==5
    nonedges=[e for e in combinations(range(17),2)if e not in E]
    for u,v in nonedges:
        assert len((N[u]-{u})&(N[v]-{v}))==5
        assert N[u]|N[v]==set(range(17))
    for a,b in combinations(nonedges,2):
        if set(a)&set(b):continue
        count=sum(edge(x,y)in E for x,y in product(a,b))
        c1=sum(any(edge(x,y)in E for x in a)for y in b)
        c2=sum(any(edge(x,y)in E for y in b)for x in a)
        assert count in (2,3) and c1==c2==2
        assert (count-1)-(count-c1)-(count-c2)<=1
    # Vertices in each block are false-distinguishable only by their labels:
    # all choices of equal multiplicities are isomorphic under within-block
    # permutations. Enumerate the five multiplicities, reconstruct vertices.
    count=Counter()
    for z in product(range(4),repeat=5):
        u=[sum(a for a,s in zip(z,types)if i in s)for i in range(5)]
        if max(u)>3:continue
        P0=[sorted(b)for b in B];pairs=[]
        for times,(i,j)in zip(z,types):
            for _ in range(times):pairs.append((P0[i].pop(),P0[j].pop()))
        M={b:a for a,b in pairs};V=set(range(17))-set(M);t=len(M)
        R={edge(M.get(a,a),M.get(b,b))for a,b in E}
        assert all(a!=b for a,b in R)
        if len(R)>6*len(V)-12:
            count['Euler']+=1
        else:
            Q=U|set(M.values())
            c=max((set(a)|set(b)for a,b in zip(P0,P0[1:]+P0[:1])),key=len)
            H=sorted(Q|c)
            assert len(H)>=9 and all(e in R for e in combinations(H,2))
            count['K9']+=1
        if t<=3:assert len(R)>=91-5*t-t*(t-1)//2
    assert count=={'Euler':152,'K9':45}
    print('Reader kernel: 197 merger profiles, all excluded:',dict(count))

if __name__=='__main__':
    audit_parity();audit_reader()
