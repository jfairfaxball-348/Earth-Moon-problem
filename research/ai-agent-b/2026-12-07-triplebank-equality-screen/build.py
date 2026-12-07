"""Necessary two-triangulation and link-cycle formulation."""
import collections
import itertools as it
import networkx as nx
from pysat.card import CardEnc,EncType
from pysat.formula import CNF,IDPool
from link_domains import append_domains

def edge(u,v):return tuple(sorted((u,v)))
e=edge

def encode(n,E,C,forced_cycles=(),forest_guides=()):
    I=IDPool();F=CNF()
    def bound(V,k):
        V=list(V)
        if k<0:F.append([])
        elif len(V)>k:F.extend(CardEnc.atmost(V,k,vpool=I,encoding=EncType.seqcounter).clauses)
    X={e:I.id()for e in sorted(E)}
    Y=[{e:I.id()for e in sorted(C[j])}for j in (0,1)]
    d=6*n-12-len(E);bound(it.chain(Y[0].values(),Y[1].values()),d)
    for cycle in forced_cycles:
        for j in (0,1):
            # If there is no added edge on this sheet, it is the
            # original triangulation and must contain this unique cycle.
            for e in cycle:F.append(list(Y[j].values())+[X[e]if not j else -X[e]])
    for separator,components,matching in forest_guides:
        for j in (0,1):
            # The original sheet cannot itself be triangulated.
            F.append(list(Y[j].values()))
            for e,v in Y[j].items():
                others=[w for w in Y[j].values()if w!=v]
                # Exactly one filler is insufficient if the separator
                # has no original edge on this sheet.
                F.append([-v,*others,*[X[f]if not j else -X[f]for f in separator]])
                crossing=e[0]in components and e[1]in components and components[e[0]]!=components[e[1]]
                # An internal edge cannot complete a cycle in a matching.
                if matching and not crossing:F.append([-v,*others])
    L=[];TR=[];V=range(n)
    for j in (0,1):
        h={e:x if not j else -x for e,x in X.items()}
        for e,y in Y[j].items():
            if e not in h:h[e]=y;continue
            x=h[e];z=I.id();F.extend([[-x,-y],[-x,z],[-y,z],[x,y,-z]]);h[e]=z
        L.append(h)
        bound(h.values(),3*n-6);bound((-x for x in h.values()),len(h)-3*n+6)
        Z=[set()for _ in V]
        for u,v in h:Z[u].add(v);Z[v].add(u)
        tri={};star=collections.defaultdict(list);slots=collections.defaultdict(list)
        for u in V:
            for v in sorted(x for x in Z[u] if x>u):
                for w in sorted(x for x in Z[u]&Z[v]if x>v):
                    t=I.id();tri[u,v,w]=t
                    for a,b in ((u,v),(u,w),(v,w)):
                        F.append([-t,h[a,b]]);star[a,b].append(t)
                    for a,b,c in ((u,v,w),(v,u,w),(w,u,v)):slots[a,b].append((c,t));slots[a,c].append((b,t))
        TR.append(tri)
        for e,literal in h.items():
            A=star[e];bound(A,2)
            if len(A)<2:F.append([-literal])
            else:
                for i in range(len(A)):F.append([-literal]+A[:i]+A[i+1:])
        # No complete 4-face tetrahedron may be an isolated surface component.
        for a,b,c in tri:
            for d in Z[a]&Z[b]&Z[c]:
                if d>c:F.append([-tri[a,b,c],-tri[a,b,d],-tri[a,c,d],-tri[b,c,d]])
        for u in V:bound((-h[edge(u,v)]for v in Z[u]),len(Z[u])-3)
        # A small forbidden planar bipartite block is cheap relative to many
        # pointless face assemblies. Large rejections are added geometrically.
        for A in it.combinations(V,3):
            D=set.intersection(*(Z[u]for u in A))
            for B in it.combinations(sorted(D),3):
                if A<B:F.append([-h[edge(u,v)]for u in A for v in B])
    return F,X,Y,L,TR
def shape():
 B=[set(range(3*i,3*i+3))for i in range(5)];E=set()
 for A,C in zip(B,B[1:]+B[:1],strict=True):
  E|=set(it.combinations(sorted(A),2))|{e(u,v)for u,v in it.product(A,C)}
 assert len(E)==60
 return B,E,E|set(it.product(range(15),(15,16)))
def formula():
    B,H,E=shape();C,X,Y,L,F=encode(17,E,(set(),set()))
    I=IDPool(start_from=C.nv+1);b=I.id();C.append([b])
    append_domains(17,E,set(L[0]),set(L[1]),(set(),set()),X,C,I,b,max_degree=12)
    for A in {A for S in nx.find_cliques(nx.Graph(sorted(E)))for A in it.combinations(sorted(S),5)}:
        W=[X[e]for e in it.combinations(A,2)];C.extend([W,[-x for x in W]])
    return C
