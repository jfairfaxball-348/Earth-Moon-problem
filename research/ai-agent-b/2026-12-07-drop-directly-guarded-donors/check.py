import itertools as it
import json
from pathlib import Path
import networkx as nx

P=Path(__file__).resolve().parent
def edge(u,v):
    assert u!=v
    return tuple(sorted((u,v)))

def circle(L):
    return {edge(v,L[i-1])for i,v in enumerate(L)}

def clique(L):
    return set(it.combinations(sorted(L),2))

def check(f):
    z=json.loads(f.read_text())
    q=z['target']
    L=q['old_labels']
    E=set(map(tuple,q['edges']))
    A={edge(L[u],L[v])for u,v in E}
    reg=set(q['regulator_old_labels'])
    assert len(reg)==5 and clique(reg)<=A
    frame=set(map(tuple,q['frame_old_edges']))
    W={u for f0 in frame for u in f0}
    assert frame<=A and reg.isdisjoint(W)
    if q['frame_kind']=='pentagon_frame':
        assert W==set(range(5,12))
        B=set(range(7,12))
        J={edge(x,y)for x,y in it.product((5,6),B)}|{(5,6)}|circle(sorted(B))
        assert J==frame  # K2 join C5
    else:
        assert q['frame_kind']=='ore_frame' and W==set(range(5,14))
        assert frame==(clique(range(5,10))-{(5,6)})|clique(range(10,14))|{(5,10),(5,11),(6,12),(6,13)}
        # Four colours force 5,6 equal on the edge-deleted K5.
        # All four fresh clique labels must avoid that common hue.
    covered=set()
    for h in q['remaining_sources']:
        U,V=h['clique'],h['pentagon']
        H=set(U+V)
        assert len(U)==6 and len(V)==5 and len(H)==11 and not H&(reg|W)
        assert clique(U)|circle(V)|{edge(s,t)for s,t in it.product(U,V)}<={a for a in A if set(a)<=H}
        for x in h['demanding_centres']:
            missing={v for v in H if edge(x,v)not in A}
            assert x in W and x not in covered
            for r in reg:
                assert edge(r,x)in A or all(edge(r,v)in A for v in missing)
            covered.add(x)
    for x in W-covered:
        assert all(edge(r,x)in A for r in reg)
    for D in q['dropped_donors']:
        assert len(D)==11 and set(D).isdisjoint(L)
    assert len(q['dropped_donors'])==2 and len(L)+22==q['original_order']

    t=q['colouring10']
    assert len(t)==len(L) and set(t)==set(range(10)) and all(t[u]!=t[v]for u,v in E)
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))<9
    n=z['n']
    c=z['colouring9']
    M=z['quotient_map']
    layers=[set(map(tuple,z['edges_part'+str(i)]))for i in (1,2)]
    assert not layers[0]&layers[1] and set(M)==set(range(len(L)))and len(c)==n and set(c)==set(range(9))
    assert {edge(M[u],M[v])for u,v in set.union(*layers)}==E
    for S in layers:
        g=nx.Graph()
        g.add_nodes_from(range(n))
        g.add_edges_from(S)
        good,emb=nx.check_planarity(g)
        assert good and all(c[u]!=c[v]for u,v in S)
        emb.check_structure()
    print(f.name,n,list(map(len,layers)),'exact ten',len(L),len(E),'deleted donor labels',22)
for f in sorted(P.glob('control-*.json')):
    check(f)
