"""Replay the literal K8, planar rotations, and unchanged exact-nine donor."""
import base64,gzip,itertools as it,json,sys
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent/'2026-12-07-hajos-hinge-per-layer'))
from audit_split_capsules import verify_hajos
def E(x):return set(map(tuple,x))
def check(a):
 n=a['n'];V=set(range(n));R=set(a['roots']);D=set(a['donor']);W=E(a['edges'])
 assert R.isdisjoint(D) and R|D==V and len(R)==8
 assert E(it.combinations(sorted(R),2))<=W
 assert all(sum(u in e and bool(D&set(e))for e in W)>=2 for u in R)
 L=[E(a['edges_part1']),E(a['edges_part2'])]
 assert not L[0]&L[1] and L[0]|L[1]==W
 Z=E(a['donor_edges']);n0,old=verify_hajos(a['donor_proof'])
 assert n0==len(D) and D==set(range(n0)) and Z==set.union(*old)
 assert Z=={e for e in W if set(e)<=D}
 t=[]
 for j,S in enumerate(L):
  k=nx.PlanarEmbedding();k.set_data({u:a['rotations'][j][u]for u in range(n)});k.check_structure()
  assert {tuple(sorted(e))for e in k.edges()}==S
  G=nx.Graph();G.add_nodes_from(D);G.add_edges_from(e for e in S if set(e)<=D)
  assert E(a['donor_partitions_by_sheet'][j])=={e for e in S if set(e)<=D}
  t.append(sorted(map(len,nx.connected_components(G))))
 assert any(len(x)>1 for x in t)
 w=a['nine'];assert len(w)==n and all(0<=v<9 for v in w) and all(w[u]!=w[v]for u,v in W)
 return n,len(W),[len(a['edges_part1']),len(a['edges_part2'])],t,len(W)-len(Z)-28
for a in json.loads(gzip.decompress(base64.b64decode((P/'boards.b64').read_text()))):
 print(check(a))
