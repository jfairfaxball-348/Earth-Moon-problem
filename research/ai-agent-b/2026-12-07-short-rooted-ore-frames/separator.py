"""A two-page deficit lower bound from cycles through a vertex separator."""
import itertools as it
import networkx as nx

def edge(u,v):return (u,v) if u<v else (v,u)

def cycle_masks(S,P):
    # Each triangulated layer contains a separating simple cycle on S;
    # retain only minimum length per set of potentially non-ghost edges.
    I={e:i for i,e in enumerate(sorted(P))};best={}
    for k in range(3,len(S)+1):
        for A in it.combinations(S,k):
            for X in it.permutations(A[1:]):
                if X[0]>X[-1]:continue
                Y=(A[0],)+X
                C=tuple(sorted(edge(Y[i],Y[(i+1)%k])for i in range(k)))
                M=sum(1<<I[e]for e in C if e in I)
                if M not in best or k<len(best[M]):best[M]=C
    return best

def need(S,P):
    B=cycle_masks(sorted(S),P);L=list(B.items());best=6;arg=None
    for a,(A,C) in enumerate(L):
        for F,D in L[a:]:
            b=len(C)+len(D)-(A|F).bit_count()
            if b<best:best=b;arg=C,D
            if best==0:return best,arg
    return best,arg

def first(G,cap=6):
    n=len(G);deficit=6*n-12-G.number_of_edges()
    if deficit>=6:return None
    SS={tuple(sorted(G[v]))for v in G if 3<=G.degree[v]<=cap}
    if nx.node_connectivity(G)<=cap:
        SS.update(tuple(sorted(S))for S in nx.all_node_cuts(G)if 3<=len(S)<=cap)
    for S in sorted(SS,key=lambda X:(len(X),X)):
        Y=G.subgraph(set(G)-set(S))
        if len(Y)<2 or nx.is_connected(Y):continue
        P={edge(u,v)for u,v in G.subgraph(S).edges}
        k,A=need(S,P)
        if k>deficit:return dict(separator=S,separator_edges=sorted(P),bound=k,deficit=deficit,best_cycles=A)
    return None
