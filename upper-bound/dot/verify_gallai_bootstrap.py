"""Check a one-pair, one-degree-list-block certificate without block-finder code."""
import sys,json,collections,networkx as nx
def check(G,d):
    root=d['root'];a,b=d['pair'];B=set(d['block'])
    assert {a,b}<=set(G[root]) and not G.has_edge(a,b) and a<b
    Q=nx.Graph();mp={v:(a if v==b else v) for v in G}
    Q.add_nodes_from(mp.values())
    Q.add_edges_from((mp[u],mp[v]) for u,v in G.edges)
    O=Q.copy();steps=[]
    def greedy():
        while True:
            v=next((v for v in sorted(Q) if v!=a and Q.degree(v)<=10),None)
            if v is None:return
            Q.remove_node(v);steps.append([v])
    greedy()
    assert root not in Q and B<=set(Q) and a not in B
    assert all(Q.degree(v)==11 for v in B)
    J=Q.subgraph(B);n=len(B);m=J.number_of_edges()
    assert n>=4 and nx.is_connected(J)
    assert all(nx.is_connected(J.subgraph(B-{v})) for v in B)
    assert m<n*(n-1)//2 and not(n%2 and m==n and all(J.degree(v)==2 for v in B))
    Q.remove_nodes_from(B);steps.append(sorted(B));greedy()
    assert set(Q)=={a}
    f={a:0}
    def extend(L):
        if not L:return True
        v=min(L,key=lambda u:len(set(range(11))-{f[w] for w in O[u] if w in f}))
        for c in sorted(set(range(11))-{f[w] for w in O[v] if w in f}):
            f[v]=c
            if extend(L-{v}):return True
            del f[v]
        return False
    for step in reversed(steps):assert extend(set(step))
    h={v:f[mp[v]] for v in G}
    assert all(h[u]!=h[v] for u,v in G.edges)
    return len(set(h.values()))
def main():
    doc=json.load(open(sys.argv[1]))
    for name,d in doc.items():
        A,B=[nx.from_sparse6_bytes(s.encode()) for s in d['layers_sparse6']]
        assert nx.check_planarity(A)[0] and nx.check_planarity(B)[0]
        G=nx.compose(A,B);seen=set();colors=collections.Counter()
        for w in d['witnesses']:
            assert w['root'] not in seen;seen.add(w['root']);colors[check(G,w)]+=1
        assert seen=={v for v in G if G.degree(v)==11}
        print(name,len(seen),"roots verified",dict(colors))
if __name__=='__main__':main()
