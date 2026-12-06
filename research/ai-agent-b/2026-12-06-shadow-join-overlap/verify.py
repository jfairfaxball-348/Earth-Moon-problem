"""Independently enumerate all locally necessary shadow profiles."""
import itertools as it
from collections import Counter

V=set(range(9));old=set(it.combinations(range(9),2))-{(0,1)}
C=set(range(2,9));endpoints={0,1}
def edges(groups):
    S=set().union(*groups) if groups else set()
    H=old.copy();a=9+len(groups)
    for j,J in enumerate(groups):
        for v in V:
            if any(tuple(sorted((u,v))) in old for u in J):H.add((v,9+j))
    H.update((v,a) for v in range(a) if v not in S)
    return a+1,H

stats=Counter();classes={}
for k in range(10):
    for W in it.combinations(sorted(V),k):
       W=set(W);p=len(W&C);q=len(W&endpoints)
       for merged in (False,True) if q==2 else (False,):
          groups=[{v} for v in sorted(W)]
          if merged:groups=[g for g in groups if g.isdisjoint(endpoints)]+[endpoints]
          s=q-int(merged)
          n,H=edges(groups)
          deficit=6*n-12-len(H)
          assert deficit==4-2*p-2*s+q
          if deficit<0:continue
          has_K9=any(all(e in H for e in it.combinations(U,2)) for U in it.combinations(range(n),9))
          hit=min(len(W & (V-{0})),len(W & (V-{1})))>=2
          if not hit:assert has_K9
          if has_K9:continue
          classes[p,q,s]=deficit
          stats[p,q,s]+=1
assert classes=={(2,0,0):0,(1,2,2):0,(1,2,1):2,(2,2,1):0}
assert stats==Counter({(2,0,0):21,(1,2,2):7,(1,2,1):7,(2,2,1):21})
for p,q in it.product(classes,repeat=2):
    if bool(p[1])!=bool(q[1]):continue # the common old endpoint has one state
    if not p[1]:
       assert classes[p]==classes[q]==0
    else:
       assert classes[p]+classes[q]<=4
       # Intersection has apex, pivot, its shadow; only one edge.
       assert 6*3-12-1>classes[p]+classes[q]
    for m in (4,5):
       assert 6*m-12-m*(m-1)//2 > classes[p]+classes[q]
print('four local classes',dict(classes),'; labelled counts',dict(stats))
