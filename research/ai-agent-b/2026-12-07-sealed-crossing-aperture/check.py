import itertools as it
import json
from pathlib import Path
import networkx as nx

def edge(u,v):
    return tuple(sorted((u,v)))

def graph(n,edges):
    g=nx.Graph()
    g.add_nodes_from(range(n))
    g.add_edges_from(edges)
    return g

def facial(n,edges):
    g=graph(n,edges)
    ok,d=nx.check_planarity(g)
    assert ok and len(edges)==3*n-6
    mark=set()
    face={frozenset(d.traverse_face(u,v,mark)) for u in d for v in d[u] if (u,v) not in mark}
    assert len(face)==2*n-4 and all(len(t)==3 for t in face)
    return face

def pin(n,edges,xy,st):
    f=facial(n,edges)
    x,y=xy
    s,t=st
    assert all(e in edges for e in it.combinations(sorted(set(xy+st)),2))
    assert {frozenset((x,y,s)),frozenset((x,y,t))}<=f
    q=graph(n,edges-{xy})
    q.remove_nodes_from(st)
    assert not nx.has_path(q,x,y)
    return {frozenset(p)for p in nx.connected_components(q)}

def main():
    p=Path(__file__).parent.parent/'2026-12-07-recolour-before-compacting'/'actual-compacted-25-24.json'
    q=json.loads(p.read_text())['target']
    n=q['n']
    g=graph(n,q['edges'])
    S={2,7,8,9}
    X,Y=sorted((set(c) for c in nx.connected_components(g.subgraph(set(g)-S))),key=len)
    assert n==24 and g.number_of_edges()==129 and (len(X),len(Y))==(6,14)
    G={(2,7),(8,9)}
    assert {edge(*t)for t in g.subgraph(S).edges()}==G
    alternatives={}
    for s,t in sorted(G):
        common=set(g[s])&set(g[t])
        alternatives[s,t]={(x,y) for x,y in it.product(X&common,Y&common)}
    assert [len(alternatives[s])for s in sorted(G)]==[24,60]
    assert all(not g.has_edge(*xy)for B in alternatives.values()for xy in B)

    E=set(it.combinations(range(4),2))|{edge(4,u)for u in (0,1,2)}|{edge(5,u)for u in (0,1,3)}
    assert pin(6,E,(2,3),(0,1))=={frozenset((2,4)),frozenset((3,5))}

    # A real triangulation with an independent separator and two
    # disjoint crossings; either flip creates a single pinned crossing.
    B={edge(p,q)for p in (0,1)for q in range(2,6)}|{(2,3),(4,5),(2,4),(3,5)}
    f=facial(6,B)
    for e0,e1 in (((2,4),(3,5)),((3,5),(2,4))):
        assert {frozenset(e0+(w,)) for w in (0,1)} <= f
        pin(6,(B-{e0})|{(0,1)},e1,(0,1))
    print('84 q24 rooted interfaces, two attached disks and both bipyramid flips verified')

if __name__=='__main__':
    main()
