"""Complete or identify at most three declared ports in verified common page-faces."""
from itertools import combinations
from pathlib import Path
import argparse,json
import networkx as nx

def edge(a,b):return tuple(sorted((a,b)))

def plane(n,E):
 G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(sorted(E))
 ok,H=nx.check_planarity(G)
 if not ok:raise ValueError("page is not planar")
 H.check_structure()
 return [list(H.neighbors_cw_order(u))for u in range(n)]

def complete(data,T,profile):
 n=data['n'];E=set(map(tuple,data['edges']))
 if len(data['pages'])!=2:raise ValueError('need two pages')
 P=[set(map(tuple,p))for p in data['pages']]
 if not (P[0]|P[1]==E and not P[0]&P[1] and all(0<=u<v<n for u,v in E)):raise ValueError('invalid simple edge partition')
 if not (1<=len(T)<=3 and len(T)==len(set(T)) and all(0<=u<n for u in T)):raise ValueError('need 1–3 distinct ports')
 if len(profile)!=len(T):raise ValueError('profile length differs from ports')
 if any(profile[i]==profile[j]and edge(T[i],T[j])in E for i,j in combinations(range(len(T)),2)):
  raise ValueError('profile conflicts with an actual port edge')
 for p in P:plane(n+1,p|{(u,n)for u in T}) # isolated ghost label before adding the star
 C={}
 for u,z in zip(T,profile):C.setdefault(z,[]).append(u)
 f=list(range(n))
 for Q in C.values():
  for v in Q:f[v]=min(Q)
 I={u:i for i,u in enumerate(sorted(set(f)))};M=[I[u]for u in f];N=len(I)
 B=[{edge(M[a],M[b])for a,b in p|set(combinations(sorted(T),2))if M[a]!=M[b]}for p in P]
 B[1]-=B[0]
 R=[plane(N,p)for p in B]
 Q=B[0]|B[1]
 assert all(edge(M[u],M[v])in Q for u,v in E)
 assert all(M[u]==M[v]or edge(M[u],M[v])in Q for u,v in combinations(T,2))
 return dict(n=N,edges=sorted(Q),pages=list(map(sorted,B)),rot=R,old_to_new=M,ports=T,profile=profile,status='COLOUR-UNVERIFIED')

def replay(controls,atlas):
 T=controls['dock']
 prof={}
 def norm(w):
  M={}
  return tuple(M.setdefault(v,len(M))for v in w)
 for w in atlas['live'].values():prof[norm([w[u]for u in T])]=w
 assert set(prof)=={(0,0,0),(0,0,1),(0,1,0),(0,1,1),(0,1,2)}
 for p,w in sorted(prof.items()):
  D=complete(controls,T,p);v=[-1]*D['n']
  for u,z in enumerate(D['old_to_new']):
   assert v[z]in (-1,w[u]);v[z]=w[u]
  assert all(v[a]!=v[b]for a,b in D['edges'])and all(0<=u<9 for u in v)
  print(p,D['n'],len(D['edges']),list(map(len,D['pages'])),'literal nine-word')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('file',type=Path);p.add_argument('--ports',nargs='+',type=int)
 p.add_argument('--profile');p.add_argument('--replay-atlas',type=Path);o=p.parse_args()
 D=json.loads(o.file.read_text())
 if o.replay_atlas:replay(D,json.loads(o.replay_atlas.read_text())[0])
 else:print(json.dumps(complete(D,o.ports,o.profile),separators=(',',':')))
