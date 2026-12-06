import functools
"""Gallai forest generator for the 60-edge, three-unit-deficient clean donor."""
import argparse,collections,itertools as I,json,time
from pathlib import Path
from tail_support import colour_general,clique
ALL=127
H=list(range(12,15))
HP=list(I.combinations(range(3),2))
PN=tuple(range(7,12))
P0=[frozenset(i for i in PN if m>>(i-7)&1) for m in range(32)]
M0=[len(c) for c in P0]
def bits(A):
    while A:
        z=A&-A;A^=z;yield z

def masks(s,need=0):
    return [need|sum(R) for R in I.combinations(tuple(bits(ALL^need)),s-need.bit_count())] if s>=need.bit_count() else []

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

L0={z:masks(z) for z in range(7)}

def canonical_tuples(inequalities,n=0,T=()):
 i=len(T)
 if i==len(inequalities):
    yield T
    return
 for z in range(min(n+1,7)):
    if any(T[j]==z for j in inequalities[i]):continue
    yield from canonical_tuples(inequalities,max(n,z+1),T+(z,))

def splits(e,mk,delta):
 X=[(i,j) for v,(i,j) in enumerate(HP) if mk>>v&1]
 Nh=[sum(i in t for t in X) for i in range(3)]
 V=[perm for perm in I.permutations(range(3)) if tuple(delta[j] for j in perm)==delta]
 Y=[{tuple(sorted((perm[u],perm[v]))) for u,v in X} for perm in V]
 if sorted(X)!=min(map(sorted,Y)):return
 P=[perm for perm,W in zip(V,Y) if W==set(X)]
 allowed=[[m for m in range(32) if M0[m]+Nh[i]>delta[i]] for i in range(3)]
 for a in allowed[0]:
  for b in allowed[1]:
   req=e-M0[a]-M0[b]
   if not 0<=req<=5:continue
   for c in allowed[2]:
    if M0[c]!=req:continue
    T=(a,b,c)
    if any(T>tuple(T[i] for i in q) for q in P):continue
    yield ([P0[t] for t in T],X,[M0[T[i]]+Nh[i]-delta[i] for i in range(3)])

def scope(q,ix,tail_edges,m,T,S,R,delta=(1,1,1)):
 assert len(delta)==3 and min(delta)>=1 and sum(delta)==tail_edges+m-77
 old={tuple(x) for x in q['edges']}; C=[set(z) for z in q['components']];B=[set(z) for z in q['blocks']]
 ci={v:i for i,A in enumerate(C) for v in A};bi=[ci[min(A)] for A in B];P=PN
 V=oracle([{u-7 for u in P if tuple(sorted((v,u))) in old} for v in P])
 perms={}
 for mk in range(7,-1,-1):
    rem=tail_edges-len(old)-mk.bit_count()
    for X,J,sz in splits(rem,mk,delta):
      if time.monotonic()>T-.3:return False
      I_C=[{z for z in range(3) if D&X[z]} for D in C]
      if not all(I_C):continue
      G=[set() for _ in range(3+len(C))]
      for u,v in J:G[u].add(v);G[v].add(u)
      for j,A in enumerate(I_C):
       for z in A:G[z].add(3+j);G[3+j].add(z)
      A={0};F=[0]
      while F:
       for z in G[F.pop()]-A:A.add(z);F.append(z)
      if len(A)!=len(G):continue
      S['attachments']+=1
      Z=frozenset(tuple(sorted((u,v))) for u,v in J)
      constraints=[]
      for i,A in enumerate(C):
       for j in range(3):
        constraints.append(tuple(3*i+k for k in range(j) if (k,j) in Z or X[j]&X[k]&A))
      constraint=tuple(constraints)
      if constraint not in perms:perms[constraint]=tuple(canonical_tuples(constraint))
      base=clique(range(7))|old|{(12+u,12+v) for u,v in J}|{(v,12+u) for u,A in enumerate(X) for v in A}
      adj=[tuple(u for u in range(3) if v in X[u]) for v in P]
      D={};seen=set()
      for W in perms[constraint]:
        if time.monotonic()>T-.3:return False
        Q=[W[i:i+3] for i in range(0,len(W),3)]
        if len(set(Q))!=len(Q):continue
        Q=[tuple(1<<v for v in w) for w in Q]
        E=[tuple(masks(sz[i],sum({q[i] for q in Q}))) for i in range(3)]
        if not all(E):continue
        K=[tuple(v for v in L0[len(A)-1] if not v&sum({Q[j][i] for i in range(3) if A&X[i]})) for A,j in zip(B,bi)]
        for bc in I.product(*K):
         if any(bc[i]&bc[j] for i,j in I.combinations(range(len(B)),2) if B[i]&B[j]):continue
         L=[sum({Q[ci[v]][i] for i in adj[v-7]}) for v in P]
         for A,d in zip(B,bc):
           for v in A:L[v-7]|=d
         key=(tuple(L),tuple(E))
         if key in seen:continue
         seen.add(key)
         def rest(a,d=-1,component=None):
            return tuple(-1 if v==d or (component is not None and ci[v]!=component) else L[v-7]&~sum(set(a[i] for i in adj[v-7])) for v in P)
         if any(not V(rest(a,component=j)) for i,a in enumerate(Q) for j in range(len(C)) if j!=i):continue
         S['literal_list_vectors']+=1
         good=[0]*49
         for ai,a in enumerate(bits(ALL)):
          for bi0,b in enumerate(bits(ALL)):
           if a==b and (0,1) in Z:continue
           for c in bits(ALL):
             if a==c and (0,2) in Z or b==c and (1,2) in Z:continue
             if V(rest((a,b,c))):good[7*ai+bi0]|=c
         def extend(P,d=-1):
            for a,b,c in I.product(*[tuple(bits(k)) if k else (0,) for k in P]):
             w=(a,b,c)
             if any(w[i] and w[i]==w[j] for i,j in J):continue
             if V(rest(w,d)):return True
            return False
         for lx,ly in I.product(E[0],E[1]):
            ok=0
            for a,b in I.product(bits(lx),bits(ly)):ok|=good[(a.bit_length()-1)*7+b.bit_length()-1]
            for lz in E[2]:
               if lz&ok:continue
               U=[lx,ly,lz]
               if not all(extend(U[:j]+[0]+U[j+1:]) for j in range(3)):continue
               if not all(extend(U,v) for v in P):continue
               AA=[*L,*U]
               key0=tuple(AA)
               if key0 in D:continue
               D[key0]=True
               E0=base|{(u,v) for v in range(7,15) for u in range(7) if not ((AA[v-7]>>u)&1)}
               assert len(E0)==m
               if not all(colour_general(E0,v,7) for v in range(7)):continue
               tag=tuple(sorted(E0))
               if tag in R:continue
               R[tag]=dict(n=15,edges=tag,forest=ix,attachments=[sorted(V0) for V0 in X],deficient_edges=J,lists=AA)
               S['critical']+=1
    return time.monotonic()<=T-.3

