"""Complete both layers to spherical triangulations (no fixed embedding).
Variables represent possible completion edges and triangular faces.
Closed links and the Euler counts make a model sufficient as well as necessary."""
from pathlib import Path
import networkx as nx
from pysat.card import CardEnc,EncType
from pysat.solvers import Cadical195
from time import monotonic
import json,collections,itertools as it,sys
def edge(u,v):return min(u,v),max(u,v)
e=edge
def K(vertices):return set(it.combinations(sorted(vertices),2))

def embedding(V,edges):
 G=nx.Graph();G.add_nodes_from(V);G.add_edges_from(edges)
 ok,B=nx.check_planarity(G)
 if ok:return [list(B.neighbors_cw_order(u)) for u in V]
 return None

def whole(n,E,time,preferred=None):
 assert n>=4 and E and all(0<=u<v<n for u,v in E)
 if len(E)>6*n-12:return None,{'Euler exclusion':True}

 V=range(n);H=sorted(K(V));t=tuple(it.combinations(V,3));C=[];vt=0
 def new():
  nonlocal vt
  vt+=1
  return vt
 x=[{f:new()for f in H}for _ in range(2)]
 y=[{c:new()for c in t}for _ in range(2)]
 def count(a,k,relation,cond=0,kind=EncType.seqcounter):
  nonlocal vt
  Q=getattr(CardEnc,relation)(a,k,top_id=vt,encoding=kind)
  vt=max(vt,Q.nv)
  C.extend([[-cond]+q for q in Q.clauses] if cond else Q.clauses)
 C.extend([x[0][f],x[1][f]]for f in E)
 # Protected K8 pair link: test connectivity on selected REAL edges.
 g=nx.Graph();g.add_nodes_from(V);g.add_edges_from(E)
 nbs={u:set(g[u]) for u in V}
 cliques=list(nx.find_cliques(g))
 if any(len(q)>=9 for q in cliques):return None,{'literal K9 exclusion':True}
 for bank in (q for q in cliques if len(q)==8):
  B=set(bank)
  for a,b in it.combinations(sorted(set(V)-B),2):
   if not B<=nbs[a]|nbs[b]:continue
   f=(a,b)
   if f in E:
    guard=[-x[1][f],-x[0][f]]
   else:
    z=new();guard=[z,-z]
   local=K(B|{a,b})&E
   for bits in range(1<<len(bank)):
    S={a}|{v for i,v in enumerate(bank)if bits>>i&1}
    cut=sorted((u,v)for u,v in local if (u in S)!=(v in S))
    C.extend([guard[p]]+[x[p][e0]for e0 in cut]for p in (0,1))

 a=min(E);C.append([x[0][a]])
 D=[]
 for f in H:
  a,b=x[0][f],x[1][f]
  if f in E:
   z=new();C.append([-a,-b,z]);D.append(z)
  else:
   D.extend((a,b))
 count(D,6*n-12-len(E),'atmost')
 for p in (0,1):
  B=collections.defaultdict(list)
  for t0,z in y[p].items():
   for f in K(t0):
    B[f].append(z);C.append([-z,x[p][f]])
  for f,L in B.items():
   count(L,2,'atmost')
   # Existence of at least two distinct selected faces, conditioned on edge.
   # (No face leaves all clauses false; one face fails its own clause.)
   C.extend([-x[p][f]]+L[:i]+L[i+1:]for i in range(len(L)))
  count(list(x[p].values()),3*n-6,'atmost',kind=EncType.cardnetwrk)
  count(list(x[p].values()),3*n-6,'atleast',kind=EncType.cardnetwrk)
  for u in V:count([x[p][e(u,v)]for v in V if u!=v],3,'atleast')
 start=monotonic();T=start+time;st=collections.Counter();cuts=[]
 with Cadical195(bootstrap_with=C)as Z:
  if preferred:
   P=[set(map(tuple,r))for r in preferred]
   Z.set_phases([z if f in P[p]else -z for p in (0,1)for f,z in x[p].items()])
  while monotonic()<T:
   Z.conf_budget(10000);r=Z.solve_limited()
   if r is None:st['budget slices']+=1;continue
   if not r:return None,dict(st)|{'solver exhausted, unverified':True,'clauses':len(C)+len(cuts)}
   st['pseudomanifolds']+=1
   model=set(Z.get_model());P=[{f for f,z in x[p].items()if z in model}for p in (0,1)]
   assert sum(map(len,P))==6*n-12 and P[0]|P[1]>=E
   O=[E&P[0],E&P[1]-P[0]]
   assert not O[0]&O[1] and O[0]|O[1]==E
   R=[embedding(V,p) for p in O]
   if all(r is not None for r in R):return (O,R),dict(st)|{'clauses':len(C)+len(cuts)}
   # Each actual graph embedding may own each shared real edge either way.
   # Full augmentation must be connected and have a single link cycle at each v.
   inserted=False
   def add(z):
    nonlocal inserted
    cuts.append(z);Z.add_clause(z);inserted=True
   for p in (0,1):
    A=[set()for _ in V];F=[{u:set()for u in V if v!=u}for v in V]
    for u,v in P[p]:A[u].add(v);A[v].add(u)
    for t0,z in y[p].items():
     if z not in model:continue
     for a0 in t0:
      b,c=(u for u in t0 if u!=a0);F[a0][b].add(c);F[a0][c].add(b)
    def component(a,A0):
     U={a};L=[a]
     while L:
      for q in A0[L.pop()]-U:
       U.add(q);L.append(q)
     return U
    U=component(0,A)
    if len(U)<n:
     add([x[p][e(u,v)]for u in U for v in V if v not in U]);st['global connectivity']+=1
    for u in V:
     assert all(len(F[u][v])==2 for v in A[u])
     L=component(min(A[u]),F[u])
     if len(L)<len(A[u]):
      a,b=min(L),min(A[u]-L)
      add([-x[p][e(u,a)],-x[p][e(u,b)]]+[y[p][tuple(sorted((u,v,w)))]for v in L for w in V if w not in L and w!=u])
      st['vertex link connectivity']+=1
   assert inserted,'single closed links and Euler=2 must have verified'
 return None,dict(st)|{'clauses':len(C)+len(cuts)}
def main():
 import argparse
 p=argparse.ArgumentParser()
 p.add_argument('input',type=Path,help='A JSON labelled graph or list of graphs with n and edges (optional known or partial pages as phase hints)')
 p.add_argument('--seconds-per-graph',type=float,default=30)
 p.add_argument('--first-result',type=Path)
 a=p.parse_args()
 graphs=json.loads(a.input.read_text())
 if isinstance(graphs,dict):graphs=[graphs]
 for g in graphs:
  n=g['n'];E=set(map(tuple,g['edges']))
  receipt,st=whole(n,E,a.seconds_per_graph,g.get('pages'))
  print(f'{n}/{len(E)}: '+('TWO LAYERS FOUND' if receipt else 'NO MODEL CERTIFIED'),st,flush=True)
  if receipt and a.first_result:
   pages,rot=receipt
   a.first_result.write_text(json.dumps(dict(n=n,edges=sorted(E),pages=list(map(sorted,pages)),rot=rot),separators=(',',':'))+'\n')
   break

if __name__=='__main__':main()
