"""Replay the two selectors, exact ten argument, and literal changed cell drawings."""
import base64,gzip,itertools as it,json,sys
from pathlib import Path
import networkx as nx
def e(u,v):
 assert u!=v
 return tuple(sorted((u,v)))
def plane(W,n):
 G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(W);b,R=nx.check_planarity(G);assert b;R.check_structure()
 return G
def color(w,k,n,E):
 assert len(w)==n and set(w)<=set(range(k))and all(w[u]!=w[v]for u,v in E)
def H11(V,E):
 H=nx.Graph();H.add_nodes_from(V);H.add_edges_from(E);K={u for u,d in H.degree if d==10};R=H.subgraph(V-K)
 assert len(V)==11 and len(E)==50 and len(K)==6 and nx.is_connected(R)and all(d==2 for u,d in R.degree)
def run(f):
 w=json.loads(gzip.decompress(base64.b64decode(Path(f).read_text())));q=w['target'];C=[set(map(tuple,W))for W in w['canonical_center_pages']]
 A=set(range(1,12));B=set(range(12,23));C0=set.union(*C)
 X={u for u in A if e(0,u) not in C0};Y={u for u in B if e(0,u) not in C0}
 assert not C[0]&C[1] and len(X)==5 and len(Y)==7 and len(C0)==110
 H11(A,{f for f in C0 if set(f)<=A});H11(B,{f for f in C0 if set(f)<=B})
 S=[{f for f in W if set(f)<=B|{0}}for W in C];assert list(map(len,S))==[27,27]
 R0,R1=[plane(W,23).subgraph(B|{0})for W in S];assert R0.degree[0]==0 and R1.degree[12]==0 and 12 in Y
 assert nx.is_connected(R0.subgraph(B)) and nx.is_connected(R1.subgraph((B|{0})-{12}))
 F=[W.copy()for W in C];Z=set(C0);seen=set();count=0;removed_alias=0;coltotal=0;from_b=0;columns={}
 for b in w['cells']:
  x,y,c=b['row'],b['column'],b['ghost'];k=b['offset'];assert x in X and y in Y and (x,y)not in seen;seen.add((x,y))
  V=set(range(k,k+11));P=[set(map(tuple,W))for W in b['pages']]
  W=set.union(*P);assert not P[0]&P[1] and len(W)==61
  Q={f for f in W if set(f)<=V};H11(V,Q)
  H={e(y if u==c else u,y if v==c else v)for u,v in W}
  assert len(H)==61
  for u in V:assert sum(e(u,k0)in H for k0 in (0,x,y))==1
  assert sum(x in f for f in H)==1
  assert not Z&H;Z|=H
  for i in (0,1):F[i]|=P[i]
  total=sum(y in f for f in W);count+=total;coltotal+=sum(y in f for f in H);columns[y]=columns.get(y,0)+total
  removed_alias+=int(all(c not in f for f in W))
  if b['source']!='A':
   from_b+=1
   assert any((lambda G:all(not nx.has_path(G,x,v)for v in (0,y)))(plane(P[i],1+max(c,*V)))for i in (0,1))
 assert seen==set(it.product(X,Y))
 E=set(map(tuple,q['edges']));assert Z==E and q['n']==408 and len(E)==2245
 V=sorted({u for W in F for f in W for u in f});I={u:i for i,u in enumerate(V)}
 P=[set(map(tuple,w[f'edges_part{i}']))for i in (1,2)];M=w['quotient_map'];n=w['n']
 assert n==len(V)==443-removed_alias and not P[0]&P[1] and P==[{e(I[u],I[v])for u,v in W}for W in F]
 assert {e(M[u],M[v])for W in P for u,v in W}==E and count==w['native_column_spokes']
 color(q['colouring10'],10,408,E);color(w['colouring9'],9,n,set.union(*P))
 for W in P:plane(W,n)
 print(q['n'],len(E),n,list(map(len,P)),count,coltotal-count,removed_alias,from_b,sorted(columns.items()))
if __name__=='__main__':run(sys.argv[1])
