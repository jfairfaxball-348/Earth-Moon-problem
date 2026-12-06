"""Verify all relative triangle projections, without a SAT solver."""
import gzip,itertools,json
from pathlib import Path
import networkx as nx
D=Path(__file__).parent;repo=D.parent
A=repo/'2026-12-06-coupled-triangle-three-link'
cases=[A/'parent.json',A/'control.json',repo/'2026-12-06-triangle-coupling-plus-wire'/'control.json']
anchor=[60,61,62,63,64,66]; ring=[55,56,57,58,59]; tri=[81,86,90]
def norm(z):
 f={};return tuple(f.setdefault(x,len(f))for x in z)
def ed(a,b):return tuple(sorted((a,b)))
patterns=sorted({norm(W)for W in itertools.product(range(3),repeat=5)if all(W[a]!=W[(a+1)%5]for a in range(5))})
assert len(patterns)==5 and all(len(set(z))==3 for z in patterns)
prior=None;views=[]
for i,path in enumerate(cases):
 z=json.loads(path.read_text());n=z['n'];E=set()
 for j in (1,2):
  F=list(map(tuple,z[f'edges_part{j}']));assert len(F)==len(set(F))and not E&set(F)
  assert all(0<=u<v<n for u,v in F)
  H=nx.Graph();H.add_nodes_from(range(n));H.add_edges_from(F)
  q,R=nx.check_planarity(H);assert q;R.check_structure();E.update(F)
 assert set(itertools.combinations(anchor,2))<=E
 assert {ed(a,b)for a,b in zip(ring,ring[1:]+ring[:1])}<=E
 assert {ed(a,b)for a,b in itertools.product(ring,anchor)}<=E
 assert set(itertools.combinations(tri,2))<=E
 with gzip.open(D/f'palette-{i}.json.gz','rt')as f:stamp=json.load(f)
 assert len(stamp)==5
 T=[]
 for Q,rows in zip(patterns,stamp,strict=True):
  W=dict(zip(anchor+ring,[*range(6),*(w+6 for w in Q)],strict=True))
  L=[[c for c in range(9)if not any(w==c and ed(v,u)in E for v,w in W.items())]for u in tri]
  P={tuple(c)for c in itertools.product(*L)if len(set(c))==3};seen=set()
  for w in rows:
   c=list(map(int,w))
   assert len(c)==n and all(t in range(9)for t in c)and all(c[u]!=c[v]for u,v in E)
   assert all(c[u]==v for u,v in W.items())
   seen.add(tuple(c[u]for u in tri))
  assert len(rows)==len(seen)==len(P)
  assert P==seen
  T.append(P)
 views.append(T)
assert [list(map(len,x))for x in views]==[[336]*5,[294]*5,[294]*5]
assert all({q for q in x if q[1]!=3}==y==z for x,y,z in zip(*views,strict=True))
print("Verified every normalized whole-board palette projection: 336 to 294, on each of five ring partitions; 100-label path retains exactly the smaller projection.")
