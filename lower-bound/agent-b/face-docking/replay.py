"""Replay a K8-free exact-nine native triangle with a genuinely joint cut."""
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

def replay(d):
    n=d['n'];old=d['host'];b=old['n'];E=set(map(tuple,d['edges']))
    P=[set(map(tuple,p))for p in d['pages']]
    assert n==b+3 and len(E)==len(d['edges']) and all(0<=u<v<n for u,v in E)
    assert P[0]|P[1]==E and not P[0]&P[1]
    for p,r in zip(P,d['rot']):rotations(p,r,n)
    assert not clique8(E,n)
    F={e for e in E if e[1]<b};assert F==set(map(tuple,old['edges']))
    check_chain(old,F,b)
    w=d['word9'];a=d['old_word']
    assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E)
    assert len(a)==b and set(a)==set(range(9)) and all(a[u]!=a[v]for u,v in F)
    T=set(combinations(range(b,n),2))
    assert {z for z in E if b<=z[0]}==T and T<=P[d['comparison_page']]
    R=set(d['reserved']);assert len(R)==2 and R<=set(range(9))
    exact_extensions=[]
    for j,u in enumerate(range(b,n)):
        N={v for v in range(b)if (v,u)in E}
        assert len(N)==7 and {a[v]for v in N}==set(range(9))-R
        assert N=={v for v,h in d['mounts'][j]}
        for v,h in d['mounts'][j]:assert (v,u)in P[h]
    # Each proper subset of the actual comparisons is a path or simpler
    # and extends a with its two common available hues; the full K3 cannot.
    from itertools import product
    for z in T:
        assert any(all(W[u-b]!=W[v-b]for u,v in T-{z})for W in product(R,repeat=3))
    assert not any(all(W[u-b]!=W[v-b]for u,v in T)for W in product(R,repeat=3))
    print('verified K8-free nine-chromatic chart',n,len(E),list(map(len,P)),'triangle lists',sorted(R))

if __name__=='__main__':
    import sys
    replay(json.loads(Path(sys.argv[1]).read_text()))
