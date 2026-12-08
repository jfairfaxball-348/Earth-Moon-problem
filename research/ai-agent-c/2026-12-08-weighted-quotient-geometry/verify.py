"""Replay exact quotient, edge-criticality, rotations and addition-only ceiling."""
from pathlib import Path
from itertools import combinations
import json,networkx as nx
q=json.loads(Path(__file__).with_name('certificate.json').read_text())
n=q['n'];V=list(range(n));E={tuple(e) for e in q['edges']};W=q['weights']
assert n==26 and len(E)==143 and q['edges']==[list(e) for e in sorted(E)]
assert all(0<=u<v<n for u,v in E)
def graph(edges):
 g=nx.Graph();g.add_nodes_from(V);g.add_edges_from(edges);return g
G=graph(E)
assert max(sum(W[u] for u in I) for I in nx.find_cliques(nx.complement(G)))==3
assert sum(W)==28 and max(map(len,nx.find_cliques(G)))==8
def proper(w,es,k):return len(w)==n and all(0<=c<k for c in w) and all(w[u]!=w[v] for u,v in es)
assert proper(q['ten'],E,10)
assert len(q['edge_deletion_words'])==143
for e,w in zip(sorted(E),q['edge_deletion_words']):
 assert proper(w,E-{e},9) and w[e[0]]==w[e[1]]
assert len(q['owners'])==143 and set(q['owners'])=={0,1,2}
P=[{e for e,o in zip(sorted(E),q['owners']) if o==i} for i in (0,1)]
assert list(map(len,P))==[66,70] and not P[0]&P[1]
def rotation(p,R):
 D={(u,v) for u,L in enumerate(R) for v in L}
 assert len(R)==n and len(D)==sum(map(len,R))==2*len(p)
 assert {tuple(sorted((u,v))) for u,v in D}==p
 assert all((v,u) in D for u,v in D)
 assert nx.is_connected(graph(p))
 f=0
 while D:
  a=b=min(D)
  while b in D:
   D.remove(b);u,v=b;b=(v,R[v][(R[v].index(u)+1)%len(R[v])])
  assert a==b;f+=1
 assert n-len(p)+f==2
for p,R in zip(P,q['rotations']):
 rotation(p,R);assert nx.check_planarity(graph(p))[0]
U=P[0]|P[1];nonedges=set(combinations(V,2))-U
assert len(nonedges)==189
legal=[]
for p in P:
 g=graph(p);L=[]
 for e in sorted(nonedges):
  g.add_edge(*e)
  if nx.check_planarity(g)[0]:L.append(list(e))
  g.remove_edge(*e)
 legal.append(L)
assert legal==q['legal_additions'] and list(map(len,legal))==[12,1]
U.update(tuple(e) for L in legal for e in L)
assert len(U)==149 and proper(q['addition_union_eight'],U,8)
print('Verified: exact-ten edge-critical 26/143, 136 planar split, every fixed-owner addition-only extension is at most eight-chromatic.')
# Input for the exact bounded C++ replay.
if __name__=='__main__':
 import sys
 if '--input' in sys.argv:
  print(n,len(E));print(*('%s %s'%e for e in sorted(E)),sep='\n');print(*q['owners'])
