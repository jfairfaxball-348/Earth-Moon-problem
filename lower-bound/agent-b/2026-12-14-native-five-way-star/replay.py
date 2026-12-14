"""Verify the two drawn rank-nine cores and the genuine joint cut."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
def e(a,b):return tuple(sorted((a,b)))
def rotations(P,R,n):
 assert len(R)==n and { (u,v) for u,N in enumerate(R) for v in N} == {(a,b) for x,y in P for a,b in ((x,y),(y,x))}
 assert all(len(set(r))==len(r) for r in R)
 U=set(range(n));D={(a,b) for a,N in enumerate(R) for b in N}
 while U:
  S={min(U)};Q=list(S);f=0
  for v in Q:
   for u in R[v]:
    if u not in S:S.add(u);Q.append(u)
  U-=S
  if len(S)==1:continue
  for a in S:
   for b in R[a]:
    if (a,b) not in D:continue
    f+=1;t=(a,b);x,y=t
    while (x,y) in D:
     D.remove((x,y));x,y=y,R[y][(R[y].index(x)-1)%len(R[y])]
    assert (x,y)==t
  assert len(S)-sum(len(R[v])for v in S)//2+f==2
 assert not D
def check_chain(D,F,n):
 U={0,1,2,5,6,7};V=set(range(11))-U;T=[3,4,8,9,10]
 C=set([(3, 8), (3, 10), (4, 8), (4, 9), (9, 10)]); assert len(C)==5 and all(sum(t in z for z in C)==2 for t in V)
 B=set(combinations(sorted(U),2))|{e(u,v)for u in U for v in V}|C
 L=D['blocks'];back=set();out=set()
 for i,(M,a,b) in enumerate(L):
  assert len(M)==len(set(M))==11
  cut={tuple(z)for z in (a,b)if z}
  assert all(set(z)<=U for z in cut) and bool(a)==bool(i) and bool(b)==(i<len(L)-1)
  if a and b:assert not(set(a)&set(b))
  S=set(M)&back
  if i:
   r,=S;P={M[t] for t in a};N={L[i-1][0][t]for t in L[i-1][2]}
   assert P&N=={r}
   out.add(e(*((P|N)-{r})))
  else:assert not S
  out|={e(M[u],M[v])for u,v in B-cut}
  back|=set(M)
 assert back==set(range(n)) and F==out
def clique8(E,n):
 A=[set()for _ in range(n)]
 for u,v in E:A[u].add(v);A[v].add(u)
 def f(S,k):
  if not k:return True
  S=set(S)
  while len(S)>=k:
   u=S.pop()
   if f(S&A[u],k-1):return True
  return False
 return f(set(range(n)),8)
def main():
 import sys
 d=json.loads(Path(sys.argv[1]).read_text());n=d['n'];k=d['roots'];E={tuple(z)for z in d['edges']}
 P=[{tuple(z)for z in p}for p in d['pages']]
 assert P[0]|P[1]==E and not(P[0]&P[1]) and all(0<=u<v<n for u,v in E) and len(E)==len(d['edges'])
 for p,r in zip(P,d['rot']):rotations(p,r,n)
 assert not clique8(E,n)
 w=d['word9'];assert len(w)==n and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in E)
 F={uv for uv in E if uv[1]<k};assert F=={tuple(z)for z in d['root_edges']};check_chain(d['source_d'],F,k)
 a=d['old_word'];assert len(a)==k and all(0<=c<9 for c in a) and all(a[u]!=a[v]for u,v in F)
 c=k+2;leaves=sorted(set(range(k,n))-{c});b=len(leaves)
 assert 2<=b<=9
 H=[{v for v in range(k)if (v,u)in E}for u in leaves]
 M={v for v in range(k)if (v,c)in E}
 assert list(map(len,H))==[8]*b and len(M)==9-b
 assert {uv for uv in E if uv[0]>=k}=={e(u,c)for u in leaves}
 L=[set(range(9))-{a[v]for v in S}for S in H]
 O=set(range(9))-{a[v]for v in M}
 assert all(len(z)==1 for z in L) and len(O)==b and O==set.union(*L)
 print('exact nine, no K8, n,m',n,len(E),'layers',list(map(len,P)),'star lists',L,O)
if __name__=='__main__':main()
