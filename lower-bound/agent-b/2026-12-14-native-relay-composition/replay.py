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
def draw(d):
 n=d['n'];E={tuple(z)for z in d['edges']};P=[{tuple(z)for z in p}for p in d['pages']]
 assert P[0]|P[1]==E and not(P[0]&P[1]) and all(0<=u<v<n for u,v in E) and len(E)==len(d['edges'])
 for p,R in zip(P,d['rot']):rotations(p,R,n)
 w=d['word9'];assert len(w)==n and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in E)
 return E
def module(d,spokes=()):
 E=draw(d);n=d['n'];p=d['center'];t=d['reader'];f=d['free_clique_hue'];K=set(d['clique']);C=set(d['cycle']);T=set(d['cycle_path']);U=set(d['guard_edge'])
 Q=[z for z in E if set(z)<=C]
 assert len(K)==6 and len(C)==5 and len(Q)==5 and all(sum(v in z for z in Q)==2 for v in C) and n==13
 assert set(range(n))==K|C|{p,t} and f in K and U<=T<=C and len(T)==3 and len(U)==2 and tuple(sorted(U))in E
 F=set(combinations(sorted(K),2))|set(Q)|{e(u,v)for u in K for v in C}
 assert E==F|{e(p,v)for v in T|{t}}|{e(t,v)for v in (K-{f})|U}
 N={tuple(z)for z in spokes};assert N<={e(p,v)for v in K-{f}}
 S=E|N;names=K-{v for v in K if e(p,v)in N}
 def state(w):
  c=w[p]
  return ('named' if c==w[f] else 'clique' if c in {w[v]for v in K}else 'cycle',
          'named' if w[t]==w[f] else 'cycle')
 V=list(range(n));pin=sorted(K|U)
 m=Counter();ex={}
 for w in words(V,S,9,pin):
  if w[p] in {w[v]for v in K}:assert w[p] in {w[v]for v in names}
  x=state(w);m[x]+=1;ex.setdefault(x,w)
 return S,m,ex,names,(p,f)
def run(narrow,nand):
 F=draw(narrow);S,m,ex,N,_=module(narrow['base'],narrow['spokes'])
 assert S==F and len(N)==2
 print('narrow',narrow['n'],len(F),list(map(len,narrow['pages'])),'allowed clique labels',sorted(N),'states',dict(m))
 F=draw(nand);a,b=nand['relays'];A,I,U,_,(p,f)=module(a);B,J,V,_,(q,g)=module(b)
 M={int(k):v for k,v in nand['map2'].items()};assert len(M)==len(set(M.values()))==13
 assert set(range(13))&set(M.values())=={f} and M[g]==f
 assert F==A|{e(M[u],M[v])for u,v in B}|{e(p,M[q])}
 assert nand['additional'] is None
 good=0
 for x,y in __import__('itertools').product(U,V):
  aa,bb=U[x],V[y];bad=x[0]==y[0]=='named'
  if bad:continue
  target=aa[f];source=bb[g]
  # Try an eight-hue cyclic shift for the non-anchor names.
  X=[i for i in range(9)if i!=source];Y=[i for i in range(9)if i!=target]
  for j in range(8):
   P=dict(zip(X,Y[j:]+Y[:j]));P[source]=target
   if aa[p]==P[bb[q]]:continue
   w=list(aa)+[0]*12
   for k,v in M.items():w[v]=P[bb[k]]
   assert all(w[u]!=w[v]for u,v in F)
   good+=1;break
  else:raise AssertionError('no alignment')
 assert len(I)==len(J)==4 and good==15
 print('joined',nand['n'],len(F),list(map(len,nand['pages'])),'states',good,'excluded',1)
def gather(d):
 E=draw(d);B=d['shared_reader'];assert B==0
 union=set();sites=set();probes=[];partial=[]
 for I in d['modules']:
  a=I['base'];F,_,ex,_,(p,f)=module(a);M={int(k):v for k,v in I['mapping'].items()}
  assert len(M)==len(set(M.values()))==13 and sites&set(M.values()) in (set(),{B})
  assert M[a['reader']]==B and M[p]==I['probe'] and M[f]==I['named']
  union|={e(M[u],M[v])for u,v in F};sites|=set(M.values());probes.append(M[p]);partial.append((a,M,ex,p,f))
 assert len(probes)==3 and len(sites)==d['n']
 assert E==union|set(combinations(sorted(probes),2))
 for mode in [('cycle','named'),('named','cycle')]:
  W=[-1]*d['n']
  for i,(a,M,ex,p,f) in enumerate(partial,start=1):
   old=ex[mode];s,t=old[a['reader']],old[p];assert s!=t
   T={s:0,t:i}
   T.update(dict(zip((v for v in range(9)if v not in T),(v for v in range(9)if v not in (0,i)))))
   for u,v in M.items():W[v]=T[old[u]]
  assert all(0<=v<9 for v in W) and all(W[u]!=W[v]for u,v in E)
  names=[W[M[f]]for a,M,ex,p,f in partial]
  assert len(set(names))==(1 if mode[0]=='cycle' else 3)
  print('shared reader branch',mode,'names',names)
 print('gather',d['n'],len(E),list(map(len,d['pages'])))
if __name__=='__main__':
 import sys
 A,B,C=[json.loads(Path(s).read_text())for s in sys.argv[1:]]
 run(A,B);gather(C)
