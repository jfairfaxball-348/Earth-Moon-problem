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

def pairs(V):
    return {edge(*f)for f in it.combinations(V,2)}
def es(V):
    return {edge(*f)for f in V}
def component(n,P,a):
    todo=[a];S={a}
    for u in todo:
        for v in range(n):
            if u!=v and v not in S and edge(u,v) in P:
                S.add(v);todo.append(v)
    return S
def check_gate(r):
    E=verify_pages(r);n=r['n'];P=r['marked_pairs'];A=list(range(6,13))
    assert n==13 and pairs(A)<=E and {u for q in P for u in q}==set(range(6))
    assert es(r['rails'])=={e for e in E if max(e)<6}
    assert all(any(edge(u,v)in E for u,v in it.product(a,b))for a,b in it.combinations(P,2))
    assert all(sum(edge(a,u)in E for u in q)==1 for a in A for q in P)
    for q in P[:r['quiet']]:
        assert all(q[1] not in component(n,es(p),q[0])for p in r['pages'])
    X=[tuple(int(edge(a,q[1])in E)for q in P)for a in A]
    U=[tuple(x-y for x,y in zip(v,X[0]))for v in X[1:]]
    assert any(sum(a[j]*(b[(j+1)%3]*c[(j+2)%3]-b[(j+2)%3]*c[(j+1)%3])
                   for j in range(3))!=0 for a,b,c in it.combinations(U,3))
    return E
def check_apron(r):
    L=r['tiles'];n=r['n']
    assert n==9*len(L)+1
    assert all(len(v)==10 and len(set(v))==10 for v in L)
    assert all(q[1]==p[0]for q,p in zip(L,L[1:]))
    assert set(range(n))=={v for T in L for v in T}
    assert all(set(p)&set(q)==({p[1]}if j==i+1 else set())
               for (i,p),(j,q)in it.combinations(enumerate(L),2))
    E=set.union(*(pairs(q)-{edge(q[0],q[2]),edge(q[1],q[3]),edge(q[4],q[9])}for q in L))
    E|={edge(q[3],r[2])for q,r in zip(L,L[1:])}|{edge(L[0][0],L[0][2])}
    modes=[(*edge(q[4],q[9]),True)for q in L]+[(*edge(L[-1][1],L[-1][3]),True)]
    assert E==set.union(*(es(p)for p in r['pages']))
    return E,modes
def audit(r,src):
    E=verify_pages(r)
    ap,modes=check_apron(r['apron'])
    A=r['apron']['n'];seen=set(range(A))
    src_pairs=src['marked_pairs']
    graph=set(ap)
    for gate in r['gates']:
        M={int(u):v for u,v in gate['map'].items()}
        assert set(M)==set(range(src['n'])) and len(set(M.values()))==len(M)
        a,b=edge(*(M[u]for u in src_pairs[0]))
        assert {a,b}==seen&set(M.values()) and [a,b]==gate['anchor']
        assert (a,b,True)in modes
        modes.remove((a,b,True))
        modes.extend((*edge(*(M[u]for u in q)),False)for q in src_pairs[1:])
        graph|={edge(M[u],M[v])for u,v in check_gate(src)}
        seen|=set(M.values())
    assert E==graph and seen==set(range(r['n']))
    assert modes==[tuple(z)for z in r['signs']]
    W=r['word8'];assert len(W)==r['n'] and set(W)==set(range(8))
    assert all(W[u]!=W[v]for u,v in E)
    if r['accepted_by_SAT'] is not None:assert r['accepted_by_SAT']==2**len(modes)-1
    print(r['n'],len(E),'exact eight;',len(modes),'signed literals;',2**len(modes)-1,'accepted mode patterns')
if __name__=='__main__':
    packet=json.loads(Path(__file__).with_name('certificate.json').read_text())
    for record in packet['assembled']:audit(record,packet['base_gate'])
