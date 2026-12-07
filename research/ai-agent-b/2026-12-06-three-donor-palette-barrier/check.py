"""Replay a shared-centre colour-palette proof and its actual partial plane layout."""
import itertools,json
from pathlib import Path
import networkx as nx
p=Path(__file__).resolve().parent
z=json.loads((p/'abstract-target.json').read_text());w=json.loads((p/'physical-scaffold.json').read_text())
def e(u,v):return tuple(sorted((u,v)))
def geometry(n,W):
 g=nx.Graph();g.add_nodes_from(range(n));g.add_edges_from(W);q,R=nx.check_planarity(g);assert q;R.check_structure()
def colours(c,k,E):
 assert len(c)==34 and min(c)>=0 and max(c)<k and all(c[u]!=c[v]for u,v in E)
def setup(r,E):
 d=r['helpers'];H=r['receivers'];c=r['centre'];pairs=r['guard_pairs'];U=[*d,H]
 assert len({u for S in U for u in S})==33 and c not in sum(U,[])
 for B in U:
  assert len(B)==11
  V={e for e in E if set(e)<=set(B)}
  Q={u for u in B if sum(u in e for e in V)==10};R=set(B)-Q
  assert len(Q)==6 and len(R)==5 and len(V)==50
  assert all(sum(u in f for f in V if set(f)<=R)==2 for u in R)
  assert {e(u,v)for u,v in itertools.combinations(sorted(Q),2)}|{e(u,v)for u,v in itertools.product(Q,R)}<=V
 for G,V in zip(d,pairs,strict=True):
  assert set(V)<=set(G) and len(V)==2 and {u for u in G if e(u,c)not in E}==set(V)
 return H,c,pairs
E=set(map(tuple,z['edges']));H,c,Q=setup(z,E)
assert len(E)==190
for u in H:
 tags=[e(u,v)for v in sum(Q,[])if e(u,v)in E]
 assert len(tags)==2 and any(set(tags)=={e(u,v)for v in R}for R in Q)
# A proper nine-colouring of either helper uses all nine hues.
# The centre uses one of that helper's two omitted hues. A receiver
# that meets both guard labels of either helper therefore misses the
# centre's hue. All receivers do, yet their own K6+C5 needs nine.
colours(z['colouring10'],10,E)
G=nx.Graph();G.add_nodes_from(range(34));G.add_edges_from(E);assert max(map(len,nx.find_cliques(G)))<=8
A=[set(map(tuple,w[f'edges_part{j}']))for j in (1,2)];assert not A[0]&A[1]
for V in A:geometry(34,V)
F=A[0]|A[1];H,c,Q=setup(w,F)
assert sorted(u for u in H if any(all(e(u,y)in F for y in S)for S in Q))==w['fully_guarded']
colours(w['colouring9'],9,F)
print('Exact-ten abstract target: 34 vertices, 190 edges.')
print('Actual planar-pair scaffold:',len(F),'edges,',len(w['fully_guarded']),'fully guarded receiver vertices; proper nine-colouring verified.')
