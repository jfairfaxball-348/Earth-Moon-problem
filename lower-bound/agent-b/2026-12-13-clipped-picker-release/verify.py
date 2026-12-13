#!/usr/bin/env python3
"""Independent literal replay of Agent A's picker obstruction and a native release."""
from itertools import combinations,product
from pathlib import Path
from base64 import b85decode
from gzip import decompress
from controls import geom
from rotation import edge,edges
import json
P=Path(__file__).resolve().parent
def K(U):return set(combinations(sorted(U),2))
def parts(V,E):
    Q={u:set()for u in V}
    for a,b in E:Q[a].add(b);Q[b].add(a)
    V=set(V);out=[]
    while V:
        u=min(V);W={u};S=[u];V.remove(u)
        for v in S:
            for j in Q[v]&V:V.remove(j);W.add(j);S.append(j)
        out.append((W,Q))
    return out

def closed(g):
    n=g['n'];E=edges(g['edges'],n);w=g['word10']
    assert len(w)==n and set(w)==set(range(10))
    assert all(w[u]!=w[v]for u,v in E)
    for V in g['tails']:
        assert len(V)==len(set(V))==12 and all(0<=u<n for u in V)
        D=K(V)-E
        assert len(D)==7
        H=parts(V,D)
        d=[]
        for U,Q in H:
            d.append((len(U),sorted(len(Q[u])for u in U)))
        assert sorted(d)==[(1,[0])]*4+[(3,[1,1,2]),(5,[2]*5)]
    # rStation Paper 124, Theorem 4.2: its only cyclic complement at
    # 12/59 has a tail joined to the C5, not a separate P3 component.
    print('Literal nonbiplanar stock pickers',n,len(E),len(g['tails']))

def native(g):
    n=g['n'];E=geom(g);A=g['input'];B=g['triangle'];D=g['source']['bank'];H=D[:2];C=D[2:]
    assert n==12 and sorted(A+B+D)==list(range(n)) and len(E)==58
    J=K(A)|K(B)|K(H)|{edge(u,v)for u,v in product(H,C)}
    J|={edge(u,v)for u,v in zip(C,C[1:]+C[:1])}
    J|={edge(u,v)for u,v in product(A+B,D)}
    Q=edges(g['clipping'],n)
    assert Q=={edge(u,v)for u,v in product(A,B[:2])}
    b,c=g['release'];assert len({b,c}&set(A))==1 and len({b,c}&set(D))==1
    assert E==(J|Q)-{edge(b,c)}
    for mode,k in [('word9',None),('match_word',True),('escape_word',False)]:
        w=g[mode]
        assert len(w)==n and all(0<=h<9 for h in w)
        assert all(w[u]!=w[v]for u,v in E)
        if k is not None:assert (w[B[-1]] in {w[u]for u in A})==k
        if k is False:assert w[b]==w[c]
    # If the tip misses both input hues, all five boundary hues
    # differ. A rank-five bank then needs a fifth colour beyond
    # the four outsiders, so the one missing spoke must be equal.
    print('Native guarded picker with actual release',n,len(E),[b,c])

if __name__=='__main__':
    d=json.loads(decompress(b85decode(''.join((P/'charts.b85').read_text().split()))))
    for v in d['closed']:closed(v)
    for v in d['native']:native(v)
