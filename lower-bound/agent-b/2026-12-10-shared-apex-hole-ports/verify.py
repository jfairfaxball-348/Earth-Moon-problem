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

A=set(range(8));B={0,*range(8,15)};XY=(15,16);outer=(1,3)
def c(V):
    return {edge(*p)for p in it.combinations(V,2)}
def es(L):
    return {edge(*p)for p in L}
def body():
    return (c(A)-{(0,2)}) | (c(B)-{(0,9)}) | {(2,9)}
def boundary(m,BITS,holes):
    a,b=m['apex'] if 'apex'in m and isinstance(m['apex'],list) else XY
    for bits,w in BITS:
        v=[int(w[h] in (w[a],w[b]))for h in holes]
        if 'restored' in m:v.append(int(w[outer[0]]==w[outer[1]]))
        assert bits==v and set(w)<=set(range(9)) and len(w)==17
        assert all(w[x]!=w[y]for x,y in es(m['pages'][0])|es(m['pages'][1]))
    assert {tuple(b)for b,w in BITS}==set(it.product(range(2),repeat=3))-{(0,0,0)}
def module(J,label):
    z=J['source'];E=verify_pages(z)
    H=z.get('hole_set',z.get('holes'))
    Q=body() if label==3 else body()-{outer}
    assert E==Q|{XY}|{edge(a,v)for a,v in it.product(XY,range(15))if v not in H}
    assert len(E)==(80 if label==3 else 81)
    known=c((B-set(H))|set(XY))-{(0,9)}
    assert len(B-set(H))==7
    assert all(edge(*e)in known for e in it.combinations((B-set(H)-{0})|set(XY),2))
    w=z['word8']
    assert len(w)==17 and set(w)==set(range(8)) and all(w[u]!=w[v]for u,v in E)
    boundary(z,J['modes'],H)
    print('native',z['n'],len(E),'/ proper nine boundaries 7 of 8')
def target(z):
    n=z['n'];E=es(z['edges']);ap=z['apices'];H=z['holes'];core=z['core_bodies']
    assert n==47 and len(H)==len(core)==3 and ap==[45,46]
    old=set()
    for i,L in enumerate(core):
        m=lambda v:15*i+v
        assert es(L)=={edge(m(a),m(b))for a,b in body()}
        assert len(H[i])in (2,3) and set(H[i])<=set(range(i*15,i*15+15))
        old|=es(L)|{edge(a,v)for a,v in it.product(ap,range(i*15,i*15+15))if v not in H[i]}
    F=old|{edge(*ap)}|{edge(u,v)for X,Y in it.combinations(H,2)for u,v in it.product(X,Y)}
    assert E==F and len(E) in (256,265)
    w=z['word10'];assert len(w)==n and set(w)==set(range(10)) and all(w[u]!=w[v]for u,v in E)
    print('abstract exact ten:',n,len(E),'no planar split claimed')
if __name__=='__main__':
    d=json.loads(Path(__file__).with_name('certificate.json').read_text())
    for k in (2,3):
        for w in d['native_'+str(k)]:module(w,k)
    for z in d['exact_ten']:target(z)
