#!/usr/bin/env python3
"""Replay a genuine virtual-disequality NAND with one opposite-isolate port."""
from itertools import combinations,product
from pathlib import Path
import json
from rotation_replay import verify_pages,edge

def K(V):return set(combinations(sorted(V),2))
def pages(d):return [set(map(tuple,p))for p in d['pages']]

def main():
    d=json.loads(Path(__file__).with_name('certificate.json').read_text())
    G=verify_pages(d);H=verify_pages(d['unsplit']);F=verify_pages(d['source_tile'])
    x,y=d['ports']
    assert d['n']==25 and len(G)==len(H)==122 and y[1]==24
    assert set(x).isdisjoint(y)
    A=[{int(k):v for k,v in m.items()}for m in d['source_maps']]
    S=set(range(6));Y=[7,8,9,10,11];r=6
    wheel={edge(a,b)for a,b in zip(Y,Y[1:]+Y[:1])}
    P=K(S)|wheel|{edge(a,b)for a,b in product(S,Y)}
    t=set(d['source_tile']['holes'])
    assert len(t)==2 and r not in t and tuple(sorted(t))in P
    assert F==P|{edge(r,v)for v in (S|set(Y))-t}
    assert all(set(M)==set(range(12))for M in A)
    assert len(set(A[0].values())|set(A[1].values()))==24
    tip=K({M[v]for M in A for v in t})
    assert H==tip|{edge(M[a],M[b])for M in A for a,b in F}
    assert x==[M[r]for M in A]
    # Each reference has to copy one of its two omitted neighbours in
    # nine colours: its intact K6+C5 uses nine. The two tip palettes are
    # disjoint by their actual K4, hence x endpoints cannot match in H.
    U=pages(d['unsplit']);Q=pages(d)
    assert Q[0]==U[0] and Q[1]=={edge(*(24 if v==y[0] else v for v in f))for f in U[1]}
    assert all(24 not in f for f in Q[0]) and all(y[0]not in f for f in Q[1])
    # Equal split colours identify back to H. Therefore x,y cannot both match.
    masks=set()
    for k,w in d['witnesses'].items():
        if w is None:continue
        assert len(w)==25 and all(type(c)is int and 0<=c<9 for c in w)
        assert all(w[a]!=w[b]for a,b in G)
        mode=sum((1<<i)for i,(a,b)in enumerate((x,y))if w[a]==w[b])
        assert mode==int(k);masks.add(mode)
    assert masks=={0,1,2}
    print('25/122 exact NAND2 with one opposite-isolate pair, both pages and three modes verified')
if __name__=='__main__':main()
