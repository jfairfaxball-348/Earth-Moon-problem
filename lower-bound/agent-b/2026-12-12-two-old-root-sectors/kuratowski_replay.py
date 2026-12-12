"""Check a literal subdivision of K5 or K3,3, without trusting a planarity library."""
from itertools import combinations

def edge(u,v):
    return tuple(sorted((u,v)))

def kuratowski(F):
    A={}
    for u,v in F:
        assert u!=v
        A.setdefault(u,set()).add(v)
        A.setdefault(v,set()).add(u)
    B={v for v in A if len(A[v])!=2}
    degrees=sorted(len(A[v]) for v in B)
    if degrees not in ([4]*5,[3]*6):
        return False
    used=set();E=set()
    for v in sorted(B):
        for p in sorted(A[v]):
            if edge(v,p) in used:continue
            u=v
            while True:
                f=edge(u,p)
                if f in used:return False
                used.add(f)
                if p in B:break
                (q,)=A[p]-{u}
                u,p=p,q
            if v==p or edge(v,p) in E:return False
            E.add(edge(v,p))
    if used!=F:return False
    if len(B)==5:return len(E)==10
    return any(E=={edge(a,b) for a in X for b in B-set(X)}
               for X in combinations(sorted(B),3))

