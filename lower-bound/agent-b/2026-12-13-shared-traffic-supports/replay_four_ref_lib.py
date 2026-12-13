"""Minimal portable geometry for linked router certificates."""
from rotcheck import e,planar_rotation
def P(d):return [set(map(tuple,p))for p in d['pages']]
def geometry(d):
 q=P(d);n=d['n'];R=d['rot'];assert len(q)==len(R)==2 and not q[0]&q[1]
 for p,r in zip(q,R):
  assert all(0<=u<v<n for u,v in p);planar_rotation(n,p,r)
 return set.union(*q)
def proper(w,n,F):assert len(w)==n and set(w)==set(range(9))and all(w[u]!=w[v]for u,v in F)
def slot_owner(d):
 g=tuple(d['hold']);T=P(d);j=next(i for i,p in enumerate(T)if g in p);T[j].remove(g)
 return j,T
