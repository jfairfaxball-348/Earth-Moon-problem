"""Replay the native actual-held edge and its three-state four-port relation."""
import json,itertools as I,sys

def e(a,b):return tuple(sorted((a,b)))
def K(V):return set(I.combinations(sorted(V),2))
def join(A,B):return {e(a,b)for a,b in I.product(A,B)}
def edges(d):
 E=set(map(tuple,d['edges']));n=d['n']
 assert len(E)==len(d['edges'])and all(0<=a<b<n for a,b in E)
 return E
def geom(d):
 E=edges(d);n=d['n'];P=[set(map(tuple,p))for p in d['pages']]
 assert len(P)==2 and P[0]|P[1]==E and not(P[0]&P[1])
 assert len(d['rot'])==2
 for F,R in zip(P,d['rot']):
  assert len(R)==n and all(len(a)==len(set(a))for a in R)
  A={(a,b)for v,w in F for a,b in [(v,w),(w,v)]}
  assert A=={(u,v)for u,row in enumerate(R)for v in row}
  V=set(range(n))
  while V:
   u=V.pop();W=[u]
   for v in W:
    for a in R[v]:
     if a in V:V.remove(a);W.append(a)
   Q={a for a in A if a[0]in W};m=len(Q)//2;f=0
   while Q:
    s=z=next(iter(Q));f+=1
    while z in Q:
     Q.remove(z);x,y=z;z=y,R[y][R[y].index(x)-1]
    assert z==s
   if m:assert len(W)-m+f==2
 return E,P
def proper(E,n,w,k):
 assert len(w)==n and set(w)==set(range(k))and all(w[a]!=w[b]for a,b in E)
def colourable(Z,E,k):
 A={u:{v for v in Z if v!=u and e(u,v)in E}for u in Z};W={}
 def walk(t):
  if len(W)==len(Z):return True
  F={u:{W[v]for v in A[u]if v in W}for u in Z if u not in W}
  u=max(F,key=lambda u:(len(F[u]),len(A[u]),-u))
  for c in range(min(t+1,k)):
   if c not in F[u]:
    W[u]=c
    if walk(max(c+1,t)):return True
    W.pop(u)
  return False
 return walk(0)
if __name__=="__main__":
 from pathlib import Path
 D=json.loads(Path(__file__).with_name("graph.json").read_text());E,P=geom(D);n=D["n"];u,v=D["ports"];x,y=D["probes"]
 assert (n,len(E),[len(p)for p in P])==(19,89,[44,45]);assert e(u,v) in P[1] and e(x,y)not in E
 L=set(range(n))-{x,y};H={a for a in E if set(a)<=L};assert H-{e(u,v)}==set(map(tuple,D["old_edges"]))
 assert all(e(x,a)in E or e(y,a)in E for a in L)
 assert not colourable(sorted(L),H,8);proper(E,n,D["word9"],9)
 h=E-{e(u,v)}
 for a,b in ((0,0),(1,0),(1,1)):
  w=D[f"word_{a}_{b}"];assert len(w)==n and all(0<=c<9 for c in w)
  assert all(w[i]!=w[j]for i,j in h) and (w[u]==w[v])==bool(a) and (w[x]==w[y])==bool(b)
 K8=set(D["old_clique"]);assert len(K8)==8 and K8<=L and K(K8)<=H
 print(n,len(E),[len(p)for p in P],"exact nine; held input difference forces output difference")
 print("without held edge, exactly three port states checked; quotient of held version contains K9")
