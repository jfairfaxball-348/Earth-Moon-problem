"""Check the exact small separating sets; no search timeout enters the proof."""
import json
from pathlib import Path
import networkx as nx
p=Path(__file__).resolve().parent
for a in json.loads((p/'cuts.json').read_text()):
    q=json.loads((p.parent/a['source']).read_text())['target']
    n=q['n'];E=set(map(tuple,q['edges']));G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(E)
    assert n==a['n'] and len(E)==a['edges'] and all(u<v for u,v in E)
    S=set(a['cut']);C=sorted(map(sorted,nx.connected_components(G.subgraph(set(G)-S))))
    assert len(C)>=2 and C==sorted(a['components'])
    H=G.subgraph(S);rank=len(H.edges())-len(S)+nx.number_connected_components(H)
    assert rank==a['rank'] and rank<len(E)-(6*n-14)
    # At least |E|-(6n-14) planar sheets must be triangulations.
    # Each such sheet contains a cycle on the separating labels.
    # Cycles from different sheets are edge-disjoint and therefore
    # independent in the separator's cycle space.
    print('Checked exact labelled cut:',a['source'],a['cut'],'cycle rank',rank)
