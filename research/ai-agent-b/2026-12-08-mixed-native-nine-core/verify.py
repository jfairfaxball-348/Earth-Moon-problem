import json
from pathlib import Path
import networkx as nx
d=json.loads(Path(__file__).with_name("55-316.json").read_text())
n=d["n"]
assert n==55
E=set()
for page,rotation in zip(d["pages"],d["rotations"]):
    p={tuple(sorted(e)) for e in page}
    assert len(p)==len(page) and not E&p
    assert all(0<=a<b<n for a,b in p)
    E|=p
    g=nx.Graph();g.add_nodes_from(range(n));g.add_edges_from(p)
    r=nx.PlanarEmbedding();r.set_data(dict(enumerate(rotation)))
    assert {tuple(sorted(e)) for e in r.edges()}==p
    r.check_structure()
    assert nx.check_planarity(g)[0]
assert len(E)==316
g=nx.Graph();g.add_nodes_from(range(n));g.add_edges_from(E)
assert min(dict(g.degree()).values())>=9
w=d["word"]
assert len(w)==n and all(0<=c<9 for c in w)
assert all(w[a]!=w[b] for a,b in E)
print("55/316: two planar pages, minimum degree >=9, proper nine-colouring")
