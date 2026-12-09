#!/usr/bin/env python3
"""Exact integer bases and two-pair subdivision identity for K7 overlap forests."""
from itertools import combinations
from collections import defaultdict


def blocks(sizes, cycle=False, matching=0, ear=False, chord=False):
    parts, n, es = [], 0, set()
    for size in sizes:
        parts.append(tuple(range(n, n+size)))
        n += size
    def join(a,b):
        es.update(tuple(sorted((u,v))) for u in a for v in b)
    for part in parts:
        es.update(combinations(part,2))
    for a,b in zip(parts,parts[1:]):
        join(a,b)
    if cycle:
        join(parts[-1],parts[0])
    if matching:
        a,b = [p for p in parts if len(p)==3]
        es.update(tuple(sorted((u,v))) for u,v in zip(a[:matching],b[:matching]))
    if ear:
        p = (n,n+1)
        es.add(p)
        join(p,parts[0]+parts[1])
        n += 2
    if chord:
        assert cycle and sizes == [2]*6
        es.add((0,6))
    return sorted(es),n


def coefficient(edges, target):
    """Choose the incident factors supplying each eliminated variable."""
    if min(target)<0 or sum(target)!=len(edges):
        return 0
    def rec(es,cs):
        if not es:
            return int(not any(cs))
        adj=[[] for _ in cs]
        for a,b in es:
            adj[a].append(b); adj[b].append(a)
        if any(c<0 or c>len(ns) for c,ns in zip(cs,adj)):
            return 0
        v=min((i for i,ns in enumerate(adj) if ns),
              key=lambda i:(min(cs[i],len(adj[i])-cs[i]),len(adj[i])))
        ns=adj[v]; rem=[(a,b) for a,b in es if v not in (a,b)]
        total=0
        for others in combinations(ns,len(ns)-cs[v]):
            o=set(others); nc=list(cs); nc[v]=0
            if any(nc[u]==0 for u in o):
                continue
            for u in o:
                nc[u]-=1
            sign=sum((u<v) if u not in o else (v<u) for u in ns)
            total+=(-1)**sign*rec(rem,nc)
        return total
    return rec(edges,target)


def verify(es,n,t,c):
    d=[0]*n
    for a,b in es:
        d[a]+=1;d[b]+=1
    assert len(t)==n and sum(t)==len(es)
    assert all(0<=x<=y-2 for x,y in zip(t,d)),(t,d)
    got=coefficient(es,t)
    assert got==c,(t,c,got)


def transfer():
    # Boundary pairs (0,1),(6,7); inserted pairs (2,3),(4,5).
    es=[]
    for i in (0,2,4):
        es.extend((u,v) for u in (i,i+1) for v in (i+2,i+3))
    es.extend([(2,3),(4,5)])
    def poly(edges,n):
        terms={(0,)*n:1}
        for a,b in edges:
            nxt=defaultdict(int)
            for t,c in terms.items():
                for v,s in ((a,1),(b,-1)):
                    u=list(t);u[v]+=1;nxt[tuple(u)]+=s*c
            terms={u:c for u,c in nxt.items() if c}
        return terms
    left={t[:2]+t[6:]:c for t,c in poly(es,8).items()
          if t[2:6]==(2,3,2,3)}
    right=poly([(0,2),(0,3),(1,2),(1,3)],4)
    assert left==right


PATHS={
 (1,0):([2,1,4,3,2,5,4,4,3,2,2,1],1),
 (1,1):([2,0,5,3,4,3,5,4,1,4,2,1],-1),
 (1,2):([2,0,5,4,2,4,3,5,5,3,0,2],-1),
 (1,3):([2,0,5,5,2,3,5,4,5,3,0,2],3),
 (2,1):([0,1,5,3,4,4,2,3,4,4,4,2,1,2],-1),
 (2,2):([2,1,2,4,4,4,3,4,3,5,4,2,0,2],1),
 (2,3):([2,1,3,5,3,4,2,4,2,5,5,3,0,2],4),
 (3,0):([2,1,4,3,2,4,3,3,2,4,3,4,3,2,2,1],1),
 (3,1):([2,0,4,2,4,4,3,3,2,2,4,5,3,4,0,2],1),
 (3,2):([0,2,5,5,2,3,4,1,3,4,3,5,3,4,1,0],-1),
 (3,3):([0,2,4,5,2,3,4,2,3,2,4,4,3,5,1,2],-1),
}


def main():
    transfer()
    print('Two-pair subdivision identity verified by literal expansion.')
    for (k,j),(t,c) in PATHS.items():
        verify(*blocks([2,3]+[2]*k+[3,2],matching=j),t,c)
        print('path',k,j,c)
    verify(*blocks([2]*4,cycle=True),[2,3]*4,6)
    verify(*blocks([2]*3,cycle=True,ear=True),[5,3,2,4,2,3,2,3],1)
    verify(*blocks([2]*6,cycle=True,chord=True),[3,3]+[2,3]*5,6)
    print('All fourteen signed bases verified.')
    # Clean even gap: no AT target. True twins require distinct exponents;
    # the sum of maximal distinct exponents equals the polynomial degree.
    es,n=blocks([2,3,2,2,3,2]); t=[2,1,4,3,2,4,3,4,3,4,3,2,2,1]
    verify(es,n,t,0)
    print('Clean even-gap zero coefficient verified (not a list obstruction).')


if __name__=='__main__':
    main()
