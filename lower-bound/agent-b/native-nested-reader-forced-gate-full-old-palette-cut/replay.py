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
def check_control(d):
 E,P,O,A,B,H,G=base(d);assert (d["n"],len(E),list(map(len,P)))==(50,214,[109,105])
 w=d["nested_block"];p=d["initial_block"];full=d["word9"]
 proper(H,len(O),p,9);proper(G,len(O+A),w,9);reader(E,A,O,p);T=reader(E,B,O+A,w)
 assert sum(len(set(t)&set(A))for t in T)==6
 assert full[:len(O)]==w[:len(O)]
 print("nested control: 50/214; blocks one first extension but not that underlying old palette")
def check_gate(d):
 E,P,O,A,B,H,G=base(d);assert (d["n"],len(E))==(53,221)
 w=d["gate_extension"];p=d["first_fixed"];j=d["forced_reader"];c=d["forced_hue"]
 assert j in A and w[j]==c
 proper(H,len(O),p,9);proper(G,len(O+A),w,9);reader(E,A,O,p)
 M=[{w[u]for u in O if e(u,v)in E}for v in A];L=M[0 if A[0]!=j else 1]
 assert len(L)==3 and c in L and all(a==L for i,a in zip(A,M)if i!=j)
 assert L-M[A.index(j)]=={c} and (M[A.index(j)]-L) and len(M[A.index(j)])==3
 # With original old labels fixed, every reader other than j excludes L.
 # If j does not take c, ALL nine vertices must use only six hues,
 # contradicting the actual K4 join C5. Thus j is forced to take c.
 T=reader(E,B,O+A,w)
 assert set.union(*T)&set(A)=={j} and sum(j in z for z in T)==5
 # Every contact of the second reader is fixed by the old word or
 # the forced gate, so every first extension is obstructed by the second.
 assert d["word9"][:len(O)]!=w[:len(O)]
 print("forced gate:",d["n"],len(E),list(map(len,P)),"one fixed gate hue blocks ALL extensions of the original old word")
if __name__=="__main__":
 z=json.loads(Path(__file__).with_name("graph.json").read_text());check_control(z["nested_control"]);check_gate(z["forced_gate"])
