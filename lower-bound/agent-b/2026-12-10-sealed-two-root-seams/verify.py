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

def cset(V):
    return {edge(*f)for f in it.combinations(V,2)}
def inspect(z):
    E=verify_pages(z)
    assert z['n']==17 and len(E)==82
    A=set(range(8));B={0,*range(8,15)}
    x,y=z['named_apices'];h,a,b=z['ports']
    assert {x,y}=={15,16} and a in A and h in A and b in B and len({h,a,b})==3
    assert not {h,a,b}&{0,2,9}
    H=(cset(A)-{(0,2)}) | (cset(B)-{(0,9)}) | {(2,9)}
    assert E==H|{edge(x,y)}|{edge(x,v)for v in range(15)if v!=h}|{edge(y,v)for v in range(15)if v not in {h,a,b}}
    assert edge(h,a)in E and not edge(h,b)in E and not edge(a,b)in E
    for k in (8,9):
        rows=z['modes'][str(k)]
        for m,w in rows:
            assert len(w)==17 and set(w)<=set(range(k))
            assert w[x]==0 and w[y]==1
            assert all(w[u]!=w[v]for u,v in E)
            assert tuple(m)==tuple(min(w[u],2)for u in (h,a,b))
        have={tuple(m)for m,w in rows}
        if k==8:assert have=={(0,1,1)}
        else:assert have==set(it.product(range(3),(1,2),(1,2)))-{(2,2,2),(1,1,1),(1,1,2)}
    print('17/82 exact eight; fixed apex profile under eight; nine exact nine-colour profiles')
def exclusions(L):
    for z in L:
        E={edge(*f)for f in z['edges']}
        n=z['n'];w=z['word9']
        assert n==16 and len(E)==70
        U={0,15,*range(1,8)};V={0,15,*range(8,15)}
        assert E==(cset(U)-{(0,2)})|(cset(V)-{(0,9)})|{(2,9)}
        assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E)
        print('16/70 exact nine; nonbiplanar by the sealed-two-root seam argument')
if __name__=='__main__':
    data=json.loads(Path(__file__).with_name('certificate.json').read_text())
    for z in data['native']:inspect(z)
    exclusions(data['excluded'])
