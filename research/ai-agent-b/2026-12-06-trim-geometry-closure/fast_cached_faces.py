"""Same necessary model as fast_fixed_faces, with cacheable page prefixes."""
from collections import defaultdict
from functools import lru_cache
import itertools as it
from pysat.card import CardEnc,EncType
from pysat.formula import IDPool,CNF
from fast_fixed_faces import host,swaps
from star_cycle_domain import append_domains,append_apex_triangle_cuts

def bound(C,I,L,k,backend):
    L=list(L)
    if k<0:C.append([])
    elif k<len(L):C.extend(CardEnc.atmost(L,k,vpool=I,encoding=backend).clauses)

def page(n,Q,extra,red,C,I,b,backend):
    V=range(n)
    L={e:(x if red else -x) for e,x in Q.items()}
    for e in extra:L[e]=b
    N,C3,C4,C5=host(n,frozenset(L))
    T={X:I.id() for X in C3};P=defaultdict(list)
    for X,t in T.items():
        for e in it.combinations(X,2):C.append([-t,L[e]]);P[e].append(t)
    for e,g in L.items():
        W=P[e];bound(C,I,W,2,backend)
        if len(W)<2:C.append([-g])
        else:
           for i in range(len(W)):C.append([-g,*W[:i],*W[i+1:]])
    for X in C4:C.append([-T[t] for t in it.combinations(X,3)])
    for X in C5:C.append([-L[e] for e in it.combinations(X,2)])
    for u in V:bound(C,I,[-L[tuple(sorted((u,v)))] for v in N[u]],len(N[u])-3,backend)
    for X in it.combinations(V,3):
        Y=N[X[0]]&N[X[1]]&N[X[2]]
        if len(Y)<=2:continue
        M=[]
        for y in sorted(Y):
           z=I.id();M.append(z);C.append([z,*(-L[tuple(sorted((x,y)))] for x in X)])
        bound(C,I,M,2,backend)
    return L,T,N

@lru_cache(maxsize=50)
def red_prefix(n,EE,xx,backend,star):
    Q={e:i+1 for i,e in enumerate(sorted(EE))};I=IDPool(start_from=len(EE)+1);C=CNF();b=I.id()
    C.append([b]);m=3*n-6-len(xx)
    bound(C,I,Q.values(),m,backend);bound(C,I,[-x for x in Q.values()],len(Q)-m,backend)
    for e in xx&EE:C.append([-Q[e]])
    R=page(n,Q,xx,True,C,I,b,backend)
    if star:append_apex_triangle_cuts(n,EE,[R],C)
    return C.clauses,C.nv,I.top,b,Q,R

@lru_cache(maxsize=2000)
def lex_prefix(n,E,sw):
    Q={e:i+1 for i,e in enumerate(sorted(E))};b=len(Q)+1;z=b;C=[]
    for u,v in sw:
        def f(x):return v if x==u else u if x==v else x
        prev=b
        for e,x in Q.items():
            g=tuple(sorted(map(f,e)))
            if g==e:continue
            y=Q[g];z+=1;w=z
            C.extend(((-prev,-x,y),(-w,prev),(-w,-x,y),(-w,x,-y),(-prev,-x,-y,w),(-prev,x,y,w)))
            prev=w
    return C,z-b

def generate(n,E,pin,backend=EncType.seqcounter,details=False,star=False,lex=False):
    X,Y=map(frozenset,pin);EE=frozenset(E)
    assert len(E)+len(X)+len(Y)==6*n-12 and not X&Y&EE
    a,m,top,b,Q,R=red_prefix(n,EE,X,backend,star)
    C=CNF();C.clauses=list(a);C.nv=m
    I=IDPool(start_from=top+1)
    for e in Y&EE:C.append([Q[e]])
    B=page(n,Q,Y,False,C,I,b,backend)
    if star:
        append_apex_triangle_cuts(n,E,[B],C)
        append_domains(n,E,R[0],B[0],pin,Q,C,I,b)
    if lex:
        K=[]
        for u,v in swaps(n,EE):
            def f(x):return v if x==u else u if x==v else x
            def g(e):return tuple(sorted(map(f,e)))
            if {g(e) for e in X}==X and {g(e) for e in Y}==Y:K.append((u,v))
        H,k=lex_prefix(n,EE,tuple(K));offset=I.top-b
        def to(x):
            a=abs(x)
            return x if a<=b else (a+offset)*(1 if x>0 else -1)
        C.extend([list(map(to,H0)) for H0 in H])
    return (C,Q,[R,B]) if details else (C,Q)
