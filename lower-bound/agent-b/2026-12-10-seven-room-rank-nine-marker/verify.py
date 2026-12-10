"""Replay the literal compact rank-nine marker and its held two-seat closures."""
import json,itertools as I
from pathlib import Path
from functools import lru_cache
from rotation_replay import verify_pages,edge

def word(E,w,k):
 return all(0<=v<k for v in w)and all(w[a]!=w[b]for a,b in E)

def cycles(E,R):
 return all(sum(edge(a,b)in E for b in R if b!=a)==2 for a in R)
def marker_tags(E,M):
 @lru_cache(None)
 def exact(S,k):
  if not S:return ((),)if k==0 else ()
  u,*rest=S;T=tuple(rest);A=[]
  if len(S)>2*k:A.extend(((u,),*q)for q in exact(T,k))
  if k:
   for v in T:
    if (u,v)in E:continue
    A.extend(((u,v),*q)for q in exact(tuple(w for w in T if w!=v),k-1))
  return tuple(A)
 return set(t for S in exact(tuple(sorted(M)),len(M)-9)for t in S)
def check(d):
 n=d['n'];E=verify_pages(d);M=set(d['marks']);X=set(d['authority']);Y=set(d['rebate_clique']);R=set(range(n))-X
 assert X|Y==M and not X&Y and len(X)==11 and len(Y)==2 and edge(*Y)in E
 A=d['coreclique'];B=d['rim'];assert set(A)|set(B)==X and len(A)==6 and len(B)==5
 assert cycles(E,B)and all(e in E for e in I.combinations(A,2))and all(edge(a,b)in E for a,b in I.product(A,B))
 assert not any(not any(e in E for e in I.combinations(s,2))for s in I.combinations(sorted(M),3))
 assert len(d['word9'])==n and word(E,d['word9'],9)
 T=marker_tags(E,M)
 assert T and all(len(t)==2 for t in T if set(t)&Y)
 U=set(range(n))-M
 for t in T:
  N={u for u in U if all(edge(u,v)not in E for v in t)}
  if set(t)&Y:assert not N
  else:assert all(q in E for q in I.combinations(sorted(N),2))
 assert len(R)==8
 print('replayed native nine with eight rainbow outputs',n,list(map(len,d['pages'])))
 return E,M,Y,T,R

def held(d,E,M,Y,T,R,targets):
 n=d['n'];assert n==19 and len(E)==96
 U=set(range(n))-M
 masks=lambda W:sum(1<<v for v in W)
 vs=sorted(U);mm=sorted(M);all0=(1<<n)-1
 H=[sum(1<<u for u in range(n)if u!=v and edge(u,v)in E)for v in range(n)]
 bad=[masks(t)for t in T if set(t)&Y];ok=[masks(t)for t in T if not set(t)&Y]
 need2=masks([v for v in range(n)if H[v].bit_count()==7]);need1=masks([v for v in range(n)if H[v].bit_count()==8])
 assert min(a.bit_count()for a in H)>=7
 trip=[masks(S)for S in I.combinations(range(n),3)if all(p not in E for p in I.combinations(S,2))]
 sq=[masks(S)for S in I.combinations(range(n),8)if all(p in E for p in I.combinations(S,2))]
 assert not any(all(p not in E for p in I.combinations(S,2))for S in I.combinations(range(n),4))
 B={u:{v for v in ok if not H[u]&v}for u in U};S=[]
 for j in range(1<<len(mm)):
  C=masks(mm[i]for i in range(len(mm))if j>>i&1)
  if not all(t&C for t in bad):continue
  ok0={t for t in ok if not t&C};L=need2|masks(u for u in U if B[u]&ok0)
  W=[u for u in vs if not L>>u&1]
  if (C|L).bit_count()>10:continue
  for a in range(1<<len(W)):
   Q=C|L|masks(W[i]for i in range(len(W))if a>>i&1)
   if 8<=Q.bit_count()<=10 and all(q&Q for q in trip)and not any(q&Q==q for q in sq):
    S.append((Q,ok0))
 admissible=set()
 for i,(A,aa)in enumerate(S):
  for B0,bb in S[i:]:
   if (A|B0)&need1!=need1:continue
   for linked in (0,1):
    if min(A.bit_count(),B0.bit_count())+linked<9 or A.bit_count()+B0.bit_count()+linked>18:continue
    if not linked and (aa&bb or any(p not in E for p in I.combinations([u for u in range(n)if not (A|B0)>>u&1],2))):continue
    if linked and any(all(p in E for p in I.combinations(Z,2))for Z in I.combinations([u for u in range(n)if (A&B0)>>u&1],7)):continue
    admissible.add((min(A,B0),max(A,B0),linked))
 assert len(S)==67 and len(admissible)==12
 assert admissible=={(min(masks(p[0]),masks(p[1])),max(masks(p[0]),masks(p[1])),1)for p in targets}
 G=E|{(u,v)for u in R for v in (19,20)}|{(19,20)}
 q=next(i for i in range(9)if i not in {d['word9'][u]for u in R});b=d['word9']+[q,q];c=d['word9']+[q,9]
 assert word(G-{(19,20)},b,9)and word(G,c,10)
 # Check exact input to Paper 61 Theorem 2 and the disjoint eight-clique.
 K=set(range(15,21));W={11,12,13,14};match={(11,12),(13,14)}
 assert all(p in G for p in I.combinations(sorted(K),2))
 assert all(edge(u,v)in G for u in K for v in W)
 assert {p for p in I.combinations(sorted(W),2)if p in G}==match
 base=(0,1,2,3,4,5,6,8)
 assert set(base).isdisjoint(K|W)and all(p in G for p in I.combinations(base,2))
 assert all(any(edge(u,v)in G for v in W)for u in base)
 print('67 single-seat contact types; all 12 held two-seat candidates contain the same obstructed host')

if __name__=='__main__':
 D=json.loads(Path(__file__).with_name('certificate.json').read_text())
 for d in D['charts']:check(d)
 E,M,Y,T,R=check(D['original']);held(D['original'],E,M,Y,T,R,D['targets'])
