"""Enumerate clean 19-edge tails with exactly two unit-deficient vertices.

For each component of the six-label forest after deleting both deficits, choose
one exclusively blocked compatible colour pair. After this assignment all
remaining lists meet their degrees, so the blocked component is Gallai and
lists lift back from true block palettes. Structural generator independently
checks final literal list criticality.
"""
import argparse,collections,functools,itertools as it,json,time
from pathlib import Path
from tail_support import colour_general,clique

ALL=127
def bits(A):
    while A:
        z=A&-A;A^=z;yield z

def masks(s,need=0):
    return [need|sum(R) for R in it.combinations(tuple(bits(ALL^need)),s-need.bit_count())] if s>=need.bit_count() else []

def partitions(k,p=(),n=0):
    if len(p)==k:yield p;return
    for v in range(min(n+1,7)):yield from partitions(k,p+(v,),max(n,v+1))

def oracle(N):
    @functools.lru_cache(maxsize=180000)
    def valid(L):
       if any(x==0 for x in L):return False
       W=[j for j,x in enumerate(L) if x>0]
       if not W:return True
       v=min(W,key=lambda u:(L[u].bit_count(),-len(N[u])))
       for b in bits(L[v]):
          X=list(L);X[v]=-1
          for u in N[v]:
              if X[u]>0:X[u]&=~b
          if valid(tuple(X)):return True
       return False
    return valid

def scope(q,ix,T,stats,hit,ej=19,m=60,d1=1,d2=1):
    assert d1>=1 and d2>=1 and d1+d2==m+ej-77
    old={tuple(e) for e in q['edges']};P=tuple(range(7,13));B=[set(a) for a in q['blocks']];C=[set(a) for a in q['components']]
    comp={v:i for i,H in enumerate(C) for v in H};bcomp=[comp[min(H)] for H in B]
    full=oracle([{v-7 for v in P if tuple(sorted((u,v))) in old} for u in P])
    palette={r:masks(r) for r in range(7)}
    cfix=list(partitions(2*len(C)))
    seen=set()
    for link in (1,0):
     k=ej-len(old)-link
     for a in range(1,7):
      b=k-a
      if not (1<=b<=6 and a+link>d1 and b+link>d2):continue
      if d1==d2 and b>a:continue
      for ax in it.combinations(P,a):
       X=set(ax)
       for ay in it.combinations(P,b):
        if time.monotonic()>T-.3:return False
        Y=set(ay)
        if d1==d2 and a==b and ax>ay:continue
        if any(not H&(X|Y) for H in C) or (not link and not any(H&X and H&Y for H in C)):continue
        def graph(L):
           return clique(range(7))|old|{(v,13) for v in X}|{(v,14) for v in Y}|({(13,14)} if link else set())|{(u,v) for v in range(7,15) for u in range(7) if not ((L[v-7]>>u)&1)}
        stats['adjacency_scopes']+=1
        for W in cfix:
          pairs=list(zip(W[::2],W[1::2]))
          if len(set(pairs))!=len(C):continue
          if any(u==v and (link or H&X&Y) for (u,v),H in zip(pairs,C)):continue
          U=[masks(a+link-d1,sum(1<<z for z in set(W[::2]))),masks(b+link-d2,sum(1<<z for z in set(W[1::2])))]
          if not all(U):continue
          V=[]
          for H,j in zip(B,bcomp):
             u,v=pairs[j]
             z=((1<<u) if H&X else 0)|((1<<v) if H&Y else 0)
             V.append(tuple(x for x in palette[len(H)-1] if not x&z))
          for F in it.product(*V):
             if time.monotonic()>T-.3:return False
             if any(F[i]&F[j] for i,j in it.combinations(range(len(B)),2) if B[i]&B[j]):continue
             L=[0]*6
             for H,M in zip(B,F):
              for h in H:L[h-7]|=M
             for h in X:L[h-7]|=1<<pairs[comp[h]][0]
             for h in Y:L[h-7]|=1<<pairs[comp[h]][1]
             key=tuple(L)
             if key in seen and (ax,ay,link,key,tuple(U[0]),tuple(U[1])) in seen:continue
             seen.add(key);seen.add((ax,ay,link,key,tuple(U[0]),tuple(U[1])))
             stats['forest_list_sets']+=1
             def restrict(ax,ay,d=-1):
                return tuple(-1 if v==d else L[v-7]&~((ax if v in X else 0)|(ay if v in Y else 0)) for v in P)
             M=[]
             for p in bits(ALL):
                allowed=0
                for r in bits(ALL):
                   if not (link and p==r) and full(restrict(p,r)):allowed|=r
                M.append(allowed)
             for lx in U[0]:
                if not any(full(restrict(p,0)) for p in bits(lx)):continue
                ok=0
                for p in bits(lx):ok|=M[p.bit_length()-1]
                for ly in U[1]:
                   if ly&ok:continue
                   if not any(full(restrict(0,r)) for r in bits(ly)):continue
                   if not all(any((not link or p!=r) and full(restrict(p,r,d)) for p in bits(lx) for r in bits(ly)) for d in P):continue
                   E=graph([*L,lx,ly]);assert len(E)==m
                   if not all(colour_general(E,v,7) for v in range(7)):continue
                   tag=tuple(sorted(E))
                   if tag in hit:continue
                   hit[tag]=dict(n=15,edges=tag,forest=ix,attachments=[ax,ay],deficient_edge=bool(link),tails=[*L,lx,ly])
                   stats['critical']+=1
    return True

