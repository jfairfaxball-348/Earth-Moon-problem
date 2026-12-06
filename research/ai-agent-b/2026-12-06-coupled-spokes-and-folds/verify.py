import json
from pathlib import Path
import networkx as nx

p=Path(__file__).resolve().parent
for z in json.loads((p/'controls.json').read_text()):
    n=z['n'];V=set(range(n));P=[]
    for j in (1,2):
        e0=z[f'edges_part{j}'];E={tuple(e) for e in e0}
        assert len(E)==len(e0) and all(0<=u<v<n for u,v in E)
        Q=nx.Graph();Q.add_nodes_from(range(n));Q.add_edges_from(E)
        assert nx.check_planarity(Q)[0]
        P.append(E)
    assert not P[0]&P[1]
    E=P[0]|P[1]
    assert all((0,u) in E for u in range(1,n))
    c=z['colouring9']
    assert len(c)==n and all(0<=v<9 for v in c) and all(c[u]!=c[v] for u,v in E)
    print(z['ref'],n,len(E),'valid disjoint pages with universal 0 and proper nine-colouring')
