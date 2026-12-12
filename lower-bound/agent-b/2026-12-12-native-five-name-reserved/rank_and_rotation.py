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

def clique(n):
    return set(combinations(range(n),2))

def sulanke(E):
    F=clique(11)-E
    U={v for f in F for v in f}
    assert E<=clique(11) and len(U)==len(F)==5
    assert all(sum(u in f for f in F)==2 for u in U)
    # The five missing edges form C5. Its complement is itself C5.
    # Thus the graph K6 joined to C5 needs nine colours.

def donor(d):
    H=set.union(*(set(map(tuple,q))for q in d['base_pages']))
    sulanke(H);U=set(range(11))
    for s in d['steps']:
        f=tuple(s['old_edge']);g=tuple(s['local_gap'])
        Q=set.union(*(set(map(tuple,q))for q in s['local_pages']))
        assert f in H and g not in Q
        n=s['local_order']
        if n==9:
            assert Q|{g}==clique(9)
        else:
            assert n==11
            sulanke(Q|{g})
        M=dict(s['new_map']);V=set(M.values())
        assert set(M)==set(range(n)) and len(V)==n
        x,=U&V
        assert x in f and x in {M[v]for v in g}
        a,=set(f)-{x};b,={M[v]for v in g}-{x}
        assert edge(a,b)==tuple(s['bridge'])
        H=(H-{f})|{edge(M[u],M[v])for u,v in Q}|{edge(a,b)}
        U|=V
        # Any eight-colouring would identify the ends of each deleted
        # edge. The two far ends are now joined, contradiction.
    assert U==set(range(29)) and len(H)==134
    assert H==edges(d['edges_part1']+d['edges_part2'],29)
    return H

def main():
    X=json.loads(Path(__file__).with_name('certificates.json').read_text())
    H=donor(X['donor'])
    for d in X['charts']:
        E=chart(d)
        assert d['n']==32 and len(E)==163
        T=d['tips'];f=d['palette_heads']
        assert T==[29,30,31] and len(f)==29 and set(f)==set(T)
        assert E==H|{edge(u,v)for u,v in enumerate(f)}
        W=d['word9'];assert len({W[v]for v in T})>=2
        # If the heads were all equal, their common hue would be
        # absent from the entire old 29-site rank-nine donor.
        if 'patterns9' in d:
            assert [p for p,w in d['patterns9']]==[[0,0,0],[0,0,1],[0,1,0],[0,1,1],[0,1,2]]
            assert d['patterns9'][0][1] is None
            for p,w in d['patterns9'][1:]:
                assert len(w)==32 and all(0<=c<9 for c in w)
                assert all(w[a]!=w[b]for a,b in E)
                assert [w[u]for u in T]==p
        print('32/163 exact nine, genuinely nonconstant heads:',*[f.count(a)for a in T], 'sphere layers',*[len(q)for q in d['pages']])
if __name__=='__main__':
    main()
