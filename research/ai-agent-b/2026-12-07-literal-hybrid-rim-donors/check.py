"""Verify literal planar pages of a single-rim or adjacent-pair clone."""
import argparse
import itertools as it
import json
from pathlib import Path

import networkx as nx

def edge(u,v):
    assert u!=v
    return tuple(sorted((u,v)))

def verify(f):
    z=json.loads(f.read_text());n=z['n'];cycles=set(z['rim']);K=set(z['clique'])
    assert len(K)==6 and len(cycles)==5 and not K&cycles
    Q=[set(map(tuple,z['edges_part'+str(i)]))for i in (1,2)];F=set.union(*Q)
    assert not Q[0]&Q[1]
    R=nx.Graph();R.add_nodes_from(range(n));R.add_edges_from(F)
    Core=R.subgraph(cycles);assert nx.is_connected(Core) and all(d==2 for _,d in Core.degree)
    E=set(it.combinations(sorted(K),2))|{edge(*e)for e in Core.edges}|{edge(u,v)for u,v in it.product(K,cycles)}
    if 'duplicates'in z:
        M={int(u):v for u,v in z['duplicates'].items()}
    else:
        M={z['duplicated_rim']:z['duplicate']}
    assert len(M)==n-11 and set(M)<=cycles
    if len(M)==2:assert edge(*M) in E
    J=M.copy()
    if z.get('middle_swap'):
        x,y=z['middle_swap'];assert x in cycles-set(M) and y in K
        assert Core.subgraph(cycles-set(M)).degree(x)==2
        J[x]=y;J[y]=x
    assert F==E|{edge(J.get(u,u),J.get(v,v))for u,v in E}
    c=z['colouring9'];assert len(c)==n and len(set(c))==9
    for j,W in enumerate(Q):
        G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(W);ok,X=nx.check_planarity(G);assert ok;X.check_structure()
        R=nx.PlanarEmbedding();R.set_data({int(u):w for u,w in z['rotations'][j].items()});R.check_structure()
        assert {edge(u,v)for u,v in R.edges()}==W
        assert all(c[u]!=c[v]for u,v in W)
    print(f.name,n,len(F),list(map(len,Q)),'proper nine, terminal map',M)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('inputs',nargs='*',type=Path);a=p.parse_args()
    for x in a.inputs or sorted(Path(__file__).resolve().parent.glob('donor-*.json')):verify(x)
