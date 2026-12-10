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
def construction(sizes):
    k=sum(sizes)
    Q=set(it.combinations(range(8),2))|{(a,8)for a in range(k,8)}
    groups=[];l=0
    for t in sizes:
        A=list(range(l,l+t));L=list(range(9+l,9+l+t));l+=t
        groups.append((A,L))
        Q|=set(it.combinations(L,2))|{(8,u)for u in L}|{(a,u)for a in range(8)for u in L if a not in A}
    return Q,groups
def main():
    p=json.loads(Path(__file__).with_name('certificate.json').read_text())
    for r in p['charts']:
        E=verify_pages(r);n=r['n'];Q,P=construction(r['sizes'])
        comp={edge(*a)for a in r['compares']}
        assert E==Q|comp and n==9+sum(r['sizes'])
        M=set()
        for active in it.product(*[[-1]+G for H,G in P]):
            T=set(active)-{-1}
            if any(set(x)<=T for x in comp):continue
            allowed={8} if not T else set().union(*(set(A)for (A,B),v in zip(P,active)if v!=-1))
            M|={(tuple(active),h)for h in allowed}
        observed=set()
        for A,h,w in r['words9']:
            assert len(A)==len(P) and w[8]==h and w[:8]==list(range(8))
            check_word(w,n,9,E)
            for u,(H,G) in zip(A,P):
                assert set(v for v in G if w[v]==8)==({u}if u!=-1 else set())
            observed.add((tuple(A),h))
        assert M==observed
        if not comp:
            A=r['edge_deletion_words'];assert len(A)==len(E)
            for w,f in zip(A,sorted(E)):check_word(w,n,8,E-{f})
        print('native',r['sizes'],n,len(E),[len(p)for p in r['pages']],len(M),'exact modes',len(comp),'cross comparisons')
if __name__=='__main__':main()
