"""Replay two genuinely different five-way colour cuts on the same native chart."""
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
 a,d=json.loads(Path(__file__).with_name("graph.json").read_text())
 E,P=geom(d);n=d["n"];k=d["old_n"];assert [len(x)for x in P]==[81,81] and (n,k,len(E))==(29,23,162)
 U=[set(map(tuple,q))for q in a["pages"]]
 for h,old,new in d["edits"]:
  old,new=tuple(old),tuple(new);assert h==0 and old[1]<k and new[1]<k
  U[h].remove(old);U[h].add(new)
 assert U==P and len(d["edits"])==2
 O=set(map(tuple,d["old_edges"]));assert len(O)==118 and O=={(u,v)for u,v in E if v<k}
 proper(E,n,d["word9"],9);assert not colourable(range(k),O,8)
 assert {a for a in E if a[0]>=k}==K(range(k,n))-{(n-2,n-1)}
 M=[{u for u in range(k)if(u,v)in E}for v in range(k,n)];assert all(len(a)==5 for a in M)
 def extends(w,J):
  D=[sorted(set(range(9))-{w[u]for u in M[j]})for j in J]
  return any(len(set(z))==len(z)for z in I.product(*D))
 assert [j for j,_ in d["exclusive_modes"]]==[4,5]
 for j,w in d["exclusive_modes"]:
  proper(O,k,w,9);A=[0,1,2,3,j];B=[0,1,2,3,9-j]
  assert not extends(w,A) and extends(w,B)
  assert all(extends(w,A[:i]+A[i+1:])for i in range(5))
  print("native tip",k+j,"genuinely blocks a distinct old word")
 print(n,len(E),[len(z)for z in P],"exact nine; both tips active separately")
