"""Replay literal cross-agent page maps, actual layers, I4 counts and recorded palettes."""
import argparse,collections,gzip,itertools as I,json
from pathlib import Path
import networkx as nx
def edge(u,v):return min(u,v),max(u,v)
def pages(q):return [set(map(tuple,q[f'edges_part{k}'])) for k in (1,2)]
def check_planar(n,L):
 for H in L:
  G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(H)
  assert nx.check_planarity(G)[0]
def main():
 p=argparse.ArgumentParser();p.add_argument('album',type=Path);a=p.parse_args()
 D=json.loads(gzip.decompress(a.album.read_bytes()));X=D['inputs'];rows=D['rows'];C=collections.Counter();B={}
 for j,x in enumerate(X):
  L=[set(map(tuple,x[f'E{k}'])) for k in (1,2)]
  a,b=x['tags'];assert a[0]!=b[0] and {a[0],b[0]}=={'A','B'};check_planar(x['n'],L)
 for q in rows:
  n=q['n'];k=q['kind'];L=pages(q);E=L[0]|L[1];assert not L[0]&L[1]
  assert all(0<=u<v<n for u,v in E);check_planar(n,L)
  score=sum(not any(e in E for e in I.combinations(V,2)) for V in I.combinations(range(n),4))
  assert q['independent_four_sets']==score
  a=q.get('anchor')
  if a is not None:
   Q=[u for u in range(n) if u!=a and edge(a,u) not in E]
   assert q['anchor_independent_triples']==sum(e not in E for e in I.combinations(Q,2))
  c=q['colouring9'];assert len(c)==n and all(type(v)==int and 0<=v<9 for v in c) and all(c[u]!=c[v] for u,v in E)
  if k=='alignment':
   b=X[q['input_pair']];m=b['n'];Z=q['perm'];old=q['old_labels']
   assert len(Z)==m and set(Z)==set(range(m)) and len(old)==len(set(old))==n and sorted(old)==old
   M={u:v for v,u in enumerate(old)};A=set(map(tuple,b['E1']));D0={edge(Z[u],Z[v]) for u,v in b['E2']}-A
   assert L==[{(M[u],M[v]) for u,v in W if u in M and v in M} for W in (A,D0)]
  C[k]+=1;B[n]=min(score,B.get(n,score))
 print('verified',dict(C),'min_independent_four_sets',dict(sorted(B.items())))
if __name__=='__main__':main()
