"""Colour capacity and detached obstruction replay; Python standard library."""
from itertools import combinations,product
from pathlib import Path
import json
def e(a,b):return tuple(sorted((a,b)))
def K(V):return set(combinations(sorted(V),2))
def edges(Q):return set(map(tuple,Q))
def main():
    D=json.loads((Path(__file__).parent/'certificate.json').read_text())
    n=D['n'];E=edges(D['edges']);O=edges(D['frame']);H=edges(D['body']);G=edges(D['reference_spokes'])
    refs=D['refs'];A=[{int(k):v for k,v in m.items()}for m in D['lobes']]
    assert E==O|H|G and n==63 and len(E)==361 and len(O)==260
    assert len(refs)==4 and set(refs)=={M[6]for M in A}
    assert K(range(8))<=O and not K(refs)&O
    assert set(range(48))==set.union(*(set(M.values())for M in A))
    for M in A:
        U=set(M.values());r=M[6];a,b=M[2],M[8];F=O&K(U)
        assert len(U)==12 and F&K({r,a,b})=={e(a,b)} and len(F)==59
        B=U-{r};Q={x for x in B if all(e(x,y)in F for y in B-{x})};S=B-Q
        assert len(B)==11 and len(Q)==6 and len(S)==5 and all(sum(e(x,y)in F for y in S-{x})==2 for x in S)
        assert {e(r,x)for x in B-{a,b}}<=F
    L=set(range(48,55));R=set(range(55,63));W=L|R
    assert K(L)|K(R)<=H
    masks=D['masks'];assert len(masks)==len(W) and all(0<a<16 for a in masks)
    for j,r in enumerate(refs):
        U={x for x in W if masks[x-48]>>j&1}
        assert K(U)<=H and all((e(x,r)in G)==(x not in U)for x in W)
    assert len(H|G)==101 and len(W|set(refs))==19
    N={v:{u for u in range(n)if e(u,v)in E}for v in range(n)}
    def contains(U,k):
        while len(U)>=k:
            u=min(U);U=U-{u}
            if k==1 or contains(U&N[u],k-1):return True
        return False
    assert not contains(set(range(n)),9)
    w=D['word10'];assert len(w)==n and set(w)==set(range(10)) and all(w[a]!=w[b]for a,b in E)
    print('Verified 63/361 exact-ten label data. Detached local edges 101 exceed the component-aware cap 87.')
if __name__=='__main__':main()
