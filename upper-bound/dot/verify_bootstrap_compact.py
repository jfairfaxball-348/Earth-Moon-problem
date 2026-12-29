"""Independently reconstruct activation orders from compact group witnesses.
Usage: python verify_bootstrap_compact.py tbA_layers.s6 bootstrap_tbA_witnesses.json
"""
import json,sys,networkx as nx
A,B=[nx.from_sparse6_bytes(s.strip().encode()) for s in open(sys.argv[1]) if s.strip()]
assert nx.check_planarity(A)[0] and nx.check_planarity(B)[0]
G=nx.compose(A,B); seen=set()
for d in json.load(open(sys.argv[2])):
    x=d['root']; groups=list(map(set,d['groups'])); P=set.union(*groups)
    assert x not in seen; seen.add(x)
    assert len(P)==sum(map(len,groups)) and P<=set(G[x])
    assert all(not G.has_edge(u,v) for g in groups for u in g for v in g if u!=v)
    N={v:set(G[v]) for v in G}
    r={v:sum(max(0,len(N[v]&g)-1) for g in groups) for v in G}
    S=set(); order=[]
    while True:
        batch=[v for v in sorted(G) if v not in P|S and len(N[v]&S)+r[v]>=G.degree(v)-10]
        if not batch: break
        for v in batch:
            assert len(N[v]&S)+r[v]>=G.degree(v)-10
            S.add(v); order.append(v)
    assert x in S and len(S)==d['deleted'] and S==set(G)-P
    f={v:i for i,g in enumerate(groups) for v in g}
    for v in reversed(order):
        avail=set(range(11))-{f[u] for u in N[v] if u in f}
        assert avail,(x,v);f[v]=min(avail)
    assert len(f)==len(G) and all(f[u]!=f[v] for u,v in G.edges)
    print(x,len(S),len(groups),len(set(f.values())))
assert seen=={u for u in G if G.degree(u)==11}
print("All degree-11 roots verified.")
