"""Check graph premises and finite numerical/topological templates; see proof."""
import itertools as it, json, hashlib, pathlib, networkx as nx
D=json.loads(pathlib.Path('variant0.json').read_text())
E={tuple(e) for e in D['edges']}; G=nx.Graph();G.add_nodes_from(range(43));G.add_edges_from(E)
hash_=hashlib.sha256(json.dumps(sorted(E),separators=(',',':')).encode()).hexdigest()
assert hash_==D['hash']=='5d57222e855d0d94f83080cb41d2d896c101248df84064d2bde40eebfcaa146c'
assert D['n']==len(G)==43 and len(E)==len(D['edges'])==243 and all(0<=a<b<43 for a,b in E)
L=set(range(15));R={7}|set(range(14,43));H={7,14};S={2,13};T={17,20}
assert L&R==H and L|R==set(G) and not G.has_edge(7,14)
EL={e for e in E if set(e)<=L};ER={e for e in E if set(e)<=R}
assert len(EL)==76 and len(ER)==163 and not EL&ER and E-EL-ER==set(it.product(S,T))
assert not any(G.has_edge(13,h) for h in H) and not G.has_edge(2,14)
assert all(D['ten'][a]!=D['ten'][b] for a,b in E) and len(set(D['ten']))==10
A,B=[{tuple(e) for e in p} for p in D['pages']]; assert len(A)==118 and len(B)==117 and A.isdisjoint(B) and A|B<=E
for p in (A,B):
 Q=nx.Graph();Q.add_nodes_from(G);Q.add_edges_from(p); ok,emb=nx.check_planarity(Q);assert ok;emb.check_structure()
def parts(n,lo=1):
 if not n:yield ();return
 for i in range(lo,n+1):
  for p in parts(n-i,i):yield (i,)+p
def bound(n):return 0 if n<=1 else 1 if n==2 else 3*n-6
for n in (15,29,30):
 ds=[(sum(map(bound,p)),p) for p in parts(n) if len(p)>1]; assert max(x[0] for x in ds)==3*n-9
 assert [p for m,p in ds if m==3*n-9]==[(1,n-1)]
 cs=[sum(bound(c+1) for c in p) for p in parts(n-1) if len(p)>1];assert max(cs)==3*n-8
assert max(sum(map(bound,p)) for p in parts(30,2) if len(p)>1)==79
assert 2*84-(163+2)==3 and 2*39-76==2
for n in (3,4,5):
 for w in it.product(range(4),repeat=n):
  if not {0,1,2}<=set(w):continue
  assert any(w[i] in (0,1,2) and w[(i+1)%n] in (0,1,2) for i in range(n))
K=nx.Graph();K.add_edges_from(it.product([7,2,13],[17,20,43]));assert nx.is_isomorphic(K,nx.complete_bipartite_graph(3,3));assert not nx.check_planarity(K)[0]
Q=K.copy();Q.remove_edge(7,17);Q.remove_edge(7,20);Q.add_edges_from([(7,44),(44,17),(7,45),(45,20)])
assert not nx.check_planarity(Q)[0]
print('Graph hash',hash_,'baseline 235, literal premises and finite bounds verified.')
print('Two-hinge deficit/fan argument: see variant-a-proof.md; NONBIPLANAR.')
