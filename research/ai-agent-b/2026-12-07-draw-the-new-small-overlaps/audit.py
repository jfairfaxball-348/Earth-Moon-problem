"""Check the exact pullbacks, the actual drawings, and the two native geometry claims."""
import json,sys
from pathlib import Path
import networkx as nx
def e(u,v):
 assert u!=v
 return tuple(sorted((u,v)))
def color(c,k,n,E):
 assert len(c)==n and set(c)<=set(range(k)) and all(c[u]!=c[v]for u,v in E)
def read(f):
 d=json.loads(Path(f).read_text());q=d['target'];p=q['parent_target'];L=q['target_projection'];F=set(map(tuple,p['edges']));E=set(map(tuple,q['edges']))
 assert p['n']==28 and set(L)==set(range(26)) and {e(L[u],L[v])for u,v in F}==E
 group=sorted({tuple(i for i,u in enumerate(L)if u==v)for v in set(L) if L.count(v)>1})
 assert group==[tuple(v)for v in q['cross_overlap_groups']]
 G0=nx.Graph(sorted(F));color(q['colouring10'],10,26,E)
 P=[set(map(tuple,d[f'edges_part{i}']))for i in (1,2)];n=d['n'];M=d['quotient_map'];V=set.union(*P)
 assert not P[0]&P[1] and len(M)==n and {e(M[u],M[v])for u,v in V}==E
 color(d['colouring9'],9,n,V)
 for W in P:
  G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(W);b,B=nx.check_planarity(G);assert b;B.check_structure()
 return d,q,E,G0,L,P
def a(f):
 d,q,E,G0,L,P=read(f);M=d['quotient_map'];B=nx.Graph(sorted(set.union(*P)))
 assert len(E)==144 and d['n']==29 and list(map(len,P))==[70,74]
 seen=set()
 for u in d['physical_cross_overlap_labels']:
  W={v for v,x in enumerate(L)if x==M[u]};assert len(W)==2
  seen.add(tuple(sorted(W)))
  for v in W:
   assert any(x in G0[v] and all(x not in G0[w]for w in W-{v})and L[x] in {M[y]for y in B[u]}for x in G0)
 assert seen=={(7,22),(16,24)}
 print(26,len(E),d['n'],list(map(len,P)),sorted(seen))
def b(f):
 d,q,E,G0,L,P=read(f);M=d['quotient_map'];u=d['real_star_label'];assert u==1 and M.count(u)==1 and M[u]==u
 R=[set(map(tuple,W))for W in d['fixed_real_wheels']];F=[set(map(tuple,W))for W in d['provisional_rim_edges']];Z=[]
 assert len(E)==142 and d['n']==36 and list(map(len,P))==[75,67]
 assert all(R[j]<=P[j]for j in (0,1))
 for j,W in enumerate(R):
  X={v if u==w else w for v,w in W if u in (v,w)};Z.append(X)
  tile=nx.Graph(sorted({f for f in W|F[j]if set(f)<=X}))
  assert set(tile)==X and nx.is_connected(tile)and all(d==2 for v,d in tile.degree)
 assert not Z[0]&Z[1] and set.union(*Z)==set(range(26))-{u}
 assert {e(u,v)for v in range(26)if v!=u}<=E
 assert list(map(len,Z))==[19,6]and sum(map(len,F))==1
 print(26,len(E),d['n'],list(map(len,P)),[19,6])
def c(f,k,reference):
 d,q,E,G,L,P=read(f);w,q0,E0,*_=read(reference);H=nx.Graph(sorted(set.union(*P)));M=d['quotient_map']
 assert d['n']==29 and list(map(len,P))==[70,72] and len(E)==142
 I=json.loads(Path(k).read_text());assert set(I)==set(range(26)) and {e(I[u],I[v])for u,v in E}==E0
 u=d['physical_cross_overlap_labels'][0];A={x for x,v in enumerate(L)if v==M[u]};assert A=={4,13,21}
 for v in A:assert any(x in G[v] and all(x not in G[y]for y in A-{v})and L[x]in {M[z]for z in H[u]}for x in G)
 print('compact 26/142: three real old roles, same target as universal wheel')
if __name__=='__main__':
 a(sys.argv[1]);b(sys.argv[2]);c(sys.argv[3],sys.argv[4],sys.argv[2])
