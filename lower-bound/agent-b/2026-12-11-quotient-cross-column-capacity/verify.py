#!/usr/bin/env python3
"""Replay the exact-ten words and explicit triangle-free cross-column cap violations."""
import itertools as I,json
from pathlib import Path
def e(u,v):return tuple(sorted((u,v)))
def main():
    for z in json.loads(Path(__file__).with_name('certificate.json').read_text()):
        W=z['weights'];P=z['columns'];n=z['n'];V=range(len(W))
        Q={tuple(a)for a in z['quotient']};T={tuple(a)for a in z['retained_cross_edges']}
        assert W==[len(x)for x in P] and sorted(sum(P,[]))==list(range(n))
        assert n==37 and all(any(f in Q for f in I.combinations(S,2))for S in I.combinations(V,5))
        F={e(u,v)for A in P for u,v in I.combinations(A,2)}
        F|={e(u,v)for a,b in Q for u in P[a]for v in P[b]}
        assert F=={tuple(s)for s in z['edges']}
        w=z['word10'];assert len(w)==n and all(0<=x<10 for x in w) and all(w[u]!=w[v]for u,v in F)
        assert T<=Q and all(not all(f in T for f in I.combinations(S,2))for S in I.combinations(V,3))
        H={e(u,v)for a,b in T for u in P[a]for v in P[b]}
        assert H<=F and len(H)==sum(W[a]*W[b]for a,b in T)
        assert len(H)>4*n-8
        print(n,len(F),'exact ten; triangle-free cross edges',len(H),'exceed',4*n-8)
if __name__=='__main__':main()
