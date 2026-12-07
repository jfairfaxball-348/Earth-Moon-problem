"""Independent labelled check for compact and grown split-cone capsules."""
import argparse,itertools as it,json
from pathlib import Path
import networkx as nx
from audit_asymmetric_apex import H11,color,e,planarity

def verify_hajos(x):
 P=[set(map(tuple,W))for W in x['base_pages']];n=11;V=set(range(n))
 def donor(P):
  E=set.union(*P);G=nx.Graph(sorted(E));H={u for u,d in G.degree if d==10}
  assert H and H11(E,min(H))==set(range(11));planarity(P,11);return E
 donor(P)
 for t in x['hajos_steps']:
  a,b=t['old_ends'];u,v=t['fresh_ends'];j=t['old_deleted_page'];k=t['fresh_deleted_page']
  Q=[set(map(tuple,W))for W in t['fresh_pages']];donor(Q)
  M=t['fresh_map'];assert len(M)==len(set(M))==11 and M[u]==a and set(M)-{a}==set(range(n,n+10))
  ab=e(a,b);uv=e(u,v);y=M[v];f=e(b,y)
  assert ab in P[j] and uv in Q[k] and f==tuple(t['join'])
  if x.get('common_hinge') is not None:assert a==x['common_hinge']
  R=[{e(M[a0],M[b0])for a0,b0 in Q[s^j^k]if (a0,b0)!=uv}for s in (0,1)]
  P[j].remove(ab);P=[W|R[s]for s,W in enumerate(P)];P[j].add(f);n+=10
  planarity(P,n);assert len(set.union(*P))==50+49*(n-11)//10
 return n,P

def check_file(z):
 n=z['n'];P=[set(map(tuple,z[f'edges_part{j}']))for j in (1,2)];planarity(P,n);E=set.union(*P)
 if 'ports' in z:g,c=z['ports']
 elif 'guard' in z:g,c=z['guard'],z['centre']
 else:
  n0,Q=verify_hajos(z['proof']);assert n0==n and Q==P
  color(z['colouring9'],9,n,E)
  if 'components_without_hinge' in z:
   h=z['proof']['common_hinge'];B=[]
   for W in P:
    G=nx.Graph();G.add_nodes_from(set(range(n))-{h});G.add_edges_from(f for f in W if h not in f)
    B.append(sorted(map(len,nx.connected_components(G))))
   assert B==z['components_without_hinge']
  return (n,len(E),len(P[0]),len(P[1]),'literal exact-nine Hajós donor')
 h=z['apex'];D={f for f in E if not set(f)&{g,c}}
 if 'proof'in z:
  order,old=verify_hajos(z['proof']);assert set.union(*old)==D and set(range(order))==set(range(n))-{g,c}
 else:
  G=nx.Graph(sorted(D));C={u for u,d in G.degree if d==10};assert C and h in H11(D,min(C))and set(map(tuple,z['donor_edges']))==D
 for u in set(range(n))-{h,g,c}:
  assert sum(e(u,w)in E for w in (g,c))==1
 assert e(h,g)not in E and e(h,c)not in E and e(g,c)not in E
 if 'colouring9'in z:color(z['colouring9'],9,n,E)
 A=[]
 for p,q in it.product((0,1),repeat=2):
  R=[W|({e(h,g)}if p==j else set())|({e(h,c)}if q==j else set())for j,W in enumerate(P)]
  try:planarity(R,n)
  except AssertionError:continue
  A.append([p,q])
 return n,len(E),len(P[0]),len(P[1]),A

if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('files',nargs='+',type=Path);p=a.parse_args()
 for f in p.files:print(f.name,check_file(json.loads(f.read_text())),flush=True)
