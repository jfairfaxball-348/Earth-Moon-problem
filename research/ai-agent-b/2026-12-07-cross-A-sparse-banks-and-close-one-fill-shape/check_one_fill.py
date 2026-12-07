"""Finite replay of the one-fill page using only explicit triangle eligibility."""
import base64,gzip,collections as co,itertools as it,json,sys
from pathlib import Path
import networkx as nx

def e(a,b):return tuple(sorted((a,b)))
def case(n,E,S,T,f):
 A=[set()for _ in range(n)];F={e(*x)for x in it.combinations(T,2)};X=list(sorted(E));Y=[]
 for v,w in X:A[v].add(w);A[w].add(v)
 for v,w in X:
  Y+= [(v,w,x)for x in sorted(A[v]&A[w])if x>w and {v,w,x}!=T]
 H=co.defaultdict(set)
 for c in Y:
  for d in it.combinations(c,2):H[d].add(c)
 active=set(X);Q=co.deque(h for h in X if len(H[h])<2)
 while Q:
  h=Q.popleft()
  if h not in active:continue
  active.remove(h)
  for c in tuple(H[h]):
   for d in it.combinations(c,2):
    H[d].discard(c)
    if d in active and len(H[d])<2:Q.append(d)
 if not F<=active:return 'cycle_edge_has_fewer_than_two_eligible_faces'
 for d in F:
  U={int(next(v for v in c if v not in d)in S)for c in H[d]}
  if U!={0,1}:return 'cycle_edge_has_no_eligible_face_on_one_side'
 D=co.Counter(u for a in active for u in a)
 if any(D[u]<3 for u in range(n)):return 'eligible_degree_below_three'
 if len(active)<3*n-6:return 'not_enough_eligible_edges'
 return 'unresolved'
def main(z):
 q=z['target'];n=q['n'];E={tuple(f)for f in q['edges']};G=nx.Graph(E);W=set(range(n))
 assert len(E)==6*n-15
 BS=[set(x)-set(range(20))for x in q['maps']];C=[]
 for b in BS:
  S={x for u in b for x in G[u]}-b;H=G.subgraph(S)
  if nx.is_forest(H):
   assert W-b-S
   C.append((b,S,W-b-S,{u:i for i,Q in enumerate(nx.connected_components(H))for u in Q}))
 assert len(C)==2
 N=[set(G[u])for u in range(n)];F={}
 for x,y in it.combinations(range(n),2):
  if (x,y)in E or len(N[x]&N[y])<2:continue
  J=[]
  for b,S,t,H in C:
   if (x in b and y in t)or(y in b and x in t):J.append(None);continue
   if x in S and y in S and H[x]==H[y]:
    J.append(set(nx.shortest_path(G.subgraph(S),x,y)));continue
   break
  else:F[x,y]=J
 print('One-fill options',sorted(F))
 results={}
 for f,J in sorted(F.items()):
  assert J[0] is None and len(J[1])==3
  b,S,t,_=C[1];T=J[1];k=co.Counter();L=sorted(S-T)
  for mask in range(1<<len(L)):
   A=b|{v for i,v in enumerate(L)if mask>>i&1};B=W-A-T
   assert t<=B
   U={e(x,y)for x,y in E|{f} if x in T or y in T or (x in A)==(y in A)}
   k[case(n,U,A,T,f)]+=1
  print(f,len(L),dict(k));results[f]=dict(k)
 return results
if __name__=='__main__':
    fn=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/'2026-12-07-mix-donor-orders-with-real-cross-bank-trees'/'physical-mixed-445-exact-385.json.gz.b64'
    z=json.loads(gzip.decompress(base64.b64decode(fn.read_text()))) if fn.suffix=='.b64' else json.loads(fn.read_text())
    r=main(z)
    assert list(r)==[(61,149),(149,199),(149,293)]
    assert all(v=={'cycle_edge_has_fewer_than_two_eligible_faces':128}for v in r.values())
