"""A literal strictness control for allowing a paid high routing site."""
from itertools import combinations
import networkx as nx

# low x,y,z; high a; exterior p,q
x,y,z,a,p,q=range(6)
P=[{(x,q),(y,p),(z,p),(z,q)}, {(x,p),(x,a),(y,a),(y,q),(z,a)}]
v=6
for h,k in [(x,8),(y,8),(z,8),(a,9)]:
    for _ in range(k):
        P[0].add((h,v))
        v+=1
assert v==39 and not P[0]&P[1]
pages=[nx.Graph(edges) for edges in P]
for Q in pages:
    Q.add_nodes_from(range(v))
    ok,rot=nx.check_planarity(Q)
    assert ok
    rot.check_structure()
U=nx.compose(*pages)
low={w for w in U if U.degree[w]==11}
assert low=={x,y,z} and not U.subgraph(low).edges and U.degree[a]==12
assert all({p,q} <= set(U[w]) for w in low)
outside=set(U)-low
for r,s in combinations(sorted(outside),2):
    if not U.has_edge(r,s):
        assert not all(nx.has_path(Q.subgraph(low|{r,s}),r,s) for Q in pages)
R=low|{a}
assert all(nx.has_path(Q.subgraph(R|{p,q}),p,q) for Q in pages)
assert all(nx.check_planarity(nx.contracted_nodes(Q.subgraph(set(U)-R).copy(),p,q,self_loops=False))[0]
           for Q in pages)
assert sum(len(set(U[a])&{w}) for w in low)==3
print("Two planar pages, strict paid-hub route, and three independent paid low sites.")
