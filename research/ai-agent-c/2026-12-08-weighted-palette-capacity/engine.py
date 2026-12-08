"""Numerical dual LP with exact rational certificate recovery; requires scipy/networkx."""
import networkx as nx, numpy as np
from scipy.optimize import linprog
from fractions import Fraction
from math import lcm
from itertools import combinations

def independent_sets(g):
    return list(nx.find_cliques(nx.complement(g)))

def fractional(g):
    V=list(sorted(g)); idx={v:i for i,v in enumerate(V)}; S=independent_sets(g)
    A=np.zeros((len(S),len(V)))
    for i,s in enumerate(S): A[i,[idx[v] for v in s]]=1
    r=linprog(-np.ones(len(V)),A_ub=A,b_ub=np.ones(len(S)),bounds=(0,None),method='highs')
    assert r.success
    q=[Fraction(float(x)).limit_denominator(100000) for x in r.x]
    d=lcm(*(x.denominator for x in q)); w=[int(x*d) for x in q]
    a=max(sum(w[idx[v]] for v in s) for s in S)
    # Lower bound is rigorous after exact enumeration, not necessarily optimal.
    return Fraction(sum(w),a),w,a,S

def verify(g,w,a):
    V=sorted(g); assert len(w)==len(V) and all(type(x)==int and x>=0 for x in w)
    W=dict(zip(V,w))
    return max(sum(W[v] for v in s) for s in independent_sets(g))<=a

def counterexamples(g,w,a):
    return [s for s in nx.enumerate_all_cliques(nx.complement(g)) if sum(w[v] for v in s)>a]

def legal_insertions(pages,project,quotient,ten=None):
    for i,p in enumerate(pages):
        for u,v in combinations(sorted(p),2):
            x,y=project[u],project[v]
            if x==y or quotient.has_edge(x,y) or p.has_edge(u,v):continue
            if ten is not None and ten[x]==ten[y]:continue
            p.add_edge(u,v); ok=nx.check_planarity(p)[0];p.remove_edge(u,v)
            if ok:yield i,u,v

def graph(n,edges):
    g=nx.Graph();g.add_nodes_from(range(n));g.add_edges_from(edges);return g
