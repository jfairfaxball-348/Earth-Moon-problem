"""Standard-library checks for a five-tip fixed-word obstruction and its native layers."""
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
 D=json.loads(Path(__file__).with_name("graph.json").read_text())
 E,P=geom(D);n=D["n"];k=D["old_n"];assert (n,k,len(E))==(58,49,287)
 assert [len(p)for p in P]==[161,126];proper(E,n,D["word9"],9)
 H={e for e in E if e[1]<k};assert len(H)==220
 old=D["old_word"];proper(H,k,old,9)
 floor=D["rank9_floor"];U=floor["vertices"];Q=set(map(tuple,floor["edges"]))
 assert len(U)==15 and len(Q)==69 and Q<=H and set(U)=={x for e in Q for x in e}
 assert not colourable(U,Q,8)
 C=list(range(k,k+4));T=list(range(k+4,n));assert len(T)==5
 R={e for e in E if k<=e[0]};assert R==K(C)|join(C,T)
 M={u:{v for v in range(k)if e(u,v)in E}for u in C+T}
 assert [len(M[u])for u in C+T]==[4]*4+[5]*5
 D0=set(D["common_blocked"]);A=set(range(9))-D0
 assert len(A)==5 and len(D0)==4 and set(D["tip_extras"])==A
 L={u:set(range(9))-{old[v]for v in M[u]}for u in C+T}
 assert all(L[u]==A for u in C)
 assert all(L[u]==A-{a}for u,a in zip(T,D["tip_extras"]))
 def extend(S):
  return any(all(L[u]-set(w)for u in S)for w in I.permutations(sorted(A),4))
 assert not extend(T)
 assert all(extend([v for v in T if v!=u])for u in T)
 # Removing a core vertex frees two hues; each tip omits just one.
 assert all(L[u]& (A-set(w))for u in T for w in I.permutations(sorted(A),3))
 print("native exact nine",n,len(E),[len(x)for x in P],"sparse 9 rank floor",len(U),len(Q))
 print("five tips jointly reject the old word; every proper reader subset extends")
