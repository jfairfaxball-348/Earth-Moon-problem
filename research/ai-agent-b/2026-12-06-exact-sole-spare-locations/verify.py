"""The disjoint K6-join-pentagon proves necessity; literal words prove sufficiency."""
import itertools,json
from pathlib import Path
import networkx as nx
D=Path(__file__).parent
root=D.parent/'2026-12-06-seven-anchor-terminal'
B0=[60,61,62,63,64,66];R=[55,56,57,58,59];G=set(B0+R)
def edge(u,v):return min(u,v),max(u,v)
Z=set(itertools.combinations(B0,2))|{edge(u,v)for u,v in itertools.product(B0,R)}|{edge(u,v)for u,v in zip(R,R[1:]+R[:1],strict=True)}
A=json.loads((D/'witnesses.json').read_text())
for f,S in zip((root/'anchor-parent.json',root/'control.json'),A,strict=True):
 z=json.loads(f.read_text());n=z['n'];P=[{tuple(e)for e in z[f'edges_part{j}']}for j in (1,2)];E=P[0]|P[1];B=z['anchor_roles']
 assert Z<=E and set(B).isdisjoint(G)and set(itertools.combinations(sorted(B),2))<=E
 assert not P[0]&P[1]
 for L in P:
  J=nx.Graph();J.add_nodes_from(range(n));J.add_edges_from(L);ok,W=nx.check_planarity(J);assert ok;W.check_structure()
 # An odd pentagon joined to K6 requires nine colours, hence at least one
 # occurrence of the colour unused by the disjoint K8 is in these eleven.
 assert set(map(int,S))==G
 for u,word in S.items():
  c=list(map(int,word));assert len(c)==n and all(h in range(9)for h in c)and [c[v]for v in B]==list(range(8))
  assert c.count(8)==1 and c[int(u)]==8 and all(c[v]!=c[w]for v,w in E)
  if n==98:assert c[97]==c[10] and edge(10,97)not in E and all(edge(v,97)in E for v in B if v!=10)
 print('Complete sole-spare position set:',n,sorted(G))

assert n==98 and edge(63,97)in E
allowed={(u,)for u in G-{63}}
allowed|={pair for pair in itertools.combinations(sorted(R),2)if pair not in E}
found=set()
for q in json.loads((D/'named-colour-supports.json').read_text()):
 c=list(map(int,q['colouring9']))
 assert len(c)==n and c.count(8)==1 and [c[u]for u in B]==list(range(8))
 assert all(c[u]!=c[v]for u,v in E)
 H=tuple(u for u in sorted(G)if c[u]==c[10])
 assert list(H)==q['labels'];found.add(H)
assert found==allowed
print('Named anchor hue 10 has all ten stated singleton donor supports and the five pentagon pairs.')
