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

def join_cycle(C,K):
    return ({edge(u,v) for u,v in combinations(K,2)}
           |{edge(u,v) for u in C for v in K}
           |{edge(v,C[i-1]) for i,v in enumerate(C)})

def rank_nine_source(src,original=False):
    x,y=5,20
    n=src['n']
    if not original: assert src['slot']==[x,y]
    L=set(range(21))-{x,y}; R=set(range(21,n))
    assert set(src['left_private'])==L and set(src['right_private'])==R
    D=edges(src['left'],n); W=edges(src['right'],n)
    F=join_cycle([0,1,2,3,4],[6,7,8,9,10])|join_cycle([11,12,13,14,15],[6,16,17,18,19])
    F=(F-{(6,7),(6,16)})|{(7,16)}
    assert D==F|{edge(v,x if v in {2,6,7,16,17} else y) for v in L}
    # The Hajós body F needs 8: in 7 colours each deleted edge's ends
    # would have to agree, which conflicts with the new edge (7,16).
    # Hence x,y cannot agree in any 8-colouring of D.
    assert all(edge(u,v) in W for u in (x,y) for v in R)
    H={e for e in W if set(e)<=R}
    assert W==H|{edge(u,v) for u in (x,y) for v in R}
    # In each wing H needs at least seven. So x,y have to agree in
    # any 8-colouring, which contradicts the other carrier.
    if original:
        A=sorted({0,1,2,3,4,5,6,9,10,11,12,13,14,15,16,17,18})
        m=dict(zip(A,sorted(R)))
        Y=join_cycle([0,1,2,3,4],[5,6,9,10])|join_cycle([11,12,13,14,15],[5,16,17,18])
        Y=(Y-{(5,6),(5,16)})|{(6,16)}
        assert H=={edge(m[u],m[v]) for u,v in Y}
    else:
        U={v for v in R if all(edge(u,v) in H for u in R-{v})}
        Z=R-U
        if src['wing']=='Sulanke':
            assert len(U)==4 and len(Z)==5
            q={e for e in H if set(e)<=Z}
            assert all(sum(u in e for e in q)==2 for u in Z)
            # A simple 2-regular graph on five vertices is a 5-cycle.
        else:
            assert src['wing']=='Wagner' and len(U)==3 and len(Z)==7
            assert all(any(edge(u,v) in H for u,v in combinations(t,2)) for t in combinations(Z,3))
    return D|W

def check(d):
    E=chart(d)
    src=d.get('source',d)
    original='parts' in d
    if original:src={**src,'n':d['n']}
    K=rank_nine_source(src,original)
    if 'actual_map' not in d:
        assert E==K
        if not original:
            assert not any(v==20 for e in d['pages'][0] if tuple(e) in edges(src['left'],d['n']) for v in e)
            assert not any(v==5 for e in d['pages'][1] if tuple(e) in edges(src['left'],d['n']) for v in e)
    else:
        M=d['actual_map']
        assert len(M)==src['n'] and set(M)==set(range(d['n']))
        x,y=src['slot']
        L={M[u] for u in src['left_private']+[x,y]}
        R={M[u] for u in src['right_private']+[x,y]}
        assert len(L)==len(src['left_private'])+2 and len(R)==len(src['right_private'])+2
        assert sorted(L&R)==d['shared'] and len(L&R)>=3
        K={edge(M[u],M[v]) for u,v in K}
        if 'held' in d:
            u,v=d['held']; e=edge(u,v)
            assert e not in K and e in edges(d['pages'][d['held_page']],d['n'])
            assert (u in L-R and v in R-L) or (v in L-R and u in R-L)
            assert E==K|{e}
            w=d['oldword9']
            assert len(w)==d['n'] and all(0<=c<9 for c in w)
            assert w[u]==w[v] and all(w[a]!=w[b] for a,b in K)
        else:assert E==K
    return d['n'],len(E),len(d.get('shared',[5,20])),d.get('held') is not None

if __name__=='__main__':
    path=Path(__file__).with_name('certificates.json')
    for d in json.loads(path.read_text()):
        print('verified n, m, number shared, held edge:', *check(d))
