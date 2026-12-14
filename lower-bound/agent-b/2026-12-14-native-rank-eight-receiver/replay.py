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
def equality(path,receipt=None):
 d=json.loads(Path(path).read_text());n=d['n'];k=d['roots'];E={tuple(z)for z in d['edges']};P=[{tuple(z)for z in p}for p in d['pages']]
 assert P[0]|P[1]==E and not(P[0]&P[1]) and all(0<=u<v<n for u,v in E) and len(E)==len(d['edges'])
 for p,R in zip(P,d['rot']):rotations(p,R,n)
 w=d['word9'];assert len(w)==n and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in E)
 F={z for z in E if z[1]<k};assert F=={tuple(z)for z in d['base_edges']}
 A=[{u for u in range(k)if (u,v)in E}for v in range(k,n)];assert n==k+8 and all(len(T)==2 for T in A)
 miss=e(d['new_receiver'],*d['missed'])
 assert {z for z in E if z[0]>=k}==set(combinations(range(k,n),2))-{miss}
 K=(0,1,2,4,6,7,8,9);assert next(words(list(range(k)),F,8,K),None) is None
 counts=Counter();examples={}
 a=d['old_word'];assert len(a)==k and all(0<=c<9 for c in a) and all(a[u]!=a[v]for u,v in F)
 assert all({a[u]for u in N}==set(d['reserved']) for N in A)
 for w in words(list(range(k)),F,9,K):
  S=[{w[u]for u in T}for T in A]
  k0='forced' if len(S[0])==2 and all(s==S[0]for s in S)else 'optional'
  counts[k0]+=1;examples.setdefault(k0,w)
 print(n,len(E),list(map(len,P)),'unlinked pair',miss,'states',dict(counts))
 if receipt:Path(receipt).write_text(json.dumps(dict(pinned=K,counts=counts,examples=examples),separators=(',',':'))+'\n')
def panel(path,receipt=None):
 d=json.loads(Path(path).read_text());n=d['n'];k=d['roots'];E={tuple(z)for z in d['edges']};P=[{tuple(z)for z in p}for p in d['pages']]
 assert P[0]|P[1]==E and not(P[0]&P[1]) and all(0<=u<v<n for u,v in E) and len(E)==len(d['edges'])
 for p,R in zip(P,d['rot']):rotations(p,R,n)
 w=d['word9'];assert len(w)==n and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in E)
 F={z for z in E if z[1]<k};assert F=={tuple(z)for z in d['root_edges']}
 T={z for z in E if z[0]>=k};C=set(d['panel_cycle']);K=set(d['panel_clique']);assert len(K)==len(C)==5 and K|C==set(range(k,n))
 H={z for z in T if set(z)<=C};assert len(H)==5 and all(sum(v in z for z in H)==2 for v in C)
 assert T==H|{e(u,v)for u in K for v in C}|set(combinations(sorted(K),2))
 root=d['common_carrier'];other={}
 for u,v,h in d['taps']:
  assert v in range(k,n) and u!=root and 0<=u<k and e(u,v) in P[h] and v not in other
  other[v]=u
 assert len(other)==10 and {z for z in E if z[0]<k<=z[1]}=={(u,v)for v,a in other.items()for u in (a,root)}
 carrier=[root]+sorted(set(other.values()));assert len(carrier)==4
 pin=(0,1,2,4,6,7,8,9)
 assert next(words(list(range(k)),F,8,pin),None) is None
 D={v:{b if v==a else a for a,b in T if v in (a,b)}for v in range(k,n)}
 def can(w):
  V=set(range(k,n));L={v:set(range(9))-{w[0],w[carrier.index(other[v])]}for v in V}
  def f(V,L):
   if not V:return True
   v=min(V,key=lambda j:(len(L[j]),-len(D[j])))
   for c in sorted(L[v]):
    X={j:L[j]-({c}if j in D[v]else set())for j in V-{v}}
    if f(V-{v},X):return True
   return False
  return f(V,L)
 memo={};counts=Counter();examples={}
 def pat(w):
  M={};return tuple(M.setdefault(w[u],len(M))for u in carrier)
 a=d['old_word'];assert len(a)==k and all(0<=v<9 for v in a) and all(a[u]!=a[v]for u,v in F)
 assert not can(pat(a))
 for w in words(list(range(k)),F,9,pin):
  h=pat(w)
  if h not in memo:memo[h]=can(h)
  v='extend'if memo[h]else'blocked';counts[v]+=1;examples.setdefault(v,w)
 print(n,len(E),list(map(len,P)),'carriers',carrier,'patterns',len(memo),'counts',dict(counts))
 if receipt:Path(receipt).write_text(json.dumps(dict(pinned=pin,counts=counts,examples=examples,patterns={''.join(map(str,k)):v for k,v in memo.items()}),separators=(',',':'))+'\n')
if __name__=='__main__':
 import sys
 equality(sys.argv[1],sys.argv[3]if len(sys.argv)>3 else None)
 panel(sys.argv[2],sys.argv[4]if len(sys.argv)>4 else None)
