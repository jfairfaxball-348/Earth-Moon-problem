"""Independent rotation and exact critical-bank quotient/flag check."""
import itertools,json
from pathlib import Path
import networkx as nx
p=Path(__file__).resolve().parent
z=json.loads((p/'control.json').read_text())
n=z['n'];m=z['quotient_map'];P=[set(map(tuple,z[f'edges_part{j}']))for j in (1,2)]
e=lambda u,v:tuple(sorted((u,v)))
assert len(m)==n and set(m)==set(range(28))and not P[0]&P[1]
for W in P:
 G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(W);q,R=nx.check_planarity(G);assert q;R.check_structure()
E=P[0]|P[1];F={e(u,v)for u,v in itertools.combinations(range(28),2)if (u//4-v//4)%7 in (0,1,6)}
assert len(E)==len(F)==154 and {e(m[u],m[v])for u,v in E}==F
# A colour is used at most once per bank, and selected banks must be
# independent in C7. Check the small independence assertion explicitly.
assert not any(all((x-y)%7 not in (1,6)for x,y in itertools.combinations(A,2))for A in itertools.combinations(range(7),4))
assert 28>9*3
t=z['quotient_colour10'];assert len(t)==28 and set(t)==set(range(10)) and all(t[u]!=t[v]for u,v in F)
U=list(map(tuple,z['ports']))
G={}
for j,v in enumerate(m):G.setdefault(v,[]).append(j)
B=[(w[0],u)for w in G.values()for u in w[1:]]
assert U==B and len(U)==n-28
X={}
for q,c in z['phase_projection']:
 assert len(c)==n and max(c)<9 and min(c)>=0 and all(c[u]!=c[v]for u,v in E)
 assert tuple(q)==tuple(int(c[u]==c[v])for u,v in U);X[tuple(q)]=c
# The only missing flag vector makes every split class monochromatic.
# It would descend to a proper nine-colouring of the critical quotient.
assert set(X)==set(itertools.product((0,1),repeat=len(U)))-{(1,)*len(U)}
print(n,len(E),len(U),'split flags and',len(X),'literal feasible states. Quotient is exactly ten; lift admits nine.')
