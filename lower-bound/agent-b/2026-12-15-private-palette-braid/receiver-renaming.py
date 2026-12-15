"""Sufficient private-palette extension test. Failing it is not an exclusion."""
from pathlib import Path
import json,sys
import networkx as nx

def key(u,v):return tuple(sorted((u,v)))

def extend(old,augmented,modules,k):
 n=old['n'];N=augmented['n']
 assert N in (n+1,n+2) and k>=1
 E={tuple(q)for q in old['edges']};F={tuple(q)for q in augmented['edges']}
 assert all(0<=u<v<N for u,v in F)
 assert {q for q in F if max(q)<n}==E
 w=old['word9'][:]
 assert len(w)==n and all(0<=c<k for c in w) and all(w[u]!=w[v]for u,v in E)
 S=set();V={}
 for i,marker in enumerate(modules):
  actual=set(marker['private']);iface=set(marker['interface'])
  assert not actual&iface and all(0<=u<n for u in actual|iface)
  assert not set(V)&actual
  V.update({u:i for u in actual});S.update(iface)
 assert not S&set(V) and set(range(n))==S|set(V)
 for u,v in E:
  for a,b in ((u,v),(v,u)):
   if a in V:
    M=modules[V[a]]
    assert b in M['private'] or b in M['interface']
 # Use any hue globally absent from the interface.
 spare=sorted(set(range(k))-{w[u]for u in S})
 if not spare:return None
 c=spare[0]
 for x in range(n,N):
  target=w[:];possible=True
  for M in modules:
   A=set(M['private']);B={w[u]for u in M['interface']}
   old_neighbours={w[u]for u in A if key(x,u)in F}
   available=sorted(set(range(k))-B-old_neighbours)
   if not available:possible=False;break
   z=available[0]
   for u in A:
    if w[u]==z:target[u]=c
    elif w[u]==c:target[u]=z
  if not possible:continue
  target += [c if u==x else k for u in range(n,N)]
  assert all(target[u]!=target[v]for u,v in F)
  return target
 return None

def sample(path):
 base=json.loads(Path(path).read_text());n=base['n'];P=[set(map(tuple,p))for p in base['pages']]
 assert (n,len(P[0]|P[1]))==(37,174)
 M=[{'interface':row[:2],'private':row[2:]}for row in base['modules']]
 X=[set(),set()]
 for j,p in enumerate(P):
  G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(sorted(p))
  B=nx.PlanarEmbedding();B.set_data(dict(enumerate(base['rot'][j])))
  for K in nx.connected_components(G):
   seen=set()
   if len(K)==1:
    X[j].update(K);continue
   faces=[set(B.traverse_face(u,v,seen))for u in sorted(K)for v in B[u]if (u,v)not in seen]
   if j==0:faces=[F for F in faces if 0 in F]
   X[j].update(max(faces,key=lambda x:(len(x),sorted(x))))
 X[1]-=X[0]
 assert 0 in X[0]
 P=[p|{key(n,u)for u in X[j]}for j,p in enumerate(P)]
 P[0].update({(0,n+1),(n,n+1)})
 for p in P:
  G=nx.Graph();G.add_nodes_from(range(n+2));G.add_edges_from(sorted(p));assert nx.check_planarity(G)[0]
 E=P[0]|P[1];assert not P[0]&P[1]
 w=extend(base,dict(n=n+2,edges=sorted(E)),M,8)
 assert w is not None and all(w[u]!=w[v]for u,v in E)
 print('renaming replay:',n+2,len(E),list(map(len,P)),'proper 9')
if __name__=='__main__':sample(sys.argv[1])
