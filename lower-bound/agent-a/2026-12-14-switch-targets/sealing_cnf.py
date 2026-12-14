"""Necessary theta constraints; append to a separate planar-split formula.

Usage: python sealing_cnf.py ODD_RING.json > ring-sealing.cnf
Edge variables 1..m follow the input's edge order (positive = page 0).
Remap auxiliary variables when combining with an existing solver.
"""
from itertools import combinations
import json
from pathlib import Path
import sys

def edge(a,b):
    return tuple(sorted((a,b)))

def cnf(d):
    EI={tuple(e):i for i,e in enumerate(d['edges'],1)}
    nb=len(EI);C=[];p,q=d['anchors'];X=d['outputs'];N=len(X)
    assert p!=q and N>=3 and N%2 and N==len(d['maps'])
    V=list(map(set,d['maps']))
    assert all({p,q,x}<=r for r,x in zip(V,X,strict=True))
    assert all(a&b=={p,q} for a,b in combinations(V,2))
    edges={edge(X[i],X[(i+1)%N])for i in range(N)}
    assert set(EI)==edges|{e for e in EI if any(set(e)<=r for r in V)}
    def new():
        nonlocal nb
        nb+=1
        return nb
    def owns(z,s):
        return EI[z] if s==0 else -EI[z]
    for s in (0,1):
        U=[new() for _ in X]
        for i,x in enumerate(X):
            y,z=X[i-1],X[(i+1)%N]
            C.append([-owns(edge(x,y),s),-owns(edge(x,z),s),U[i-1],U[i],U[(i+1)%N]])
            A=sorted(V[i]-{x,p,q})
            T={v:[new() for _ in range(3)]for v in A}
            for a in A:
                C.append(T[a])
                C.extend([-l,-r]for l,r in combinations(T[a],2))
                for b,notlabel in ((x,0),(p,2),(q,1)):
                    u=edge(a,b)
                    if u in EI:C.append([-U[i],-owns(u,s),-T[a][notlabel]])
            for a,b in combinations(A,2):
                u=edge(a,b)
                if u in EI:
                    for k in range(3):
                        C.append([-U[i],-owns(u,s),-T[a][k],T[b][k]])
    return nb,C

if __name__=='__main__':
    d=json.loads(Path(sys.argv[1]).read_text())
    n,C=cnf(d)
    print('c Edge variables 1 through',len(d['edges']),'follow edges; positive = page 0.')
    print('c Necessary ring sealing constraints; not a planarity formula.')
    print('p cnf',n,len(C))
    for x in C:print(*x,0)
