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
 import sys
 d=json.loads(Path(sys.argv[1]).read_text());n=d['n'];r=d['center'];t=d['reader']
 E={tuple(z)for z in d['edges']};P=[{tuple(z)for z in p}for p in d['pages']]
 assert P[0]|P[1]==E and not(P[0]&P[1]) and all(0<=u<v<n for u,v in E) and len(E)==len(d['edges'])
 for p,R in zip(P,d['rot']):rotations(p,R,n)
 K=set(d['clique']);C=set(d['cycle']);Z=set(d['cycle_path']);a,b=d['guard_edge'];free=d['free_clique_hue']
 assert len(K)==6 and len(C)==5 and set(range(n))==K|C|{r,t} and n==13 and set(d['guard_edge'])<=Z<=C and free in K
 F={z for z in E if not({r,t}&set(z))}
 H={z for z in F if set(z)<=C}
 assert len(H)==5 and all(sum(v in z for z in H)==2 for v in C)
 assert F==set(combinations(sorted(K),2))|H|{e(v,u)for u in K for v in C}
 assert len(Z)==3 and sum(set(z)<=Z for z in H)==2 and e(a,b)in H
 assert E==F|{e(r,v)for v in Z|{t}}|{e(t,v)for v in (K-{free})|{a,b}}
 w=d['word9'];assert len(w)==n and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in E)
 fixed=tuple(sorted(K|{a,b}));m=Counter();examples={}
 for w in words(list(range(n)),E,9,fixed):
  ks={w[u]for u in K};p='named' if w[r]==w[free] else 'other-clique' if w[r]in ks else 'cycle'
  v='named' if w[t]==w[free] else 'cycle'
  m[p+':'+v]+=1;examples.setdefault(p+':'+v,w)
 assert set(m)=={'named:cycle','other-clique:named','other-clique:cycle','cycle:named'}
 print('layers',list(map(len,P)),'clique pin',fixed,'states',dict(m))
 if len(sys.argv)>2:Path(sys.argv[2]).write_text(json.dumps(dict(counts=m,examples=examples,pinned=fixed),separators=(',',':'))+'\n')
if __name__=='__main__':main()
