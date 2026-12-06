"""Replay both two-cut reductions on simple four-colour controls."""
import itertools
import networkx as nx

def e(u,v):
    return tuple(sorted((u,v)))
def graph(E,V):
    G=nx.Graph();G.add_nodes_from(V);G.add_edges_from(sorted(E))
    return G
def palettes(V,E,k):
    X=sorted(V)
    for W in itertools.product(range(k),repeat=len(X)):
        c=dict(zip(X,W,strict=True))
        if all(c[u]!=c[v] for u,v in E):yield c
def identify(E,u,v):
    return {e(u if a==v else a,u if b==v else b) for a,b in E}
def main():
    u,v=0,1
    B=set(itertools.combinations(range(4),2))-{(u,v)}
    # In three colours, B forces u=v. On W the triangle 4,5,6 and the
    # listed contacts force u!=v without inserting their missing edge.
    W={(4,5),(4,6),(5,6),(0,4),(0,5),(1,6)}
    E=B|W
    assert {c[u]==c[v] for c in palettes(range(4),B,3)}=={True}
    assert {c[u]==c[v] for c in palettes([0,1,4,5,6],W,3)}=={False}
    assert not any(palettes(range(7),E,3))
    for case in (0,1):
        if case==0:parts=[W,B]
        else:
            A=W-{(1,6),(4,5)}
            parts=[A,B|W.difference(A)]
        assert parts[0]|parts[1]==E and not parts[0]&parts[1]
        assert all(nx.check_planarity(graph(H,range(7)))[0] for H in parts)
        X=[H&W for H in parts];Y=[H&B for H in parts]
        hit=[j for j,H in enumerate(X) if nx.has_path(graph(H,range(7)),u,v)]
        if hit:
            assert case==0
            Y[hit[0]].add((u,v));R=Y
        else:
            assert case==1
            R=[identify(H,u,v) for H in X]
            R[1]-=R[0]
        V=set(itertools.chain.from_iterable(R[0]|R[1]))
        assert len(V)==4 and all(nx.check_planarity(graph(H,V))[0] for H in R)
        assert not any(palettes(V,R[0]|R[1],3))
        assert any(palettes(V,R[0]|R[1],4))
    print('both reductions verified: two seven-label controls reduce to planar K4')
if __name__=='__main__':main()
