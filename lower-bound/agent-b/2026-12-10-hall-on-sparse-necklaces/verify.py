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

def cset(Q):
    return {edge(*f)for f in it.combinations(Q,2)}

def inspect_donor(m,E):
    rows=m['tiles'];off=m['off'];n=m['n']
    N=len(rows);rv=[q[1]for q in rows]
    assert len({tuple(q)for q in rows})==N
    assert N>=4 and 1<off<N-1 and rv[0]==rv[off] and len(set(rv))==N-1
    assert all(len(q)==8 and len(set(q))==8 and q[0]==rv[(i-1)%N]for i,q in enumerate(rows))
    assert len({v for q in rows for v in q[2:]})==6*N
    assert not set(rv)&{v for q in rows for v in q[2:]}
    assert {v for q in rows for v in q}==set(range(n))
    inside=set.union(*(cset(q)-{edge(q[0],q[2]),edge(q[1],q[3])}for q in rows))
    seam={edge(q[3],rows[(i+1)%N][2])for i,q in enumerate(rows)}
    extra={edge(rows[0][3],rows[off][3]),edge(rows[1][2],rows[(off+1)%N][2])}
    assert E==inside|seam|extra

def inspect(case,donors):
    E=verify_pages(case);n=case['n'];offset=0;S=[]
    for j in case['sources']:
        m=donors[j];size=m['n'];Q=set(range(offset,offset+size))
        inspect_donor(m,{edge(u-offset,v-offset)for u,v in E if {u,v}<=Q})
        S.append(Q);offset+=size
    assert len(S)==2 and not any((u,v)in E for u,v in it.product(*S))
    H=set(case['authority']);assert H==set(range(offset,n)) and len(H)==7 and cset(H)<=E
    P,Q=map(set,case['old_ports'])
    assert P<=S[0] and Q<=S[1] and len(P)==len(Q)==3 and cset(P)|cset(Q)<=E
    degree=[]
    for u in H:
        N={v for v in range(offset)if edge(u,v)in E}
        assert N in (P,Q)
        degree.append(N==P)
    assert 2<=sum(degree)<=5
    w=case['word8'];assert len(w)==n and set(w)==set(range(8))
    assert all(w[u]!=w[v]for u,v in E)
    print('A donor sizes',*[len(t)for t in S],'assembly',n,len(E),'page edges',list(map(len,case['pages'])),'exact eight')

if __name__=='__main__':
    d=json.loads(Path(__file__).with_name('certificate.json').read_text())
    for g in d['assemblies']:inspect(g,d['donors'])
