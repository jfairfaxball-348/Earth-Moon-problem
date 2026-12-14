"""Replay target-preserving native port-feedback chords and exact before/after counts."""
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
def partitions(k):
 def go(w,n):
  if len(w)==k:yield w;return
  for i in range(n+1):yield from go(w+[i],max(n,i+1))
 yield from go([],0)
def board(d):
 E,P=geom(d);n=d["n"];m=d["old_n"];O=list(range(m));U=list(range(m,m+4));V=list(range(m+4,n));assert len(V)==5
 assert {e for e in E if e[0]>=m}==K(U)|join(U,V)|{e(u,v)for u,v in zip(V,V[1:]+V[:1])}
 H={e for e in E if e[1]<m};w=d["old_word"]
 proper(H,m,w,9);proper(E,n,d["word9"],9);assert not colourable(O,H,8)
 A=[{v for v in O if e(v,u)in E}for u in U+V];assert all(len(a)==3 for a in A)
 C=[{w[u]for u in a}for a in A];assert all(a==C[0]for a in C)
 print("native exact-nine control",n,len(E),list(map(len,P)),"support",len(set.union(*A)),"nonclique reader rank seven")
 return H,A
def census(d):
 H,A=board(d);O=list(range(d["old_n"]));U=sorted(set.union(*A));Z=[];B=[]
 for w in partitions(len(U)):
  Q={};J={u:u for u in O}
  for u,c in zip(U,w):J[u]=Q.setdefault(c,u)
  F={e(J[u],J[v])for u,v in H}
  if any(u==v for u,v in F):continue
  F|=K(Q.values())
  if not colourable(sorted(set(J.values())),F,9):continue
  Z.append(w);C=[{J[u]for u in a}for a in A]
  if len(C[0])==3 and all(c==C[0]for c in C):B.append(w)
 return Z,B
if __name__=="__main__":
 from pathlib import Path
 a=json.loads(Path(__file__).with_name("graph.json").read_text());x,y=a["before"],a["after"]
 A,P=geom(x);B,Q=geom(y);m=x["old_n"];assert (x["n"],len(A),y["n"],len(B))==(29,136,29,146)
 assert all(p<=q for p,q in zip(P,Q))
 assert B-A==set(map(tuple,y["added"])) and all(v<m for u,v in B-A)
 X,J=census(x);Y,K0=census(y)
 assert len(X)==436 and len(Y)==142 and set(map(tuple,Y))<=set(map(tuple,X))
 assert J==K0==x["blocking_partitions"] and len(J)==1
 assert sorted(Y)==sorted(y["old_port_partitions"])
 print("native targeted chords; exact old port partitions 436 to 142, one blocking partition retained")
