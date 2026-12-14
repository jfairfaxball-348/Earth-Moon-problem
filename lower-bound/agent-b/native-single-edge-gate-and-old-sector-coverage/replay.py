"""Verify nested readers, including a forced gate that blocks an entire old palette."""
from pathlib import Path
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
def reader(E,C,old,w):
 assert len(C)==9;A=C[:4];R=C[4:]
 assert {e for e in E if set(e)<=set(C)}==K(A)|join(A,R)|{e(a,b)for a,b in zip(R,R[1:]+R[:1])}
 T=[{x for x in old if e(x,u)in E}for u in C]
 assert all(len(s)==3 for s in T)
 U=[{w[v]for v in S}for S in T]
 assert len(U[0])==3 and all(s==U[0]for s in U)
 return T
def base(d):
 E,P=geom(d);n=d["n"];O=d["old_labels"];A=d["first_readers"];B=d["second_readers"];assert O+A+B==list(range(n))
 K0={tuple(a)for a in d["rank_floor"]};R=sorted({u for z in K0 for u in z})
 assert K0<=E and len(K0)==69 and len(R)==15 and not colourable(R,K0,8)
 proper(E,n,d["word9"],9)
 H={e for e in E if set(e)<=set(O)};G={e for e in E if set(e)<=set(O+A)}
 return E,P,O,A,B,H,G
def canon(word):
 c={}
 return tuple(c.setdefault(x,len(c)) for x in word)
def sector(d,E,O,A,B,w,C):
 g=d["forced_reader"];c=d["forced_hue"]
 L=[{w[u] for u in O if e(u,v)in E}for v in A];F=L[next(i for i,v in enumerate(A)if v!=g)]
 assert len(F)==3 and c in F
 for v,M in zip(A,L):
  assert (F-M)==({c}if v==g else set())
 assert {u for u in A for v in B if e(u,v)in E}=={g}
 W=w+[0]*(g-len(O))+[c]
 J=[{W[u]for u in O+[g]if e(u,v)in E}for v in B]
 assert sorted(set.intersection(*J))==C and len(C)>=3
 # A first extension must assign c at g, else seven colours fit in six.
 # The indicated common forbidden hues then block all second extensions.
def one(d):
 E,P,O,A,B,H,G=base(d);assert(d["n"],len(E),list(map(len,P)))==(51,221,[117,104])
 w=d["gate_extension"];g=d["forced_reader"];c=d["forced_hue"];assert w[g]==c
 proper(G,len(O+A),w,9)
 reader(E,A,O,d["first_fixed"])
 reader(E,B,O+A,w)
 sector(d,E,O,A,B,w[:len(O)],[1,2,8])
 assert sum(e(g,v)in E for v in B)==1
 print("single actual cross-reader link, native 51/221")
def several(d):
 E,P,O,A,B,H,G=base(d);assert(d["n"],len(E),list(map(len,P)))==(47,226,[117,109])
 E0=set(map(tuple,d["original_edges"]));assert E0<=E and len(E-E0)==11
 P0=set(d["old_support"]);assert P0=={u for u in O for v in A+B if e(u,v)in E0}
 for U in (A,B):
  assert {q for q in E if set(q)<=set(U)}==K(U[:4])|join(U[:4],U[4:])|{e(a,b)for a,b in zip(U[4:],U[5:]+U[4:5])}
 K0=set()
 for w,C in d["blocked_cases"]:
  proper(H,len(O),w,9)
  sector(d,E,O,A,B,w,C)
  K0.add(canon(w[u]for u in sorted(P0)))
 assert len(K0)==len(d["blocked_cases"])==16
 print("16 distinct pinned old interface partitions blocked, native 47/226")
if __name__=="__main__":
 z=json.loads(Path(__file__).with_name("graph.json").read_text());one(z["single_cross_edge"]);several(z["broader_old_sector"])
