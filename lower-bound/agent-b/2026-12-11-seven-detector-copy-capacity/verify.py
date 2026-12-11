#!/usr/bin/env python3
"""Replay the old rank-nine body, open cover copy, and real detector conflicts."""
import itertools as I,json
from pathlib import Path
from rotation_replay import edge,verify_pages
from exhaustive_eight import try8

def word(w,n,E):
    assert len(w)==n and all(type(c)is int and 0<=c<9 for c in w)
    assert all(w[u]!=w[v]for u,v in E)

def copy(d):
    q=d['source'];p=verify_pages(q);G=verify_pages(d)
    a,*g=d['guards'];x=d['x'];k=d['passive'];guards=[a]+g
    if len(guards)==3:
        A=set(range(20));F=verify_pages(q['body'])
        ok,_=try8(20,F,q['body']['clique']);assert not ok
        assert q['terminal']==guards and x in q['outlets'] and k==1
    else:
        assert len(guards)==2 and set(guards)==set(q['terminals'])
        A=set(range(12));F={e for e in p if set(e)<=A}
        C=set(I.combinations(sorted(A),2))-F;sites={u for e in C for u in e}
        assert len(F)==56 and len(sites)==7 and not any(set(I.combinations(T,2))<=C for T in I.combinations(sorted(sites),3))
        # Independent classes have size at most two on a seven-site support,
        # so the 12-site body cannot save more than three hues.
    j,f=d['deleted'];assert j in (0,1) and tuple(f)==edge(x,a)
    assert edge(x,a) in p and G==p-{edge(x,a)} and F=={e for e in G if set(e)<=A}
    assert {u for u,v in G if u in A and v in guards}==A-{x}
    assert all(a not in f for f in d['pages'][k])
    word(d['quiet'],d['n'],G);word(d['live'],d['n'],G)
    assert len({d['quiet'][v] for v in guards+[x]})==1
    assert d['live'][x]!=d['live'][a]
    # A common guard hue would be missing everywhere else on the rank-nine body.
    return G

def composite(q,d,mask_edges):
    E=verify_pages(q);F=verify_pages(d);M=q['mounts'];N=len(M);a,*g=d['guards'];guards=[a]+g;x=d['x']
    assert len({z for L in M for z in L})==q['n']==1+(d['n']-1)*N
    assert all(len(L)==d['n'] and len(set(L))==d['n'] and L[x]==0 for L in M)
    assert all(set(A)&set(B)=={0}for A,B in I.combinations(M,2))
    links={edge(M[i][a],M[j][a])for i,j in mask_edges}
    assert E==links|{edge(L[u],L[v])for L in M for u,v in F}
    result=set()
    for m,w in q['words'].items():
        m=int(m);assert m not in result;result.add(m);word(w,q['n'],E)
        mask=sum(1<<i for i,L in enumerate(M)if len({w[L[v]]for v in guards})==1)
        assert m==mask
    assert result=={m for m in range(1<<N)if not any(m>>i&1 and m>>j&1 for i,j in mask_edges)}
    if N==2:
        b0=tuple(q['reserve']);assert b0 in links
        w=q['before'];word(w,q['n'],E-{b0});assert w[b0[0]]==w[b0[1]]
        assert all(all(w[L[v]]==w[0]for v in guards)for L in M)
    print(f'{N} clauses: {q["n"]}/{len(E)} with {len(result)} verified allowed modes')

def main():
    d=json.loads(Path(__file__).with_name('certificate.json').read_text())
    q=d['copy'];A=copy(q)
    a=q['guards'][0];x=q['x'];e=edge(a,x);j=q['passive']
    Z=verify_pages(q['with_ghost'])
    assert Z==A|{e} and list(e) in q['with_ghost']['pages'][1-j]
    assert all(a not in f for f in q['with_ghost']['pages'][j])
    H=d['clique'];E=verify_pages(H);assert H['n']==92 and len(E)==490
    assert H['comparison_hub']==7
    mask=[set(map(tuple,p))for p in H['comparison_pages']]
    assert not mask[0]&mask[1] and set.union(*mask)==set(I.combinations(range(7),2))
    D=[M[a]for M in H['mounts']]
    for k in (0,1):
        assert {edge(D[u],D[v])for u,v in mask[k]}<=set(map(tuple,H['pages'][k]))
    composite(H,q,set(I.combinations(range(7),2)))
    print('Verified active temporary edge and actual 7-detector clique')
if __name__=='__main__':main()
