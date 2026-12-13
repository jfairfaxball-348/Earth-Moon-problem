#!/usr/bin/env python3
"""Replay effective cap wires and their actual per-page separator cuts."""
import json
from itertools import combinations
from pathlib import Path
from rotation_replay import edge,verify_pages
from pocket_replay import pocket

def reach(E,u,v,deleted):
    N={}
    for a,b in E:
        if a in deleted or b in deleted: continue
        N.setdefault(a,set()).add(b);N.setdefault(b,set()).add(a)
    done={u};todo=[u]
    for x in todo:
        for w in N.get(x,set())-done:done.add(w);todo.append(w)
    return v in done

with Path(__file__).with_name('drawings.json').open() as f:records=json.load(f)
for z in records:
    P=verify_pages(z);F=P[0]|P[1]
    d=z['source'];R,n,x,H=pocket(d);Q=verify_pages(d);a,b=z['input'];assert a==x and b==n and z['n']==n+1
    assert set(z['output'])==H
    A=[Q[0],{edge(b if s==a else s,b if t==a else t) for s,t in Q[1]}]
    C=[set(),set()];T=set()
    for j,q in z['cap_spokes']:
        q=edge(*q);assert j in (0,1) and not q in A[0] and not q in A[1]
        l,r=q;assert (l in {a,b} and r in H) or (r in {a,b} and l in H)
        T|=set(q)&H;C[j].add(q)
    assert T==H and len(C[0])+len(C[1])==len(H)
    assert all(P[j]==A[j]|C[j] for j in (0,1))
    w=z['word'];assert len(w)==n+1 and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in F)
    assert w[a]!=w[b]
    # The old graph minus x still needs nine; otherwise its colouring plus a
    # fresh colour at x would 9-colour the full virtual cap. Thus this wire's
    # preserved old body also needs nine. If a=b, combining the split roots
    # would give a 9-word on exactly the forbidden virtual cap.
    cuts=list(map(set,z['separator']));assert cuts[0]|cuts[1]==H and not cuts[0]&cuts[1]
    for j,S in enumerate(cuts):
        assert reach(P[j],a,b,set()) and not reach(P[j],a,b,S)
        for k in range(len(S)):
            assert all(reach(P[j],a,b,set(U))for U in combinations(set(range(n+1))-{a,b},k))
    print('native exact-nine wire',n+1,len(F),'separators',z['separator'])
