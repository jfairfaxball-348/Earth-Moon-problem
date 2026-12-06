"""Check the explicit two-page and colour certificates; no solver needed."""
import json
from pathlib import Path
import networkx as nx

data = json.loads(Path(__file__).with_name('controls.json').read_text())
for label, d in data.items():
    n = d['n']
    pages = []
    for name in ('edges_part1', 'edges_part2'):
        raw = d[name]
        assert all(0 <= u < v < n for u, v in raw)
        E = {tuple(e) for e in raw}
        assert len(E) == len(raw) == 3*n-6
        G = nx.Graph()
        G.add_nodes_from(range(n))
        G.add_edges_from(E)
        assert nx.check_planarity(G)[0], (label, name)
        pages.append(E)
    assert not pages[0] & pages[1]
    all_edges = pages[0] | pages[1]
    assert all(tuple(sorted((i, j))) in all_edges for i in (0,1) for j in range(n) if i != j)
    old = nx.Graph()
    old.add_nodes_from(range(2,n))
    old.add_edges_from((u,v) for u,v in all_edges if u >= 2)
    assert len(nx.k_core(old,k=7)) == d['core7']
    c = d['body_colours']
    assert len(c) == n-2 and all(0 <= x < 7 for x in c)
    assert all(c[u-2] != c[v-2] for u,v in old.edges)
    print(label, 'verified', n, 'vertices;', len(all_edges), 'edges; old 7-core', d['core7'], '; old palette', len(set(c)))
