"""Independent necessary face model, no vertex symmetry assumptions.

For 6*n-13 original edges, the fuller page has 3*n-6, the
other has 3*n-7. Fix one permissible edge of its triangulating
completion. The fill is constant in blue; when it is an original
union edge, its original copy must be on red.
"""
import argparse,itertools as it,json,threading,time
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
from pysat.card import CardEnc,EncType
from pysat.formula import IDPool,CNF
from pysat.solvers import Solver

@lru_cache(maxsize=200)
def host(n,E):
    N=[set() for _ in range(n)]
    for u,v in E:N[u].add(v);N[v].add(u)
    def extend(Q,A,k):
        if not k:
            yield tuple(Q);return
        while len(A)>=k:
            u=min(A);A.remove(u)
            yield from extend(Q+[u],A&N[u],k-1)
    return N,*[tuple(extend([],set(range(n)),k)) for k in (3,4,5)]

@lru_cache(maxsize=20)
def swaps(n,E):
    N=[set() for _ in range(n)]
    for u,v in E:N[u].add(v);N[v].add(u)
    return tuple((u,v) for u,v in it.combinations(range(n),2) if N[u]-{v}==N[v]-{u})

def generate(n,E,pin,backend=EncType.seqcounter,details=False,star=False,lex=False):
    extra_red,extra_blue=map(set,pin)
    possible=set(it.combinations(range(n),2))
    assert n>=5 and extra_red|extra_blue<=possible and len(E)+len(extra_red)+len(extra_blue)==6*n-12
    assert not extra_red&extra_blue&E
    q={e:i+1 for i,e in enumerate(sorted(E))};I=IDPool(start_from=len(E)+1)
    C=CNF();add=C.append
    def bound(A,k):
        A=list(A)
        if k<0:add([])
        elif k<len(A):C.extend(CardEnc.atmost(A,k,vpool=I,encoding=backend).clauses)
    b=I.id();add([b])
    m=3*n-6
    original_red=m-len(extra_red)
    bound(q.values(),original_red);bound((-i for i in q.values()),len(E)-original_red)
    for e in extra_red&E:add([-q[e]])
    for e in extra_blue&E:add([q[e]])
    D=[]
    for red in (True,False):
        L={e:i if red else -i for e,i in q.items()}
        for e in (extra_red if red else extra_blue):L[e]=b
        V=range(n)
        N,C3,C4,C5=host(n,frozenset(L))
        T={X:I.id() for X in C3}
        P=defaultdict(list)
        for X,t in T.items():
            for e in it.combinations(X,2):
                add([-t,L[e]])
                P[e].append(t)
        for e,g in L.items():
            W=P[e];bound(W,2)
            if len(W)<2:add([-g])
            else:
                for i in range(len(W)):
                    add([-g,*W[:i],*W[i+1:]])
        for X in C4:
            add([-T[t] for t in it.combinations(X,3)])
        for X in C5:
            add([-L[e] for e in it.combinations(X,2)])
        D.append((L,T,N))
        for u in V:
            J=[-L[tuple(sorted((u,v)))] for v in N[u]]
            bound(J,len(J)-3)
        # A common-neighbour triple has at most two full columns
        # in any planar layer, by a literal K_{3,3} obstruction.
        for X in it.combinations(V,3):
            Y=N[X[0]] & N[X[1]] & N[X[2]]
            if len(Y)<=2:continue
            M=[]
            for y in sorted(Y):
                z=I.id();M.append(z)
                add([z,*(-L[tuple(sorted((x,y)))] for x in X)])
            bound(M,2)
    if star:
        from star_cycle_domain import append_domains,append_apex_triangle_cuts
        append_domains(n,E,D[0][0],D[1][0],pin,q,C,I,b)
        append_apex_triangle_cuts(n,E,D,C)
    if lex:
        E0=sorted(q)
        for u,v in swaps(n,frozenset(E)):
            def f(x):return v if x==u else u if x==v else x
            def g(e):return tuple(sorted(map(f,e)))
            if {g(e) for e in extra_red}!=extra_red or {g(e) for e in extra_blue}!=extra_blue:continue
            # A minimum original-red assignment over the pinned instance's
            # automorphism orbit satisfies all these lex leaders.
            prev=b
            for e in E0:
                z=g(e)
                if e==z:continue
                x,y=q[e],q[z]
                C.append([-prev,-x,y])
                w=I.id()
                C.append([-w,prev]);C.append([-w,-x,y]);C.append([-w,x,-y])
                C.append([-prev,-x,-y,w]);C.append([-prev,x,y,w])
                prev=w
    return (C,q,D) if details else (C,q)
