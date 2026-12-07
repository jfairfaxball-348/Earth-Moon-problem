import base64,gzip,itertools as it,json,sys
from pathlib import Path
import networkx as nx

def e(u,v):
 assert u!=v
 return tuple(sorted((u,v)))

def clique(U):return set(it.combinations(sorted(U),2))

def plane(P,n):
 assert not P[0]&P[1]
 for W in P:
  G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(W);a,C=nx.check_planarity(G);assert a;C.check_structure()

def h11(E):
 G=nx.Graph(sorted(E));J={u for u,d in G.degree if d==10};C=G.subgraph(set(G)-J)
 assert len(G)==11 and len(E)==50 and len(J)==6 and len(C)==5 and nx.is_connected(C)and all(d==2 for u,d in C.degree)

def run(f):
 z=json.loads(gzip.decompress(base64.b64decode(Path(f).read_text())));b=z['base'];n=b['n'];assert n==19;P=[set(map(tuple,b[f'edges_part{j}']))for j in (1,2)]
 A=set(range(11));B=set(b['k9_lobe']);h=b['hinge'];assert A&B=={h}and len(B)==9
 E=set.union(*P);Q=tuple(b['deleted_q_edge']);K=tuple(b['deleted_k9_edge']);bridge=tuple(b['literal_bridge'])
 G={f for f in E if set(f)<=A};h11(G|{Q});assert {f for f in E if set(f)<=B}==clique(B)-{K}
 assert set(Q)&set(K)=={h} and bridge==e(next(iter(set(Q)-{h})),next(iter(set(K)-{h})))
 assert E==G|(clique(B)-{K})|{bridge} and len(E)==85
 plane(P,n)
 for s in z['steps']:
  u,v=s['anchor'],s['detached'];old=tuple(s['deleted_edge']);j=s['active_sheet']
  assert old==e(u,v)and old in P[j]
  P[j].remove(old);G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(P[j]);assert not nx.has_path(G,u,v)
  W=[set(map(tuple,Q0))for Q0 in s['new_donor_source_pages']];a,b=s['local_deleted_k9_edge'];plane(W,9)
  assert set.union(*W)==clique(range(9))-{e(a,b)}
  M=s['local_map'];assert M[a]==u and set(M)=={u}|set(range(n,n+8))and len(set(M))==9
  for k in (0,1):P[k]|={e(M[x],M[y])for x,y in W[k^s['flip']]}
  f=e(v,M[b]);assert f==tuple(s['new_bridge']) and f not in P[0]|P[1]
  P[j].add(f);n+=8;plane(P,n)
  G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(P[j]-{f});assert not nx.has_path(G,*f)
 assert n==z['n']==19+8*len(z['steps']);assert len(set.union(*P))==85+35*len(z['steps'])
 assert P==[set(map(tuple,z[f'edges_part{j}']))for j in (1,2)]
 c=z['colouring9'];assert len(c)==n and set(c)<=set(range(9))and all(c[u]!=c[v]for u,v in set.union(*P))
 assert z['cone_slack']==5*n-6-len(set.union(*P))
 print(n,len(set.union(*P)),list(map(len,P)),z['cone_slack'])
if __name__=='__main__':
 for f in sys.argv[1:]:run(f)
