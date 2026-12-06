"""Replay actual edge additions/identifications and the resulting exact Boolean gates."""
import itertools,json
from pathlib import Path
import networkx as nx
P0=Path(__file__).resolve().parent
def edge(u,v):return tuple(sorted((u,v)))
def planar(n,W):
 G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(W);q,R=nx.check_planarity(G);assert q;R.check_structure()
def load(f):return json.loads(f.read_text())
def pages(z):return [set(map(tuple,z[f'edges_part{j}']))for j in (1,2)]
def clear(z,forbidden):
 E=set.union(*pages(z));n=z['n'];U=list(map(tuple,z['ports']));k=len(U);A={}
 for b,w in z['phase_projection']:
  assert len(w)==n and max(w)<9 and min(w)>=0 and all(w[u]!=w[v]for u,v in E)
  assert tuple(b)==tuple(int(w[u]==w[v])for u,v in U);A[tuple(b)]=w
 assert set(A)==set(itertools.product((0,1),repeat=k))-{forbidden}
 return U
def verify_nand_root(Z):
 U=list(map(tuple,Z['ports']));assert len(U)==3;n=Z['n'];D={i:i for i in range(n)}
 for u,v in U:D[v]=u
 W={edge(D[u],D[v])for u,v in set.union(*pages(Z))}
 assert W==set(itertools.combinations(sorted(set(D.values())),2))and len(set(D.values()))==10
 return (1,1,1)
def verify_mixed_root(Z):
 T=[set(map(tuple,w))for w in Z['positive_pages']];U=list(map(tuple,Z['positive_ports']))
 assert T[0]|T[1]==set(itertools.combinations(range(10),2))-set(U)and len(U)==3
 Q=[set(map(tuple,w))for w in Z['negative_pages']];V=list(map(tuple,Z['negative_ports']))
 D={i:i for i in range(13)}
 for u,v in V:D[v]=u
 assert {edge(D[u],D[v])for u,v in Q[0]|Q[1]}==set(itertools.combinations(sorted(set(D.values())),2))
 M={int(a):b for a,b in Z['right_map'].items()};i,j=Z['seam_indices']
 assert len(V)==3 and len(set(M.values()))==13 and set(M.values())&set(range(10))==set(U[i])=={M[v]for v in V[j]}
 P=[T[j]|{edge(M[a],M[b])for a,b in Q[j]}for j in (0,1)];P[1]-=P[0]
 assert P==pages(Z)
 assert [e for j,e in enumerate(U)if j!=i]+[edge(M[a],M[b])for j,(a,b)in enumerate(V)if j!=Z['seam_indices'][1]]==list(map(tuple,Z['ports']))
 return (0,0,1,1)
for f,source,badfun,target in (
 ('nand.json','negative.json',verify_nand_root,(1,1)),
 ('positive-mixed.json','composed.json',verify_mixed_root,(0,0,1)),
 ('negative-mixed.json','composed.json',verify_mixed_root,(0,1,1))):
 z=load(P0/f);a=load(P0.parent/'2026-12-06-signed-ternary-quotient'/source);bad=badfun(a);U=clear(a,bad)
 assert len(z['operations'])==1 and list(map(tuple,z['old_ports']))==U
 w=z['operations'][0];e=tuple(w['port']);i=U.index(e)
 assert bad[i]==w['value'];bad=bad[:i]+bad[i+1:];assert bad==target
 W=[set(map(tuple,Y))for Y in w['previous_pages']];assert W[0]|W[1]==set.union(*pages(a))
 n=a['n']
 for Y in W:planar(n,Y)
 M=w['old_map']
 if w['value']:
  assert M[e[0]]==M[e[1]] and len(set(M))==n-1 and w['page']==-1
  R=[{edge(M[u],M[v])for u,v in Y}for Y in W];R[1]-=R[0]
 else:
  assert M==list(range(n)) and e not in W[0]|W[1];R=W;R[w['page']].add(e)
 assert R==pages(z)and not R[0]&R[1] and all(u!=v for Y in R for u,v in Y)
 for Y in R:planar(z['n'],Y)
 assert clear(z,bad)==[edge(M[u],M[v])for j,(u,v)in enumerate(U)if i!=j]
 print(f,z['n'],len(R[0]|R[1]),'one forbidden outer phase',bad)
