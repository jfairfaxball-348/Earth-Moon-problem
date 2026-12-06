"""Verify the literal pages and all eight excluded flag cases by quotient cliques."""
import itertools,json
from pathlib import Path
import networkx as nx
p=Path(__file__).resolve().parent
z=json.loads((p/'control.json').read_text())
old=json.loads((p.parent/'2026-12-06-cross-contact-nand'/'control.json').read_text())
n=z['n'];U=list(map(tuple,z['ports']));P=[set(map(tuple,z[f'edges_part{i}']))for i in (1,2)]
E=P[0]|P[1];F=set(map(tuple,old['edges_part1']+old['edges_part2']))
assert n==14 and len(E)==54 and not P[0]&P[1] and F<E and E-F==set(map(tuple,z['added']))
for W in P:
 H=nx.Graph();H.add_nodes_from(range(n));H.add_edges_from(W);q,R=nx.check_planarity(H);assert q;R.check_structure()
Q={(0,2),(1,3),(0,3)}
R=set(itertools.product((0,1),repeat=4))
legal={b for b in R if not any(b[i]and b[j]for i,j in Q)};W={}
for b,c in z['phase_projection']:
 assert len(c)==n and min(c)>=0 and max(c)<9 and all(c[u]!=c[v]for u,v in E)
 assert tuple(b)==tuple(int(c[u]==c[v])for u,v in U);W[tuple(b)]=c
assert set(W)==legal and len(legal)==8
for b in R-legal:
 D={u:u for u in range(n)}
 for (u,v),x in zip(U,b):
  if x:D[v]=u
 e=lambda u,v:tuple(sorted((u,v)))
 J={e(D[u],D[v])for u,v in E|{uv for uv,x in zip(U,b)if not x}}
 assert all(a!=c for a,c in J)
 G=nx.Graph(list(J));assert max(map(len,nx.find_cliques(G)))==10
print(n,len(E),'three pairwise NANDs and eight literal whole-graph states')
