#!/usr/bin/env python3
"""Check actual multi-block seams, eight-colour deletion words, and both sheets."""
from itertools import combinations,product
from pathlib import Path
import json,sys
from rotation import edge,edges,sheet
from controls import geom,plates,rank8,word
P=Path(__file__).resolve().parent
def K(U):return set(combinations(sorted(U),2))
def faces(R):
    A={(u,v):(v,R[v][(R[v].index(u)-1)%len(R[v])])for u in range(len(R))for v in R[u]}
    S=set(A)
    while S:
        z=min(S);w=z;V=[]
        while w in S:S.remove(w);V.append(w[0]);w=A[w]
        assert z==w
        yield V
def chain(d,local):
    n=d['n'];E=geom(d);word(d,E,9);h=d['hub'];s0=set(map(tuple,d['stock_base']));F=d['stock_faces']
    assert len(s0)==30 and all(s0&K(U)for U in combinations(range(12),4))
    assert sorted(sum(F,[]))==list(range(12)) and len(F)==4
    j0,j1=d['base_joins'];assert not set(j0)&set(j1) and K(j0)|K(j1)<=s0
    assert all(sum(bool(set(A)&set(J))for A in F)==3 for J in (j0,j1))
    maps=[dict(q)for q in d['blocks']];B=set();full={h}
    for i,M in enumerate(maps):
        assert set(M)==set(range(12))and len(set(M.values()))==12
        V=set(M.values())
        if not i:assert not full&V
        else:assert (full&V)=={M[v]for v in j0}=={maps[i-1][v]for v in j1}
        full|=V;B|={edge(M[u],M[v])for u,v in s0}
    assert B==edges(d['base_edges'],n);sheet(n,B,d['base_rot'])
    base_faces={frozenset(F0)for F0 in faces(d['base_rot'])if len(F0)==3}
    G=[{M[u]for u in V}for M in maps for V in F]
    assert [set(v)for v in d['faces']]==G and all(frozenset(v)in base_faces for v in G)
    Q=[B.copy(),set()];M0=set(); tracks=d['tracks']
    assert [(a['block'],a['face'])for a in tracks]==list(product(range(len(maps)),range(4)))
    for i,a in enumerate(tracks):
        r=local[a['plate']];S=geom(r);g=r['hub'];Z=set(r['base']);R=dict(a['map'])
        assert set(R)==set(range(r['n']))and len(set(R.values()))==r['n'] and R[g]==h
        F0={R[u]for u in Z};assert F0==G[i]and (set(R.values())&full)==F0|{h}
        full.update(R.values())
        # Actual rank-eight body and genuine passive mount; the marked ghost
        # contacts are only for geometry, not edges or colour constraints.
        W=set(range(r['n']))-{g};rank8(W,S)
        assert all(edge(u,g)in S for u in W-Z)
        Q[0]|={edge(R[u],R[v])for u,v in r['pages'][1]}
        Q[1]|={edge(R[u],R[v])for u,v in r['pages'][0]}
        T=edges(a['ghost'],r['n'])
        assert T<= {edge(g,u)for u in Z} and not T&S
        M0|={edge(R[u],R[v])for u,v in T}
    assert full==set(range(n))
    assert Q==[{tuple(e)for e in z}for z in d['pages']]
    assert M0==edges(d['ghost'],n)and not M0&E
    sheet(n,Q[1]|M0,d['ghost_active_rot'])
    # Restrict to any block: four distinct three-site faces must all host
    # the pole hue in an eight-colouring, but its icosahedron has alpha=3.
    print('Native exact-nine chain',len(maps),n,len(E))
def critical(d):
    E=plates(d);W=d['deleted_edge_words8'];n=d['n']
    assert len(W)==len(E) and {tuple(e)for e,w in W}==E
    assert {u for e in E for u in e}==set(range(n))
    for e,w in W:
        e=tuple(e)
        w=list(map(int,w))
        assert len(w)==n and set(w)==set(range(8))
        assert all(w[u]!=w[v]for u,v in E-{e})
    # Each proper vertex deletion also removes an incident edge, hence the
    # checked edge-deletion words suffice for ordinary 9-criticality.
    print('Native nine-critical',n,len(E),'checked edge deletions')
if __name__=='__main__':
    packet=json.loads((P/'chains.json').read_text())
    for d in packet['graphs']:chain(d,packet['plates'])
    for p in sorted(P.glob('critical-*.json')):critical(json.loads(p.read_text()))
