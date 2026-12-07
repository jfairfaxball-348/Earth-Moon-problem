"""Independent necessary face model, no vertex symmetry assumptions.

For 6*n-13 original edges, the fuller page has 3*n-6, the
other has 3*n-7. Fix one permissible edge of its triangulating
completion. The fill is constant in blue; when it is an original
union edge, its original copy must be on red.
"""
import argparse,itertools as it,json,threading,time
from collections import defaultdict
from pathlib import Path
from pysat.card import CardEnc,EncType
from pysat.formula import IDPool,CNF
from pysat.solvers import Solver

def generate(n,E,pin):
    extra_red,extra_blue=map(set,pin)
    possible=set(it.combinations(range(n),2))
    assert n>=5 and extra_red|extra_blue<=possible and len(E)+len(extra_red)+len(extra_blue)==6*n-12
    assert not extra_red&extra_blue&E
    q={e:i+1 for i,e in enumerate(sorted(E))};I=IDPool(start_from=len(E)+1)
    C=CNF();add=C.append
    def bound(A,k):
        A=list(A)
        if k<0:add([])
        elif k<len(A):C.extend(CardEnc.atmost(A,k,vpool=I,encoding=EncType.seqcounter).clauses)
    b=I.id();add([b])
    m=3*n-6
    original_red=m-len(extra_red)
    bound(q.values(),original_red);bound((-i for i in q.values()),len(E)-original_red)
    for e in extra_red&E:add([-q[e]])
    for e in extra_blue&E:add([q[e]])
    for red in (True,False):
        L={e:i if red else -i for e,i in q.items()}
        for e in (extra_red if red else extra_blue):L[e]=b
        N=[set() for _ in range(n)]
        for u,v in L:N[u].add(v);N[v].add(u)
        V=range(n)
        T={X:I.id() for X in it.combinations(V,3) if all(e in L for e in it.combinations(X,2))}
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
        for X in it.combinations(V,4):
            Y=list(it.combinations(X,3))
            if all(t in T for t in Y):add([-T[t] for t in Y])
        for X in it.combinations(V,5):
            Y=list(it.combinations(X,2))
            if all(e in L for e in Y):add([-L[e] for e in Y])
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
    return C,q

def checked(n,E,pin,seconds=15,solver='g4',dimacs=None,known_red=None):
    start=time.monotonic();C,q=generate(n,E,pin)
    if dimacs:C.to_file(dimacs)
    A=[] if known_red is None else [x if e in known_red else -x for e,x in q.items()]
    with Solver(name=solver,bootstrap_with=C) as S:
        alarm=threading.Timer(seconds,S.interrupt);alarm.daemon=True;alarm.start()
        try:r=S.solve_limited(assumptions=A,expect_interrupt=True)
        finally:alarm.cancel()
        model=S.get_model() if r is True else None
    return ('SAT' if r is True else 'UNSAT' if r is False else 'UNKNOWN',
            {'variables':C.nv,'clauses':len(C.clauses),'elapsed':round(time.monotonic()-start,3)},
            None if not model else {e for e,x in q.items() if model[x-1]>0})
