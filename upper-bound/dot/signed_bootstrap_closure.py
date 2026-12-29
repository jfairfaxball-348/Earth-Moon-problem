"""Combine greedy, Gallai and signed-path absorption in any finite quotient.
The optional signed search is a certificate finder, not an exhaustive proof of
absence. Every returned deletion certificate is mathematically sufficient.
"""
import random
import networkx as nx
from gallai_bootstrap import badblocks

def signed_patch(Q, x, k=11, pinned=(), rng=None):
    assert Q.degree(x)==k and x not in pinned
    N={v:set(Q[v]) for v in Q};D=[x];p={x:1};remaining=set(Q)-{x}
    while True:
        eligible=[v for v in sorted(remaining) if v not in pinned and len(N[v]&remaining)<k]
        if not eligible:return None
        slack=[v for v in eligible if len(N[v]&remaining)<=k-2 and sum(p[u] for u in N[v]&p.keys())!=0]
        if slack:
            z=slack[0];p[z]=-sum(p[u] for u in N[z]&p.keys());D.append(z)
            J=Q.subgraph(D)
            target={v:sum(J.has_edge(v,w) for w in D[i+1:]) for i,v in enumerate(D)}
            target[x]-=1;target[z]+=1
            assert sum(target.values())==J.number_of_edges()
            assert all(0<=target[v]<k-Q.degree(v)+J.degree(v) for v in D)
            return {'vertices':D,'source':x,'sink':z,'coefficient':p[z],'target':target}
        v=eligible[0] if rng is None else rng.choice(eligible)
        p[v]=-sum(p[u] for u in N[v]&p.keys());D.append(v);remaining.remove(v)

def combined_peel(Q,k=11,pinned=(),random_orders=0,seed=20261229):
    """Return terminal quotient and restoration certificates."""
    Q=Q.copy();pinned=set(pinned);steps=[];rng=random.Random(seed)
    while Q:
        eligible=[v for v in Q if v not in pinned and Q.degree(v)<k]
        if eligible:
            for v in eligible:
                steps.append({'kind':'greedy','vertices':[v]});Q.remove_node(v)
            continue
        B=next(badblocks(Q,k,pinned),None)
        if B is not None:
            steps.append({'kind':'degree-list','vertices':B});Q.remove_nodes_from(B)
            continue
        found=None
        for x in sorted(Q):
            if x in pinned or Q.degree(x)!=k:continue
            found=signed_patch(Q,x,k,pinned)
            if found is None:
                for _ in range(random_orders):
                    found=signed_patch(Q,x,k,pinned,rng)
                    if found is not None:break
            if found is not None:break
        if found is None:break
        steps.append({'kind':'signed-path',**found});Q.remove_nodes_from(found['vertices'])
    return Q,steps
