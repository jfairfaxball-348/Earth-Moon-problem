import collections as co,json,sys
from pathlib import Path
import networkx as nx
def e(u,v):
 assert u!=v
 return tuple(sorted((u,v)))
z=json.loads(Path(sys.argv[1]).read_text());q=z['target'];M=z['quotient_map'];n=z['n']
P=[set(map(tuple,z[f'edges_part{i}']))for i in (1,2)];E=set.union(*P)
assert n==28 and q['n']==26 and len(E)==142 and not P[0]&P[1]and list(map(len,P))==[73,69]
assert {u for u,k in co.Counter(M).items()if k==2}=={1,23}and max(co.Counter(M).values())==2
assert {e(M[u],M[v])for u,v in E}==set(map(tuple,q['edges']))
root=Path(__file__).resolve().parents[1]/'2026-12-07-overlap-the-disjoint-wings'/'exact-26-142.json'
assert q==json.loads(root.read_text())
c=z['colouring9'];assert len(c)==n and set(c)<=set(range(9))and all(c[u]!=c[v]for u,v in E)
for W in P:
 G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(W);ok,R=nx.check_planarity(G);assert ok;R.check_structure()
print('28 actual labels, 73+69 actual edges; only roles 1 and 23 still split.')
