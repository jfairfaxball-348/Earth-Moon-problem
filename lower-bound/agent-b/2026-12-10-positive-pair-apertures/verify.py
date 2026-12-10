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

def bits(w,pairs):
    return tuple(int(w[a]==w[b])for a,b in pairs)
def run(r):
    E=verify_pages(r);n=r['n'];R=r['rim'];K=set(range(n))-set(R)
    assert len(K)==6 and n in (10,11) and len(R)==n-6
    Q=set(it.combinations(sorted(K),2))|{edge(a,b)for a,b in it.product(K,R)}|{edge(a,b)for a,b in zip(R,R[1:]+R[:1])}
    assert E==Q
    X=[tuple(f)for f in r['marks']]
    for a,b in X:assert a in R and b in R and edge(a,b)not in E
    words=set()
    for w in it.product(range(3),repeat=len(R)):
        a={u:c for u,c in zip(R,w)}
        if all(a[u]!=a[v]for u,v in zip(R,R[1:]+R[:1])):
            words.add(tuple(int(a[u]==a[v])for u,v in X))
    assert words==({(1,0),(0,1),(1,1)}if n==10 else {(1,0,0),(0,1,0),(1,1,0),(0,0,1)})
    print('native rim',n,len(E),list(map(len,r['pages'])),sorted(words))
if __name__=='__main__':
    p=json.loads(Path(__file__).with_name('certificate.json').read_text())
    for r in p:run(r)
