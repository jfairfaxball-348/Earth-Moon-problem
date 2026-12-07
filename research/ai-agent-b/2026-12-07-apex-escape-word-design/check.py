"""Only literal colourings and nine-clique edge checks are needed."""
import itertools as it
import json
from pathlib import Path
import networkx as nx

P=Path(__file__).resolve().parent

def colour(C,n,E):
    assert len(C)==n and set(C)<=set(range(9)) and all(C[u]!=C[v]for u,v in E)

for f in sorted(P.glob('*-evidence.json')):
    q=json.loads(f.read_text());n=q['n'];g=q['guard'];W=[set(map(tuple,A))for A in q['pages']];E=set.union(*W)
    assert not W[0]&W[1] and n==30 and g==29
    for A in W:
        G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(A);b,R=nx.check_planarity(G);assert b;R.check_structure()
    colour(q['colouring9'],n,E)
    B=set();supports=q['disjoint_full_board_supports']
    assert len(supports)==11 and {tuple(x['support'])for x in supports if len(x['support'])==1}=={(8,),(10,)}
    for z in supports:
        C=z['colouring9'];colour(C,n,E)
        S={v for v in range(n)if v!=g and C[v]==C[g]}
        assert S==set(z['support'])and S and not S&B
        B|=S
    assert len(B)==20
    for z in q['spoke_K9']:
        F={tuple(e)for e in z['spokes']};assert len(set(z['clique']))==9
        assert set(it.combinations(sorted(z['clique']),2))<=E|F
    assert any(z['spokes']==[[8,29]] for z in q['spoke_K9'])
    print(f.name,n,len(E),'pages',list(map(len,W)),'and 11 disjoint literal supports')
