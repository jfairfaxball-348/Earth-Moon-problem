#!/usr/bin/env python3
"""Verify finite simple graphs, explicit spherical sheets, and exact rank nine."""
from itertools import combinations
import json
from pathlib import Path

def edge(u,v):
    assert u != v
    return tuple(sorted((u,v)))

def edges(rows,n):
    e = {edge(u,v) for u,v in rows}
    assert len(e) == len(rows) and all(0<=u<v<n for u,v in e)
    return e

def sheet(n,E,R):
    assert len(R)==n
    A=[set() for _ in range(n)]
    for u,v in E:
        A[u].add(v); A[v].add(u)
    assert all(set(r)==A[i] and len(r)==len(A[i]) for i,r in enumerate(R))
    f={(j,i):(i,r[t-1]) for i,r in enumerate(R) for t,j in enumerate(r)}
    done=set()
    faces=[]
    for d in f:
        if d in done:continue
        z=d
        while z not in done:
            done.add(z); z=f[z]
        assert z==d
        faces.append(d[0])
    left=set(range(n))
    while left:
        V={min(left)}
        stack=list(V)
        while stack:
            v=stack.pop()
            for u in A[v]-V:
                V.add(u); stack.append(u)
        left-=V
        m=sum(len(A[u]) for u in V)//2
        if m:assert len(V)-m+sum(u in V for u in faces)==2

def chart(d):
    n=d['n']
    Q=[edges(p,n) for p in d['pages']]
    assert len(Q)==len(d['rot'])==2 and not Q[0]&Q[1]
    for q,r in zip(Q,d['rot']):sheet(n,q,r)
    E=Q[0]|Q[1]
    w=d['word9']
    assert len(w)==n and all(0<=c<9 for c in w)
    assert all(w[u]!=w[v] for u,v in E)
    return E

def components(V,E):
    todo=set(V);A={u:set()for u in V}
    for u,v in E:
        if u in V and v in V:A[u].add(v);A[v].add(u)
    while todo:
        z={min(todo)};q=list(z)
        for u in q:
            for v in A[u]-z:z.add(v);q.append(v)
        todo-=z
        yield z

def subdivision(E):
    E=set(E)
    while True:
        U={u for e in E for u in e}
        d=next((u for u in sorted(U) if sum(u in e for e in E)==2),None)
        if d is None:break
        X={e for e in E if d in e}
        a,b=sorted({u for e in X for u in e}-{d})
        f=(a,b)
        assert f not in E
        E=(E-X)|{f}
    U={u for e in E for u in e}
    if len(U)==5:
        assert E==set(combinations(sorted(U),2))
    else:
        assert len(U)==6
        a=min(U);R={v for v in U-{a}if edge(a,v) in E}
        assert len(R)==3
        assert E=={edge(u,v)for u in U-R for v in R}

def main():
    d=json.loads(Path(__file__).with_name('certificates.json').read_text());p=d['palette']
    E=chart(p);Q=[edges(q,12)for q in p['pages']];T=set(p['tips']);V=set(range(12));assert T=={0,1,8}
    need=set()
    for w in combinations(sorted(V-T),3):
        S=T|set(w)
        if sum(set(e)<=S for e in E)<5:continue
        need.add(w)
    assert len(d['cases'])==len(need) and {tuple(z['support'])for z in d['cases']}==need
    for z in d['cases']:
        S=T|set(z['support']);p=Q[z['sheet']];K=set(z['component'])
        assert K in list(components(V-S,p))
        H={e for e in p if set(e)&K}
        A={u for e in H for u in e}&S
        assert sorted(A)==z['actual_ports']
        F=edges(z['forbidden'],13)
        assert F<=H|{edge(u,12)for u in A}
        subdivision(F)
    print('all',len(need),'Euler-eligible three-support sets fail the stock palette aperture')
if __name__=='__main__':main()
