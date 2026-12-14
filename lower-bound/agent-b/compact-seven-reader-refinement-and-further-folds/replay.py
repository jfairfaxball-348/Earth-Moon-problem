"""Replay Agent A compact palette refinements and literal quotient obstructions."""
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
 def step(A,z):
  if len(A)==k:yield A;return
  for i in range(z+1):yield from step(A+[i],max(i+1,z))
 yield from step([],0)
def linked(E,k):
 if k[0]=="clique":
  C=k[1];assert len(C)==9 and K(C)<=E;return
 _,C,a,R=k
 assert len(C)==8 and a not in C and K(C)<=E
 assert {u for u in C if e(a,u)not in E}=={b for b,_ in R}
 for b,Q in R:
  assert len(Q)==8 and not set(Q)&(set(C)|{a}) and K(Q)<=E
  assert all(e(a,s)in E or e(b,s)in E for s in Q)
  assert any(e(a,s)in E for s in Q) and any(e(b,s)in E for s in Q)
if __name__=="__main__":
 from pathlib import Path
 D=json.loads(Path(__file__).with_name("graph.json").read_text());d=D["chart"];E,_=geom(d);n=d["n"];old=len(d["old_word"]);H={a for a in E if a[1]<old};L=list(range(old,n));proper(E,n,d["word9"],9)
 C=[{u for u in range(old)if e(u,z)in E}for z in L]
 S=sorted(set.union(*C));assert S==d["mask_vertices"] and K(L)<=E and len(L)==7 and all(len(q)==3 for q in C)
 A=[];B=[]
 for w in partitions(len(S)):
  T={};M={i:i for i in range(old)}
  for i,c in zip(S,w):M[i]=T.setdefault(c,i)
  G={e(M[u],M[v])for u,v in H}
  if any(a==b for a,b in G):continue
  G|=K(T.values());V=sorted(set(M.values()))
  if not colourable(V,G,9):continue
  A.append(w);R=[{M[u]for u in q}for q in C]
  if all(q==R[0] and len(q)==3 for q in R):B.append(w)
 assert A==d["old_port_partitions"] and B==[d["good_partition"]]
 J=B[0];ref=[w for w in A if all(w[a]!=w[b]for a,b in I.combinations(range(len(S)),2)if J[a]!=J[b])]
 assert len(ref)==10 and ref==d["refinements"] and list(range(6)) in ref
 for row in D["certificates"]:
  M=list(range(n))
  for a,b in row["joins"]:
   x,y=M[a],M[b];M=[x if z==y else z for z in M]
  N0={x:i for i,x in enumerate(sorted(set(M)))}
  F={e(N0[M[u]],N0[M[v]])for u,v in E};assert len(N0)==row["n"] and len(F)==row["m"]
  assert all(u<v for u,v in F);linked(F,row["link"])
  print("checked literal quotient obstruction",row["joins"],row["n"],len(F))
 assert len(D["certificates"])==7
 print("six support labels, twenty old modes, nine strict refinements survive every good-preserving comparison")
