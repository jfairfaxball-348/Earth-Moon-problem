"""Unconditional two-page no-room certificates using one-slot planar completions."""
import itertools as it
import networkx as nx
from separator import edge

def masks(G,S):
    """Necessary edge footprints for a separator in layers of deficit zero/one."""
    S=set(S);X=G.subgraph(S);E={edge(u,v)for u,v in X.edges}
    # On at most six separator labels, enumerate every cycle, not just a basis.
    A=set()
    for k in range(3,len(S)+1):
        for U in it.combinations(sorted(S),k):
            for V in it.permutations(U[1:]):
                if V[0]>V[-1]:continue
                W=(U[0],)+V;F=frozenset(edge(W[j],W[(j+1)%k]) for j in range(k))
                if F<=E:A.add(F)
    B=set(A)
    # If a completion edge only closes a cycle on S, two edges in S
    # must occur consecutively in the original layer.
    for u in sorted(S):
        for v,w in it.combinations(sorted(X[u]),2):
            B.add(frozenset((edge(u,v),edge(u,w))))
    # If xy bridges different sides of S, the two opposite vertices
    # of its incident triangles are both in S. Either the other
    # diagonal st is absent (use a separator-preserving completion
    # instead, handled above), or st and these four spokes are real.
    for s,t in E:
        V=(set(G[s])&set(G[t]))-S
        comps=list(nx.connected_components(G.subgraph(set(G)-S)))
        for L,R in it.combinations(comps,2):
            for x,y in it.product(sorted(V&L),sorted(V&R)):
                B.add(frozenset((edge(s,t),edge(s,x),edge(s,y),edge(t,x),edge(t,y))))
    def small(Z):
        out=[]
        for F in sorted(Z,key=lambda F:(len(F),tuple(sorted(F)))):
            if not any(W<=F for W in out):out.append(F)
        return out
    return small(A),small(B)

def obstruction(G,S):
    assert not nx.is_connected(G.subgraph(set(G)-set(S)))
    d=6*len(G)-12-G.number_of_edges()
    if d>=4:return None
    P,Q=masks(G,S);U={0:P,1:Q,2:[frozenset()],3:[frozenset()]}
    if any(not A&B for u in range(max(d+1,0)) for A in U[u] for B in U[d-u]):return None
    return dict(separator=list(sorted(S)),deficit=d,zero=[sorted(A)for A in P],one=[sorted(A)for A in Q])

def first(G,cap=6):
    d=6*len(G)-12-G.number_of_edges()
    if d>=4:return None
    SS={tuple(sorted(G[v]))for v in G if 3<=G.degree[v]<=cap}
    if nx.node_connectivity(G)<=cap:SS|={tuple(sorted(S))for S in nx.all_node_cuts(G)if 3<=len(S)<=cap}
    for S in sorted(SS,key=lambda A:(len(A),A)):
        if len(G)-len(S)<2 or nx.is_connected(G.subgraph(set(G)-set(S))):continue
        D=obstruction(G,S)
        if D:return D
    return None
