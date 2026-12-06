"""Necessary cuts for an augmented triangulation on the full vertex set."""
import collections
import itertools as it
from pysat.card import CardEnc,EncType
from pysat.formula import IDPool

def supports(n,E,banks=(),markers=(),max_supports=130):
    V=set(range(n));M=set(markers);G=[set() for _ in V]
    for u,v in E:G[u].add(v);G[v].add(u)
    orig=[set(B)-M for B in banks]+[{x} for x in M]
    B=[X for X in orig if X]
    if len(B)>16 or set().union(*B)!=V or sum(map(len,B))!=n:return []
    W=set()
    def put(K):
       J=V-K
       if min(len(K),len(J))<2:return
       W.add(min(tuple(sorted(K)),tuple(sorted(J)),key=lambda z:(len(z),z)))
    for k in range(len(B)+1):
       for X in it.combinations(B,k):
          K=set().union(*X)
          put(K)
          if min(len(K),n-len(K))<2:continue
          if len(K)>n//2:continue
          for v in K:put(K-{v})
          Y=set().union(*(G[u] for u in K))-K
          for v in Y:put(K|{v})
    def rank(P):
       X=set(P);Y=V-X
       H=[(u,v) for u in P for v in G[u]&Y]
       XR={u for u,v in H};YR={v for u,v in H}
       return (min(len(XR),len(YR)),max(len(XR),len(YR)),len(H),len(P),P)
    return sorted(W,key=rank)[:max_supports]

def append(C,n,A,E,bank_sets,*,native=False,id_pool=None,with_euler=True):
    V=set(range(n));S=collections.Counter();I=id_pool or IDPool(start_from=C.nv+1)
    A=tuple(sorted(A.items()));orig=tuple(sorted(E))
    seen=set()
    for X in bank_sets:
       X=set(X);Y=V-X
       assert X and Y and X< V
       L=[(u,v,q) for (u,v),q in A if (u in X)!=(v in X)]
       P=[(u,v) for u,v in orig if (u in X)!=(v in X)]
       XR={u if u in X else v for u,v in P};YR={v if u in X else u for u,v in P}
       # Removing either pair of portals, or one on each side, cannot destroy
       # every crossing edge when both sides still retain vertices.
       for R in it.combinations(sorted(XR|YR),2):
          Z=set(R)
          if not X-Z or not Y-Z:continue
          M=tuple(sorted(q for u,v,q in L if u not in Z and v not in Z))
          if M in seen:continue
          seen.add(M);C.append(M);S['vertex_cut_disjunctions']+=1
       if with_euler:
          cap=lambda n0:3*n0-6 if n0>=3 else (1 if n0==2 else 0)
          b=3*n-6-cap(len(X))-cap(len(Y))
          if b<=0:continue
          Q=[-q for _,_,q in L];k=len(Q)-b
          if k<0:C.append([])
          elif k<len(Q):
              if native:
                 C.atmosts.append([Q,k]);C.nv=max(C.nv,max(map(abs,Q)))
              else:C.extend(CardEnc.atmost(Q,k,vpool=I,encoding=EncType.seqcounter).clauses)
          S['crossing_euler_bounds']+=1
       S['cuts_checked']+=1
    return dict(S)
