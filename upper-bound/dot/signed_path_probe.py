"""Fixed controls for the all-order signed-path coefficient; no graph-order scan."""
import sys,random,collections,networkx as nx
from bootstrap_repair import load
def trial(G,x,rng=None):
    N={v:set(G[v]) for v in G};d=dict(G.degree());D=[x];p={x:1};Q=set(G)-{x}
    while True:
        eligible=[v for v in sorted(Q) if len(N[v]&Q)<=10]
        if not eligible:return None
        slack=[v for v in eligible if len(N[v]&Q)<=9 and sum(p[u] for u in N[v]&p.keys())]
        if slack:
            z=slack[0];p[z]=-sum(p[u] for u in N[z]&p.keys());D.append(z)
            return D,z,p[z]
        v=eligible[0] if rng is None else rng.choice(eligible)
        p[v]=-sum(p[u] for u in N[v]&p.keys());D.append(v);Q.remove(v)
def verify(G,x,w):
    D,z,value=w;assert D[0]==x and D[-1]==z and len(set(D))==len(D) and G.degree(x)==11
    p={x:1};prev={x}
    for v in D[1:]:
        d=G.degree(v)-len(set(G[v])&prev)
        assert d<=10
        p[v]=-sum(p[u] for u in set(G[v])&prev);prev.add(v)
    assert d<=9 and p[z]==value!=0
    # Actual target exponents and degrees in the induced subgraph.
    J=G.subgraph(D);out={v:sum(J.has_edge(v,w) for w in D[i+1:]) for i,v in enumerate(D)}
    out[x]-=1;out[z]+=1
    assert sum(out.values())==J.number_of_edges()
    assert all(0<=out[v]<11-G.degree(v)+J.degree(v) for v in D)
if __name__=='__main__':
    for path in sys.argv[1:]:
        G=nx.compose(*load(path));roots=[v for v in G if G.degree(v)==11];wins=[];rng=random.Random(20261229)
        for x in roots:
            w=trial(G,x)
            if not w:
                for _ in range(50):
                    w=trial(G,x,rng)
                    if w:break
            if w:verify(G,x,w);wins.append((x,len(w[0]),w[2]))
        print(path,len(wins),len(roots),collections.Counter(n for x,n,c in wins),flush=True)
