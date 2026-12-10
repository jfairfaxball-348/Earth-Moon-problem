#!/usr/bin/env python3
"""Replay ordinary colour modes and orientable rotation systems; standard library only."""
import itertools as it
import json
from pathlib import Path

def edge(a,b):
    assert a != b
    return tuple(sorted((a,b)))

def verify_pages(record):
    n=record['n']
    pages=[]
    for raw,rot in zip(record['pages'],record['rot'],strict=True):
        assert len(rot)==n
        Q={edge(*f) for f in raw}
        assert len(Q)==len(raw) and all(0<=a<b<n for a,b in Q)
        assert all(len(set(N))==len(N) and set(N)=={b if a==u else a for a,b in Q if u in (a,b)}
                   for u,N in enumerate(rot))
        left=set(range(n))
        while left:
            start=min(left)
            grow=[start]
            C={start}
            for u in grow:
                for w in rot[u]:
                    if w not in C:
                        C.add(w);grow.append(w)
            left-=C
            if len(C)==1:continue
            D={(u,v) for u in C for v in rot[u]}
            todo=D.copy();f=0
            while todo:
                a,b=first=min(todo)
                f+=1
                while (a,b) in todo:
                    todo.remove((a,b));a,b=b,rot[b][(rot[b].index(a)-1)%len(rot[b])]
                assert (a,b)==first
            assert len(C)-len(D)//2+f==2
        pages.append(Q)
    assert len(pages)==2 and not pages[0]&pages[1]
    return pages[0]|pages[1]

def check_word(w,n,k,E):
    assert len(w)==n and all(0<=x<k for x in w)
    assert all(w[a]!=w[b] for a,b in E)
def graph(k):
    return set(it.combinations(range(8),2))|{(u,8) for u in range(k,8)}|{(8,v) for v in range(9,9+k)}|{(u,v) for u in range(8) for v in range(9,9+k) if u!=v-9}
def cover(r):
    q=verify_pages(r)
    k=r['k'];n=r['n'];W=r['words9'];Z=r.get('comparisons',[])
    assert n==9+k and q==graph(k)|{edge(*a)for a in Z}
    words=set()
    for a,w in W:
        check_word(w,n,9,q)
        assert w[:8]==list(range(8))
        assert a==[v for v in range(8,n) if w[v]==8]
        words.add(tuple(a))
    U=list(range(9,n))
    M={(8,)}|{x for z in range(1,k+1) for x in it.combinations(U,z) if not any(set(ab)<=set(x)for ab in Z)}
    assert M==words
    # The colour obstruction uses the actual K8, the forced old names on leaves
    # in ordinary eight, and the actual centre-leaf edges to block all old names.
    # Every allowed indicator mode now has a literal nine-word above.
    return q
def main():
    p=json.loads(Path(__file__).with_name('certificate.json').read_text())
    for r in p['charts']:
        E=cover(r)
        if not r.get('comparisons'):
            assert len(E)==64 and len(r['words9'])==16
    E=graph(4)
    z=p['edge_deletion_words']
    assert len(z)==len(E)
    for f,w in zip(sorted(E),z):
        check_word(w,13,8,E-{f})
    print(len(p['charts']),'checked spherical rotations and exact modes; all 64 single-edge deletions admit eight')
if __name__=='__main__':main()
