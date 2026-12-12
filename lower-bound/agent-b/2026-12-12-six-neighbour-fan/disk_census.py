"""Reproduce the finite overapproximation by the six K2,6 disk cells."""
from itertools import combinations, product
from functools import lru_cache
from pathlib import Path
import json

def edge(x,y):
    return tuple(sorted((x,y)))
H=frozenset(combinations(range(11),2))-{edge(i,(i+1)%6) for i in range(6)}
TAIL={3,5}
S=(1,6,7,8,9,10)
OTHER=(0,2,4)
BASE={edge(a,b) for a,b in product(TAIL,S)}
CROSS={f for f in H if len(set(f)&TAIL)==1}
CYCLES=tuple((3,S[i],5,S[(i+1)%6]) for i in range(6))

@lru_cache(None)
def refinements(C,A):
    J=set(C)|set(A)
    boundary={edge(C[i],C[(i+1)%4]) for i in range(4)}
    candidates=sorted({e for e in H if set(e)<=J}-boundary-{edge(3,5)})
    return tuple(extra for extra in combinations(candidates,3*len(A)+1)
                 if all(sum(a in e for e in extra)>=3 for a in A))

def complements():
    results=set()
    for owners in product(range(6),repeat=len(OTHER)):
        cells=tuple(tuple(a for a,j in zip(OTHER,owners) if j==i) for i in range(6))
        for choices in product(*(refinements(C,A) for C,A in zip(CYCLES,cells))):
            T=BASE|{e for choice in choices for e in choice}
            if len(T)==27 and CROSS<=T:
                results.add(H-T)
    return sorted(results,key=lambda a:sorted(a))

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

def run():
    U=complements()
    rows=json.loads(Path(__file__).with_name('obstructions.json').read_text())
    K=[{edge(*e) for e in C} for C in rows]
    assert all(kuratowski(F) for F in K)
    assert len(U)==182 and all(len(F)==22 and any(C<=F for C in K) for F in U)
    print(f'Exterior {{3,5}}: {len(U)} possible complement supersets, all nonplanar ({len(K)} verified subdivisions).')

if __name__=='__main__':run()
