"""Independent standard-library replay of A's 23:47 weighted modes plus explicit clique-link screens."""
from itertools import product,combinations
from pathlib import Path
import gzip,json,sys
from colorproof import decision
P=Path(__file__).resolve().parent
def ee(a,b):return tuple(sorted((a,b)))
def K(U):return set(combinations(sorted(U),2))
def link(n,E):
 A=[0]*n
 for x,y in E:A[x]|=1<<y;A[y]|=1<<x
 K8=[]
 def go(m,v,k):
  if k==0:K8.append(v);return
  while m.bit_count()>=k:
   i=m&-m;m^=i;y=i.bit_length()-1
   go(m&A[y],v|i,k-1)
 go((1<<n)-1,0,8)
 def sites(m):return [i for i in range(n)if m>>i&1]
 for d in K8:
  for a in range(n):
   if d>>a&1:continue
   C=d&~A[a]
   if not C:return dict(literal=sites(d|(1<<a)))
   R=[s for s in K8 if not s&(d|(1<<a))]
   Z=[]
   for c in sites(C):
    w=next((s for s in R if not s&~(A[a]|A[c])),None)
    if w is None:break
    Z.append((c,sites(w)))
   else:return dict(root=a,clique=sites(d),folds=Z)
def allowed(E,S,k):return all(K(V)&E for V in combinations(sorted(S),k+1))
def run():
 D=json.loads((P/'evidence.json').read_text());W=[]
 for kind in ('modes','bodies'):
  for d in D[kind]:
   n=d['n'];E=set(map(tuple,d['edges']));w=d['word10']
   assert len(set(w))==10 and len(w)==n and all(w[u]!=w[v]for u,v in E)
   if kind=='modes':
    roles=d['hub_roles'];S=set.union(*map(set,roles));U=set(range(n))-S
    assert len(U)+2*len(roles)>=28 and set.union(*map(set,roles))==S
    assert all(ee(u,v)in E for X,Y in combinations(roles,2)for u,v in product(X,Y))
    assert all(not K(X)&E for X in roles)
    assert allowed(E,U,3)
    for X in roles:
     assert allowed(E,{v for v in U if all(ee(v,x)not in E for x in X)},1)
     assert all(allowed(E,{v for v in U if ee(v,x)not in E},len(X))for x in X)
   else:
    roles=d['groups'];k=d['chromatic'];A=[1]*6+[2]
    assert sum(x*y for x,y in zip(A,k))>=28
    Q=K(range(3))|{(i,i+3)for i in range(3)}|{(i+3,6)for i in range(3)}
    assert all(((i,j)in Q)==(ee(u,v)in E)for i,j in combinations(range(7),2)for u,v in product(roles[i],roles[j]))
    for G,r in zip(roles,k):
     M={v:i for i,v in enumerate(G)};F={ee(M[u],M[v])for u,v in E if u in M and v in M}
     assert decision(len(G),F,r-1)[0]is None
     assert len({w[v]for v in G})>=r
    assert all(sum(A[i]for i in I)<=3 or K(I)&Q for t in range(8)for I in combinations(range(7),t))
   L=link(n,E);T=dict(kind=kind,n=n,m=len(E),link=L)
   if kind=='bodies' and len(roles[3])==len(roles[4])==11:
    H=set(roles[6]);assert n==36 and len(E)==6*n-15
    T['forest3']=True
    for i in range(3):
     M=set(roles[i]);X=set(roles[i+3]);assert len(H)==len(M)==2
     assert {e for e in E if set(e)<=H|M}==K(H)|K(M)
     assert all(not (set(e)&X)or set(e)<=X|H|M for e in E)
   print(T)
   W.append(T)
    # The two-block alternatives have real independent fours and avoid the ordinary n/alpha bound.
 for d in D['mixed']:
  n=d['n'];E=set(map(tuple,d['edges']));H=d['hyperedges'];L=d['weights']
  assert E=={(a,b)for a,b in combinations(range(n),2)if H[a]&H[b]}
  assert all((L[i]==1)==(H[i]in (3,12))for i in range(n)) and sum(L)>=55
  assert len(set(d['word10']))==10 and all(d['word10'][a]!=d['word10'][b]for a,b in E)
  Q=[]
  def go(P,S,w):
   assert w<=6
   if len(S)==4:Q.append(S)
   for i,u in enumerate(P):go([v for v in P[i+1:]if not (H[u]&H[v])],S+[u],w+L[u])
  go(list(range(n)),[],0)
  assert Q and all({3,12}<={H[u]for u in S}for S in Q)
  assert n-min(H.count(3),H.count(12))>=28
  if n==29 and len(E)==162:
   X={i for i in range(n)if H[i]==144}
   assert len(X)==6
   S={u for u in range(n)if u not in X and any(ee(u,v)in E for v in X)}
   G={g for g in E if set(g)<=S}
   assert len(S)==4 and len(G)==2 and not set.intersection(*map(set,G))
  print("exact ten with genuine four-packs but inherits an order-28 alpha-three subgraph",n,len(E))
if __name__=='__main__':run()
