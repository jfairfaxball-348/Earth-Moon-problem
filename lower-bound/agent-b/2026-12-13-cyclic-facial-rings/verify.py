#!/usr/bin/env python3
"""Independently replay actual cyclic overlaps, spherical sheets and rank."""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
from base64 import b85decode
from gzip import decompress
import json
from controls import geom,rank8,word
from rotation import edge,edges
P=Path(__file__).resolve().parent

def K(U):
    return set(combinations(sorted(U),2))

def verify(d):
    n=d['n']; E=geom(d); word(d,E,9)
    src=d['source']; old_n=src['n']; O=geom(src)
    word(src,O,9)
    F=dict(d['real_map'])
    assert len(F)==len(d['real_map'])==old_n
    assert set(F)==set(range(old_n)) and set(F.values())==set(range(n))
    M=[dict(a) for a in src['blocks']]
    k=len(M)
    L,R=src['base_joins']
    assert k==d['cycle']>=2
    assert len(L)==len(R)==3 and not set(L)&set(R)
    assert sorted(d['twist'])==list(range(3))
    old_last=[M[-1][u] for u in R]; old_first=[M[0][u] for u in L]
    pairs={frozenset((u,old_first[d['twist'][i]])) for i,u in enumerate(old_last)}
    groups=defaultdict(set)
    for u,v in F.items(): groups[v].add(u)
    assert {frozenset(S) for S in groups.values() if len(S)>1}==pairs
    assert len(pairs)==3 and all(len(S)==2 for S in pairs)
    h=src['hub']
    assert all(h not in S for S in pairs)
    old_seen=set()
    for b,A in enumerate(M):
        assert set(A)==set(range(12)) and len(set(A.values()))==12
        assert h not in A.values()
        if b:
            assert set(A.values())&old_seen=={A[u] for u in L}=={M[b-1][u] for u in R}
        old_seen.update(A.values())
    C=[{F[A[u]] for u in L} for A in M]
    assert len(set.union(*C))==3*k
    assert C[1:]+C[:1]==[{F[A[u]] for u in R}for A in M]
    S=[set(F[u] for u in A.values()) for A in M]
    for i,j in combinations(range(k),2):
        expected=(C[j] if j==i+1 else set())|(C[0] if i==0 and j==k-1 else set())
        assert S[i]&S[j]==expected
    assert set.union(*(K(U) for U in C))<=E
    T={edge(F[u],F[v]) for u,v in O}
    assert E<=T and T-E==edges(d['lost'],n)
    saved=set()
    N=edges(src['stock_base'],12)
    G=src['stock_faces']
    assert len(G)==4 and all(len(g)==3 for g in G) and sorted(sum(G,[]))==list(range(12))
    assert d['protected_blocks'] and len(set(d['protected_blocks']))==len(d['protected_blocks'])
    for b in d['protected_blocks']:
        A=M[b]
        J={edge(F[A[u]],F[A[v]]) for u,v in N}
        assert len(S[b])==12 and F[h] not in S[b] and J<=E
        assert all(J&K(U) for U in combinations(S[b],4))
        saved.update(J)
        slots={t['face']:t for t in src['tracks'] if t['block']==b}
        assert set(slots)==set(range(4))
        for i,t in slots.items():
            chart=src[t['plate']]; V=geom(chart)
            W=dict(t['map']); Q={u:F[v] for u,v in W.items()}
            assert set(Q)==set(range(chart['n'])) and len(set(Q.values()))==len(Q)
            pole=chart['hub']; assert Q[pole]==F[h]
            rim={F[A[u]] for u in G[i]}
            assert {Q[u] for u in chart['base']}==rim
            body=set(Q.values())-{F[h]}
            assert body&S[b]==rim
            assert all(edge(u,F[h]) in E for u in body-rim)
            rank8(body,E)
            J={edge(Q[u],Q[v]) for u,v in V}
            assert J<=E
            saved.update(J)
    assert saved==edges(d['protected_edges'],n)
    # An eight-word uses the pole's hue in every rank-eight plate body.
    # The four disjoint marked faces of a protected block would then supply
    # an independent four in its verified frame, a contradiction.
    print(k,n,len(E),[len(q) for q in d['pages']],d['protected_blocks'],len(T-E))

if __name__=='__main__':
    s=''.join((P/'rings.b85').read_text().split())
    for d in json.loads(decompress(b85decode(s))): verify(d)
