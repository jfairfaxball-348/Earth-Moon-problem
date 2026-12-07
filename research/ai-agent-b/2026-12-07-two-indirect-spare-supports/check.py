import json
from pathlib import Path
import runpy
import networkx as nx

H=Path(__file__).resolve().parent
a=runpy.run_path(str(H.parent/'2026-12-07-single-centre-spare-filters'/'check.py'))
for p in sorted(H.glob('control-*.json')):
    a['check'](p)
    z=json.loads(p.read_text())
    q=z['target']
    assert q['core_type']=='odd'
    core=set(q['core'])
    g=nx.Graph(q['edges'])
    assert nx.node_connectivity(g)==3
    for s in q['shells']:
        indirect=core-set(s['active_regulators'])
        assert len(indirect)>=2
        for u in indirect:
            assert s['centre'] not in g[u] and set(s['misses'])<=set(g[u])
