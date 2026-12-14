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
def words(V,E,k,K):
 I={v:i for i,v in enumerate(V)};n=len(V);nei=[[]for v in V]
 for u,v in E:nei[I[u]].append(I[v]);nei[I[v]].append(I[u])
 yes=(1<<k)-1;allow=[yes]*n;w=[-1]*n;assigned=0
 K=list(K);assert len(K)<=k and all(e(*uv) in E for uv in combinations(K,2))
 for c,v in enumerate(K):
  i=I[v];w[i]=c;assigned|=1<<i
  for j in nei[i]:allow[j]&=~(1<<c)
 def dfs(S):
  U=((1<<n)-1)^S
  if not U:yield tuple(w);return
  i=-1;T=U;hit=10000
  while T:
   b=T&-T;T-=b;j=b.bit_length()-1
   h=allow[j].bit_count()*n - len(nei[j])
   if h<hit:i=j;hit=h
  A=allow[i]
  while A:
   b=A&-A;A-=b;w[i]=b.bit_length()-1
   L=[j for j in nei[i] if not(S>>j&1) and allow[j]&b]
   for j in L:allow[j]^=b
   yield from dfs(S|(1<<i))
   for j in L:allow[j]^=b
  w[i]=-1
 yield from dfs(assigned)
def clique(V,E):
 for k in reversed(range(1,min(9,len(V))+1)):
  for s in combinations(V,k):
   if all(e(*uv) in E for uv in combinations(s,2)):return s
def main():
 import sys,itertools
 d=json.loads(Path(sys.argv[1]).read_text());q=d['source_d'];n=d['n'];k=d['roots'];F={tuple(x)for x in d['root_edges']};E={tuple(x)for x in d['edges']}
 P=[{tuple(x)for x in p}for p in d['pages']]
 assert P[0]|P[1]==E and not P[0]&P[1] and F=={x for x in E if x[1]<k} and F=={tuple(x)for x in q['edges']}
 for p,r in zip(P,d['rot']):rotations(p,r,n)
 w=d['word9'];assert len(w)==n and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in E)
 a=d['old_word'];assert len(a)==k and all(0<=c<9 for c in a) and all(a[u]!=a[v]for u,v in F)
 R=[{v for v in range(k)if (v,i)in E}for i in range(k,n)]
 assert n==k+2 and all(len(r)==8 for r in R) and (k,k+1)in E
 assert len({a[v]for v in R[0]})==8 and {a[v]for v in R[0]}=={a[v]for v in R[1]}
 assert not any(all(e(*f) in E for f in combinations(V,2)) for V in combinations(range(n),8))
 print('layers',list(map(len,P)),'joint word leaves hue',set(range(9))-{a[v]for v in R[0]},flush=True)
 assert len(q['blocks'])==2
 S,T=[set(b[0])for b in q['blocks']];r,=S&T
 X,Y=[{uv for uv in F if set(uv)<=U}for U in (S,T)]
 uv,=F-X-Y
 x,=set(uv)&S;y,=set(uv)&T
 assert S|T==set(range(k))
 for U,H,z in ((S,X,x),(T,Y,y)):
  J=H|{e(r,z)};assert len(J)==50
  C=next(g for g in combinations(sorted(U),6)if set(combinations(g,2))<=J and all(e(v,c)in J for v in U-set(g)for c in g))
  W=U-set(C);D={t for t in J if set(t)<=W}
  assert len(D)==5 and all(sum(v in t for t in D)==2 for v in W)
  # Each 2-regular simple graph on five vertices is a C5.
 # The old graph is the Hajós join of two K6+C5, hence not eight-colourable.
 K=(r,)+next(C for C in combinations(sorted(S-{r}),6)if all(e(*z)in X for z in combinations((r,)+C,2)))
 def table(U,H,t,K):
  V=sorted(U);I={v:i for i,v in enumerate(V)};A=Counter()
  I0=[I[v]for v in R[0]&U];I1=[I[v]for v in R[1]&U]
  for w in words(V,H,9,K):
   p=sum(1<<s for s in {w[j]for j in I0});q=sum(1<<s for s in {w[j]for j in I1})
   A[(w[I[t]],p,q)]+=1
  return A
 A=table(S,X,x,K);B=table(T,Y,y,(r,));print('normalized block counts',K,len(A),sum(A.values()),len(B),sum(B.values()),flush=True)
 total=fail=0
 for (t,p,q),a in A.items():
  for (u,c,d),b in B.items():
   if t==u:continue
   total+=a*b
   if p|c==q|d and (p|c).bit_count()==8:fail+=a*b
 assert (total,fail)==(9828000,21600)
 print('root words',total,'excluded only by bridge',fail,'extend',total-fail)
if __name__=='__main__': main()
