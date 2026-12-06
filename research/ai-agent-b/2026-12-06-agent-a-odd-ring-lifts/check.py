"""Check the exact-ten odd-ring quotients and their physical planar lifts."""
import gzip,itertools,json
from pathlib import Path
import networkx as nx
p=Path(__file__).resolve().parent
data=json.loads(gzip.decompress((p/'lifts.json.gz').read_bytes()))
def e(u,v):return tuple(sorted((u,v)))
def planar(n,W):
 G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(W);q,R=nx.check_planarity(G);assert q;R.check_structure()
def parent(z):
 t=z['abstract_target'];A=t['n'];w=t['colouring10'];U=list(map(tuple,t['flags']))
 q=z['source_negative'];Np=[set(map(tuple,W))for W in q['pages']];Pp=[set(map(tuple,W))for W in z['source_positive']]
 P=Pp[0]|Pp[1];N=Np[0]|Np[1]
 for W in Pp:planar(10,W)
 for W in Np:planar(12,W)
 X=[e(u,v)for u,v in itertools.combinations(range(10),2)if (u,v)not in P]
 assert len(X)==2 and len(set(sum((list(W)for W in X),[])))==4
 V=list(map(tuple,q['flags']));D={i:i for i in range(12)}
 for u,v in V:D[v]=u
 assert len(set(D.values()))==10 and {e(D[u],D[v])for u,v in N}==set(itertools.combinations(sorted(set(D.values())),2))
 C={int(u):v for u,v in q['compact_map'].items()};rev={v:u for u,v in C.items()}
 F=set();S=set()
 for f,i,j,M0 in t['clauses']:
  Y=P if f==0 else N;M={int(u):v for u,v in M0.items()}
  if f==1:M={u:M[rev[u]]for u in range(12)}
  W=X if f==0 else V
  assert [e(M[u],M[v])for u,v in W]==[U[i],U[j]]
  assert len(set(M.values()))==len(M)
  S.add((f,i,j));F|={e(M[u],M[v])for u,v in Y}
 k=len(U);assert k%2==1 and S=={(f,i,(i+1)%k)for f in (0,1)for i in range(k)}
 assert len(U)*87==len(F) and len(w)==A and set(w)==set(range(10))and all(w[u]!=w[v]for u,v in F)
 # Each opposite signed pair on a ring edge means exactly one of
 # the two flags is equal; an odd cycle cannot alternate Boolean bits.
 G=nx.Graph();G.add_nodes_from(range(A));G.add_edges_from(F)
 assert max(map(len,nx.find_cliques(G)))<=8
 return F
for z in data:
 n=z['n'];P=[set(map(tuple,z[f'edges_part{j}']))for j in (1,2)]
 assert not P[0]&P[1]
 for W in P:planar(n,W)
 E=P[0]|P[1];F=parent(z);M=z['quotient_map'];c=z['colouring9']
 assert len(M)==n and set(M)==set(range(z['quotient_order']))
 assert {e(M[u],M[v])for u,v in E}==F
 assert len(c)==n and min(c)>=0 and max(c)<9 and all(c[u]!=c[v]for u,v in E)
 B=[tuple(u for u,v in enumerate(M)if a==v)for a in sorted(set(M))]
 assert sorted(W for W in B if len(W)>1)==list(map(tuple,z['split_classes']))
 print('Verified physical lift:',n,len(E),'quotient exact ten:',z['quotient_order'],len(F))
