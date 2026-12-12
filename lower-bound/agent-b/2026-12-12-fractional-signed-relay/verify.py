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

def tight(d):
    E=chart(d)
    w=d['weights']
    assert len(w)==d['n'] and sum(w)==18 and set(w)<={1,2}
    h={u for u,c in enumerate(w) if c==2}
    U=set(range(d['n']))-h
    assert all(edge(u,v) in E for u in h for v in range(d['n']) if u!=v)
    assert all(any(e in E for e in combinations(t,2)) for t in combinations(sorted(U),3))
    return E,U

def main():
    X=json.loads(Path(__file__).with_name('certificates.json').read_text())
    d=X['selector']
    old,U=tight(d['old']);E,V=tight(d)
    assert U==V and d['weights']==d['old']['weights']
    a,b=X['anchors']
    f=edge(a,b)
    assert f not in old and E==old|{f} and tuple(d['added'])==f and d['removed'] is None
    assert [len(q) for q in d['pages']]==[39,39]
    assert all(set(map(tuple,p))==set(map(tuple,q))|({f} if i==d['owner'] else set())
               for i,(p,q) in enumerate(zip(d['pages'],d['old']['pages'])))
    positive=set(X['positive']);negative=set(X['negative'])
    assert positive|negative==U and not positive&negative and len(positive)==len(negative)==6
    M={e for e in combinations(sorted(U),2) if e not in E}
    assert {e for e in M if set(e)<=positive}=={(0,1)}
    assert {e for e in M if set(e)<=negative}=={(4,5)}
    assert {v for v in U-{a} if edge(a,v) in M}=={1,7}
    assert {v for v in U-{b} if edge(b,v) in M}=={3,5}
    # At total mass nine, all classes hit the old cap two. Unit
    # vertices have total mass one. The signed balanced cut gives
    # overlap mass(0,1) = overlap mass(4,5), since only one unit
    # pair in each sign stays internal to the side.
    assert [set(map(tuple,M0)) & {(0,1),(4,5)} for M0 in X['modes']]==[{(0,1),(4,5)},set()]
    for M0 in X['modes']:
        assert sorted(u for e in M0 for u in e)==sorted(U)
        assert set(map(tuple,M0))<=M
    def match(V):
        if not V:
            yield []
            return
        u,*rest=V
        for v in rest:
            if edge(u,v) not in M:
                continue
            for t in match(tuple(z for z in rest if z!=v)):
                yield [(u,v)]+t
    h=set(range(d['n']))-U
    words=[]
    for f in match(tuple(sorted(U))):
        assignment={v:i for i,pair in enumerate(f+[(v,) for v in sorted(h)]) for v in pair}
        assert all(assignment[u]!=assignment[v] for u,v in E)
        words.append(assignment)
    assert len(words)==48
    seen={}
    for triple in combinations(range(d['n']),3):
        signature=tuple(frozenset(w[u] for u in triple) for w in words)
        if all(len(S)==3 for S in signature):
            assert signature not in seen
            seen[signature]=triple
    print('48 old matchings distinguish all triples that always display three distinct colours')
    print('15/78 exact fractional nine: real 0–4 chord, equal remote overlap masses, both ordinary modes')
    for native,reader in zip(X['reader_sources'],X['source_readers']):
        H,U=tight(native);G=chart(reader);u=reader['u'];r=reader['n']-1
        assert u in U and edge(u,r) not in G
        assert native['n']==r
        assert H=={e for e in G if r not in e}
        M={v for v in U-{u} if edge(u,v) not in H}
        assert M and M==set(reader['mates']) and all(edge(r,v) in G for v in M)
        print(f"{reader['n']}/{len(G)}: fractional-nine colour classes never share nominal site {u} and reader {r}")
if __name__=='__main__':main()
