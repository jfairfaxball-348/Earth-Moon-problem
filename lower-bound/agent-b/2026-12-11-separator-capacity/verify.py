#!/usr/bin/env python3
"""Check labelled separator witnesses and the one-bridge common-neighbour test."""
import json
from itertools import combinations
from pathlib import Path

def components(vertices, edges):
    unused=set(vertices)
    while unused:
        root=min(unused)
        unused.remove(root)
        seen=[root]
        for u in seen:
            for a,b in edges:
                if u==b:a,b=b,a
                if a==u and b in unused:
                    unused.remove(b)
                    seen.append(b)
        yield seen

def bound(n, edges, S):
    E=set(map(tuple,edges)); S=set(S); V=set(range(n))
    assert S < V and all(0<=a<b<n for a,b in E) and len(E)==len(edges)
    J={e for e in E if set(e)<=S}
    b=len(J)-len(S)+len(list(components(S,J)))
    c=len(list(components(V-S,E)))
    return 6*n-12-len(E),2*(c-1)-b

D=Path(__file__).with_name('examples.json')
with D.open() as f:examples=json.load(f)
for r in examples['separators']:
    n,E=r['n'],r['edges']
    assert len(r['word10'])==n and all(0<=v<10 for v in r['word10'])
    assert all(r['word10'][a]!=r['word10'][b] for a,b in E)
    for S in r['cuts']:
        have,need=bound(n,E,S)
        assert have==0 and need==r['required'] and have<need
        print(r['name'],n,len(E),sorted(S),'needs deficit at least',need,'has',have)
# At zero deficit, every edge has a distinct third vertex on each of its
# two incident triangular faces. At n>3, the two third vertices differ.
z=examples['single_bridge_replacements'];n=z['n'];L=set(z['left']);S=set(z['separator']);R=set(range(n))-L-S;F=set(map(tuple,z['base']))
assert len(F)==6*n-12 and not any((x in L and y in R) or (x in R and y in L) for x,y in F)
for f,g in z['trades']:
    f,g=tuple(f),tuple(g);assert f in F and g not in F
    G=(F-{f})|{g};x,y=g
    assert (x in L and y in R) or (y in L and x in R)
    N={u for u in S if tuple(sorted((x,u))) in G and tuple(sorted((y,u))) in G}
    assert len(N)<2
    print('one-bridge edge exchange ruled out',f,g,'possible third vertices',sorted(N))
