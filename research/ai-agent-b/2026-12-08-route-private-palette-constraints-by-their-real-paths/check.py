"""Recheck exact projected support and all pair-addition geometries."""
import argparse,itertools as it,json
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
N=4
patterns={''.join(map(str,w))for w in it.product(range(N),repeat=N)
          if w[0]==0 and w!=(0,)*N and all(x<=max(w[:i],default=-1)+1 for i,x in enumerate(w))}
assert len(patterns)==14

def check(z,words,expect):
    R=z.get('ports',z.get('terminals'))
    E=z['pages'] if 'pages' in z else [z['edges_part1'],z['edges_part2']]
    B=[{tuple(sorted(f))for f in A}for A in E]
    assert not B[0]&B[1]
    assert set(words)==patterns
    for w,h in words.items():
        assert len(h)==z['n'] and all(0<=x<9 for x in h)
        assert ''.join(str(h[i])for i in R)==w
        assert all(h[u]!=h[v]for u,v in set.union(*B))
    assert all(any(min(u,v)==f[0] and max(u,v)==f[1]
                   for v in R for f in set.union(*B))for u in set(range(z['n']))-set(R))
    counts=[]
    for E0 in B:
        G=nx.Graph();G.add_nodes_from(range(z['n']));G.add_edges_from(E0)
        assert nx.check_planarity(G)[0]
        selected=[]
        for p in it.combinations(sorted(R),2):
            assert p not in E0
            G.add_edge(*p)
            if nx.check_planarity(G)[0]:selected.append(list(p))
            G.remove_edge(*p)
        counts.append(len(selected))
    assert counts==expect,(counts,expect)
    print(z['n'],len(set.union(*B)),len(words),'literal projected words;',counts,'possible pair additions')

a=json.loads((P/'a-four-port.json').read_text())
check(a,a['patterns'],[6,0])
b=json.loads((P.parent/'2026-12-08-draw-a-native-four-port-palette-constraint/four-ports-25-120.json').read_text())
words={w:[int(x)for x in h]for w,h in (line.split()for line in (P/'b-pattern-support.txt').read_text().splitlines())}
check(b,words,[0,0])
