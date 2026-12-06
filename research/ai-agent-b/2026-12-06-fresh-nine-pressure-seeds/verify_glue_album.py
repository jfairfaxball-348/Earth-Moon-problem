"""Replay recorded labelled grafts and independent planar/nine-colour checks."""
import argparse,gzip,json
from pathlib import Path
import networkx as nx
def edge(u,v):return min(u,v),max(u,v)
def main():
 p=argparse.ArgumentParser();p.add_argument('data',type=Path);a=p.parse_args()
 q=json.loads(gzip.decompress(a.data.read_bytes()));R=q['inputs'];C=set()
 def pages(z):return [set(map(tuple,z[f'edges_part{i}'])) for i in (1,2)]
 for i,z in enumerate(q['outcomes']):
  A,B=R[z['left']],R[z['right']];M={int(k):v for k,v in z['label_map'].items()};n=z['n']
  assert set(M)==set(range(B['n'])) and len(set(M.values()))==B['n'] and set(M.values())|set(range(A['n']))==set(range(n))
  assert set(z['shared'])==set(A['ports'])=={M[u] for u in B['ports']}==set(M.values())&set(range(A['n']))
  L,RB=pages(A),pages(B);sw=z['move_second_page'];assert sw in (0,1)
  F=[L[j]|{edge(M[u],M[v]) for u,v in RB[j^sw]} for j in (0,1)]
  overlap=F[0]&F[1];F[1 if len(F[1])>len(F[0]) else 0]-=overlap
  assert F==pages(z) and not F[0]&F[1]
  for P in F:
   H=nx.Graph();H.add_nodes_from(range(n));H.add_edges_from(P)
   assert len(H)==n and nx.check_planarity(H)[0]
  E=F[0]|F[1];k=(n,frozenset(E));assert k not in C;C.add(k)
  c=z['colouring9'];assert len(c)==n and all(type(v)==int and 0<=v<9 for v in c) and all(c[u]!=c[v] for u,v in E)
 print('verified grafts',len(C),'orders',sorted({n for n,_ in C}))
if __name__=='__main__':main()
