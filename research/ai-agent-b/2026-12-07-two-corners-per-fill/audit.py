"""Verify the six-cut obstruction premises and the actual nine-fill partial graphs."""
from pathlib import Path
import json,sys,importlib.util,itertools as it
import networkx as nx
def e(u,v):
 assert u!=v
 return tuple(sorted((u,v)))
root=Path(__file__).resolve().parents[1]
def done(f):
 a=json.loads(Path(f).read_text())
 q=json.loads((root/'2026-12-07-distribute-residual-hinges'/'actual-spread-82-474.json').read_text())['target']
 g=q['common'];X=q['central_pivots'];H=q['leaf_hinges'];n=q['n'];E=set(map(tuple,q['edges']))
 B=[{v for f in W for v in f}-{h}for W,h in zip(q['donors'][1:],H,strict=True)]
 assert len(B)==6 and len(set.union(*B))==sum(map(len,B)) and 6*n-12-len(E)==6
 G=nx.Graph(sorted(E))
 for x,h,W in zip(X,H,B,strict=True):
  assert all(v in W|{g,h,x}for u in W for v in G[u])
  assert {e(*f)for f in G.subgraph({g,h,x}).edges}=={e(g,h),e(h,x)}
 assert set(H).isdisjoint(X)
 print('saturated leaf pairing obstruction applies to the exact 82/474 target')
 q=json.loads((root/'2026-12-07-private-leaf-cone-reduction'/'actual-stretched-112-651.json').read_text())['target'];E=set(map(tuple,q['edges']));n=q['n'];h=q['hinge'];g=q['common'];X=q['central_pivots']
 assert a['n']==n==112 and len(E)==651
 R=[set(map(tuple,W))for W in a['real_pages']];F=[set(map(tuple,W))for W in a['virtual_fills']]
 B=[{u for f in W for u in f}-{h}for W in q['donors'][1:]]
 assert not R[0]&R[1] and set.union(*R)<=E and not set.union(*F)&E
 assert list(map(len,F))==[3,6]
 P=a['high_pairs'];assert sorted(sum(P,[]))==list(range(6))
 for i,j in P:
  w=[(u,v)for u,v in F[0]if (u in B[i] and v in B[j])or (v in B[i] and u in B[j])]
  assert len(w)==1
  u,v=w[0];assert {e(t,c)for t in (u,v)for c in (h,g)}|{e(h,X[i]),e(h,X[j]),e(X[i],X[j])}<=R[0]
 C={u for f in q['donors'][0]for u in f}|{g}
 for j,(u,v,k) in enumerate(a['low_choices']):
  assert u in B[j] and v in C-{h,g,X[j]} and k in (g,X[j])
  assert e(u,v)in F[1] and {e(s,t)for s in (u,v)for t in (h,k)}<=R[1]
 for W,V in zip(R,F,strict=True):
  G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(W|V)
  b,H=nx.check_planarity(G);assert b;H.check_structure()
 print('checked 112/651 partial drawing: real page sizes',list(map(len,R)),'and provisional fills',list(map(len,F)))
def seven(path):
 f=Path(__file__).resolve().parent/'actual-stretched-92-533.json'
 base0=root/'2026-12-07-private-leaf-cone-reduction'/'audit.py'
 s=importlib.util.spec_from_file_location('old_audit',base0);V=importlib.util.module_from_spec(s);s.loader.exec_module(V)
 # Previous replay expects the source control next to the stretch file.
 class Proxy:
  parent=base0.parent
  name=f.name
  def read_text(self):return f.read_text()
 V.stretched(Proxy(),root)
 q=json.loads(f.read_text())['target'];g=q['common'];h=q['hinge'];X=q['central_pivots'];n=q['n'];E=set(map(tuple,q['edges']))
 z=json.loads(Path(path).read_text());R=[set(map(tuple,W))for W in z['real_pages']];F=[set(map(tuple,W))for W in z['virtual_fills']]
 C=nx.Graph(sorted(q['donors'][0]));active={X[t['leaf']-1]for t in q['stretch_trace']}
 assert active=={6,7} and all(C.degree(v)==10 for v in active) and max(map(len,nx.find_cliques(C.subgraph(set(C)-active))))<=7
 assert n==z['n']==92 and not R[0]&R[1] and not set.union(*F)&E and set.union(*R)<=E and list(map(len,F))==[3,4]
 S=z['sites'];P=S['pairs'];T=S['triples'];B=[{u for f in W for u in f}-{h}for W in q['donors'][1:]]
 assert sorted(sum(P,[]))==sorted(sum(T,[]))==list(range(6))
 U,V=S['branch_fill_sites'];assert all(U[i]in B[i] and V[i]in B[i]for i in range(6))
 assert F[0]=={e(U[i],U[j])for i,j in P}
 assert F[1]=={e(V[i],V[j])for W in T for i,j in zip(W,W[1:])}
 assert {e(u,c)for u in U for c in (h,g)}|{e(h,x)for x in X}|{e(X[i],X[j])for i,j in P}<=R[0]
 assert {e(u,c)for u in V for c in (h,g)}|{e(X[i],X[j])for W in T for i,j in it.combinations(W,2)}<=R[1]
 for W,J in zip(R,F,strict=True):
  G=nx.Graph(sorted(W|J));G.add_nodes_from(range(n));ok,S=nx.check_planarity(G);assert ok;S.check_structure()
 print('checked 92/533 partial drawing: real page sizes',list(map(len,R)),'and provisional fills',list(map(len,F)))

if __name__=='__main__':
 done(sys.argv[1])
 if len(sys.argv)>2:seven(sys.argv[2])
