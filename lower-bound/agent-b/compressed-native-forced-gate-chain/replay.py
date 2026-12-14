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
def check(d,shape,preserve_second):
 E,P,O,A,B,H,G=base(d)
 assert (d['n'],len(E),list(map(len,P)))==shape
 w=d['gate_extension'];g=d['forced_reader'];c=d['forced_hue']
 assert g in A and w[g]==c
 proper(G,len(O+A),w,9)
 if preserve_second:
  p=d['first_fixed']
  proper(H,len(O),p,9)
  reader(E,A,O,p)
 M=[{w[u] for u in O if e(u,v) in E} for v in A]; L=M[next(i for i,v in enumerate(A) if v!=g)]
 assert len(L)==3 and c in L and all(a==L for i,a in zip(A,M) if i!=g)
 assert L-M[A.index(g)]=={c} and len(M[A.index(g)])==3
 # If g did not take c, all nine first-reader vertices would avoid L.
 # Their K4 join C5 requires seven colours, not the six outside L.
 R=reader(E,B,O+A,w)
 assert set.union(*R)&set(A)=={g} and sum(g in u for u in R)==5
 # The second reader sees three identical forbidden hues under EVERY
 # first extension of the pinned old word, since g is forced.
 D={a for a in E if not (set(a)&(set(A)-{g}))}
 y=d['second_alone_word']
 proper(D,d['n'],y,9)
 assert y[:len(O)]==w[:len(O)] and y[g]!=c
 assert d['word9'][:len(O)]!=w[:len(O)]
 S={u for v,z in E for u,b in [(v,z),(z,v)]if u in O and b not in O}
 print('nested control:',shape,'actual old contact labels:',len(S),'folds:',len(d['folds']))
z=json.loads(Path(__file__).with_name('graph.json').read_text())
check(z['two_word'],(51,221,[113,108]),True)
check(z['gate_only'],(47,215,[111,104]),False)
