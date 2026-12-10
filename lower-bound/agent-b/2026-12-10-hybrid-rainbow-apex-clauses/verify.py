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
def attach(old,src,V,z,output):
    M={int(key):v for key,v in z['map'].items()}
    start=src['marked_pairs'][0]
    assert set(M)==set(range(13)) and len(set(M.values()))==13
    wanted=tuple(z['anchor'] if 'anchor'in z else z['input'])
    assert edge(M[start[0]],M[start[1]])==edge(*wanted)
    shared=set(M.values())&V
    assert shared==set(wanted)
    assert all(start[1]not in component(src['n'],es(p),start[0])for p in src['pages'])
    V.update(M.values())
    old.update(edge(M[u],M[v]) for p in src['pages']for u,v in p)
    output.extend(edge(M[u],M[v]) for u,v in src['marked_pairs'][1:])
def inspect_shared(record,src):
    E=verify_pages(record);base=record['original'];old=verify_pages(base)
    n=17;V=set(range(n));Q=[set(range(8)),{0,*range(8,15)}];holes=base['holes']
    body=(pairs(Q[0])-{(0,2),(1,3)}) | (pairs(Q[1])-{(0,9)}) | {(2,9)}
    contacts={(u,a)for u in range(15)if u not in holes for a in (15,16)}
    assert old==body|contacts|{(15,16)}
    qs=record['source_typed_positive']
    assert es(qs)=={edge(h,x)for h,x in it.product(holes,(15,16))}|{(1,3)}
    seen=set()
    for k,w in record['source_singles']:
        assert len(w)==n and set(w)<=set(range(9)) and all(w[u]!=w[v]for u,v in old)
        assert [i for i,(u,v)in enumerate(qs)if w[u]==w[v]]==[k]
        seen.add(k)
    assert seen==set(range(5))
    out=[]
    for q,z in zip(qs,record['glues'],strict=True):
        assert edge(*q)==edge(*z['anchor'])
        attach(old,src,V,z,out)
    assert out==[edge(*p)for p in record['negative_output']] and old==E
    assert V==set(range(record['n'])) and record['n']==72 and len(E)==306
    w=record['word8'];assert len(w)==72 and set(w)<=set(range(8)) and all(w[u]!=w[v]for u,v in E)
    print('72/306 exact eight, 1023 of 1024 equality patterns in nine')
def inspect_rail(record,src):
    E=verify_pages(record);A=record['A'];base=verify_pages(A)
    R=A['ref'];X=A['apex'];P=A['P']
    assert set(R)|set(X)|set(P)==set(range(11)) and [len(R),len(X),len(P)]==[5,2,4]
    assert base=={edge(*X)}|{edge(a,b)for a,b in it.product(X,P)}|{edge(a,b)for a,b in zip(P,P[1:])}|{edge(a,b)for a,b in it.product(R,X+P)}
    V=set(range(11));out=[]
    for i,z in enumerate(record['glues']):
        assert edge(*z['input'])==edge(P[i],P[i+2])
        attach(base,src,V,z,out)
    assert base==E and V==set(range(33)) and len(E)==132
    assert out==[edge(*p)for group in record['arms']for p in group]
    w=record['word'];assert len(w)==33 and set(w)<=set(range(7)) and all(w[u]!=w[v]for u,v in E)
    print('33/132 exact seven; rainbow gates two independent nine-colour NAND conditions')
if __name__=='__main__':
    packet=json.loads(Path(__file__).with_name('certificate.json').read_text())
    g=packet['H'];check_gate(g)
    for z in packet['shared']:inspect_shared(z,g)
    for z in packet['rails']:inspect_rail(z,g)
