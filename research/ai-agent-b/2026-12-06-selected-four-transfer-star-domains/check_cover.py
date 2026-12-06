"""Independently certify all-embedding maximal old cofaces and one-star palettes."""
import argparse,collections,gzip,itertools,json
from pathlib import Path
import networkx as nx
def pairs(S):return itertools.combinations(S,2)
def bits(m,n):return [u for u in range(n) if (m>>u)&1]
def subdivision(E):
    A=collections.defaultdict(set)
    for u,v in E:A[u].add(v);A[v].add(u)
    B={u for u,N in A.items() if len(N)!=2}
    assert len(B) in (5,6)
    deg=4 if len(B)==5 else 3
    assert all(len(A[u])==deg for u in B)
    reduced=set();walked=set()
    def edge(u,v):return (u,v) if u<v else (v,u)
    for u in B:
        for v in A[u]:
            e=edge(u,v)
            if e in walked:continue
            walked.add(e)
            u0,v0=u,v
            while v0 not in B:
                (v1,)=A[v0]-{u0}
                e=edge(v0,v1)
                assert e not in walked
                walked.add(e);u0,v0=v0,v1
            assert u!=v0 and edge(u,v0) not in reduced
            reduced.add(edge(u,v0))
    assert walked==set(E)
    if len(B)==5:assert len(reduced)==10
    else:
        G=nx.Graph();G.add_nodes_from(B);G.add_edges_from(reduced)
        assert len(reduced)==9 and nx.is_bipartite(G)
def clique_masks(C,n):
    # Bron-Kerbosch pivot with bitsets, independent of native planarity.
    N=[0]*n
    for u,v in C:N[u]|=1<<v;N[v]|=1<<u
    def scan(C0,P,X):
        if not P and not X:
            yield C0;return
        u=max(bits(P|X,n),key=lambda u:(P&N[u]).bit_count())
        for v in bits(P&~N[u],n):
            j=1<<v
            yield from scan(C0|j,P&N[v],X&N[v])
            P^=j;X|=j
    yield from scan(0,(1<<n)-1,0)
def main():
    p=argparse.ArgumentParser();p.add_argument('archive',type=Path);a=p.parse_args()
    z=json.loads(gzip.decompress(a.archive.read_bytes()));n=z['root']['n'];assert n==38
    assert z['state'] in ('complete','partial') and not any(r['unknown'] for r in z['rows'])
    Q=[set(map(tuple,z['root'][f'edges_part{i}'])) for i in (1,2)]
    U=set.union(*Q);assert not Q[0]&Q[1] and len(U)==193
    I=sorted(U);id0={e:i for i,e in enumerate(I)}
    base=z['root_colour'];assert len(base)==n and set(base)<=set(range(9)) and all(base[u]!=base[v] for u,v in U)
    O={tuple(e):A for e,A in z['pair_obstructions']}
    assert len(O)==len(z['pair_obstructions'])
    for e,OS in O.items():
        assert 0<=e[0]<e[1]<n
        for M in OS:
            assert type(M)==int and 0<M<1<<len(I)
            W={I[k] for k in bits(M,len(I))}
            assert e not in W;subdivision(W|{e})
    stars=z['star_obstructions']
    for X,M in stars:
        assert type(X)==type(M)==int and 0<X<1<<n and 0<M<1<<len(I)
        subdivision({I[k] for k in bits(M,len(I))}|{(u,n) for u in bits(X,n)})
    scopes=[];total=collections.Counter()
    for ix,H in enumerate(z['support_pages']):
        E=set(map(tuple,H['edges']))
        assert E<=U
        a0=sum(1<<id0[e] for e in E)
        good=set(H['support_masks'])
        C={e for X in good for e in pairs(bits(X,n))}
        N=set(itertools.combinations(range(n),2))
        assert C<=N
        for e in N-C:
            assert any(M&a0==M for M in O[e])
        masks=set(clique_masks(C,n));ids=H['negative_certificate_ids']
        assert len(ids)==len(set(ids))
        assert all(type(k)==int and 0<=k<len(stars) for k in ids)
        bad={stars[k][0] for k in ids}
        assert all(stars[k][1]&a0==stars[k][1] for k in ids)
        assert all(0<X<1<<n for X in good|bad)
        seen=set()
        def covered(X):
            if X in seen:return
            seen.add(X)
            if any(X&Y==X for Y in good):return
            K=next((Y for Y in bad if Y&X==Y),0)
            assert K
            for u in bits(K,n):covered(X^(1<<u))
        for X in masks:covered(X)
        scopes.append((E,good))
        total['pages']+=1;total['supports']+=len(good);total['certified-star-cuts']+=len(bad)
        if ix%25==24:print('verified pages',ix+1,flush=True)
    seen=set();V=set()
    for i,r in enumerate(z['rows']):
        assert i==r['id']
        M=r['moves'];key=tuple(sorted((j,*e) for j,e in M))
        assert key not in seen and len(M)<=4;seen.add(key)
        Q1=[E.copy() for E in Q]
        for j,e0 in M:
            e=tuple(e0);Q1[j].remove(e);Q1[1-j].add(e)
        A,B=[scopes[k] for k in r['pages']]
        assert [A[0],B[0]]==Q1
        for x,y in itertools.product(A[1],B[1]):
            total['pairs']+=1
            z0=x|y
            if z0.bit_count()<9:continue
            total['high']+=1
            V.add(z0)
    assert len(V)==z['distinct_high_supports']
    bases=z['palette_basis']
    D=[]
    for c in bases:
        assert len(c)==n and set(c)<=set(range(9)) and all(c[u]!=c[v] for u,v in U)
        D.append([sum(1<<i for i,v in enumerate(c) if v==j) for j in range(9)])
    assert all(any(any(k&mask==0 for k in C) for C in D) for mask in V)
    print('independent pair subdivision certificates',sum(map(len,O.values())),'star subdivision certificates',len(stars),flush=True)
    print('verified splits',len(z['rows']),dict(total),'distinct high support unions',len(V),flush=True)
if __name__=='__main__':main()
