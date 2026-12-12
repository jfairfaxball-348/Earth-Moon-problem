#!/usr/bin/env python3
"""Verify a common literal, edge-critical, over-Euler ten-colour core."""
from itertools import combinations
from pathlib import Path
import json

def edges(raw,n):
    E={tuple(e) for e in raw}
    assert len(E)==len(raw) and all(0<=u<v<n for u,v in E)
    return E

def word(w,E,n,k):
    assert len(w)==n and all(0<=v<k for v in w)
    assert all(w[u]!=w[v] for u,v in E)

def main():
    X=json.loads(Path(__file__).with_name('certificates.json').read_text())
    C=edges(X['core'],17);assert len(C)==91
    U={u for u in range(17) if sum(u in e for e in C)==16}
    V=set(range(17))-U
    assert len(U)==2 and len(V)==15
    H={e for e in C if set(e)<=V};assert len(H)==60
    assert all(sum(u in e for e in H)==8 for u in V)
    # Independence at most two: eight body colours, and two distinct
    # universal hues unreachable in the body.
    assert all(any(e in H for e in combinations(t,2)) for t in combinations(sorted(V),3))
    assert len(C)>2*(3*17-6)
    assert len(X['deletions'])==91 and {tuple(e) for e,w in X['deletions']}==C
    for e,w in X['deletions']:word(w,C-{tuple(e)},17,9)
    for d in X['targets']:
        n=d['n'];E=edges(d['edges'],n);word(d['word10'],E,n,10)
        A=d['core_labels'];assert len(A)==len(set(A))==17
        I={e for e in E if set(e)<=set(A)}
        F={tuple(e) for e in d['core_omissions']}
        assert F<=I and I-F=={(A[u],A[v]) for u,v in C}
        print(f"{n}/{len(E)} contains the same 17/91 exact-ten core; two-sheet cap 90")
    print('91 proper nine-colourings after single edge deletions; exact-ten core is edge-critical')

if __name__=='__main__':main()
