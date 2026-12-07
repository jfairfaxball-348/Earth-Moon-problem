import itertools as it
import json
from pathlib import Path
import networkx as nx

P=Path(__file__).resolve().parent
def edge(u,v):
    assert u!=v
    return tuple(sorted((u,v)))

def clique(X):
    return set(it.combinations(sorted(X),2))

def cycle(X):
    return {edge(u,X[i-1])for i,u in enumerate(X)}

def verify(file,expected):
    z=json.loads(file.read_text())
    q=z['target']
    E=set(map(tuple,q['edges']))
    R=set(q['core'])
    W=q['frame']
    H=set(range(12,23))
    C=set(q['packet_visible'])
    B=set(q['packet_missed'])
    x,y=q['donor_centres']
    u=q['omitted_regulator']
    assert R==set(range(5)) and W==list(range(5,12))
    assert x in (5,6) and ((y in range(7,12)) if expected==7 else y in (5,6))
    assert u in R and H==C|B and not C&B and (len(C),len(B))==(3,8)
    A=clique(R)|{(5,6)}|cycle(W[2:])|{edge(a,b)for a,b in it.product(W[:2],W[2:])}
    A|={(v,w)for v,w in it.product(R,W)if v!=u or w not in (x,y)}
    A|=clique(range(17,23))|cycle(list(range(12,17)))|{(v,w)for v,w in it.product(range(12,17),range(17,23))}
    A|={edge(u,v)for v in B}|{edge(v,w)for v,w in it.product((x,y),C)}
    assert E==A and len(E)==123 and q['n']==23
    t=q['colouring10']
    assert len(t)==23 and set(t)==set(range(10)) and all(t[v]!=t[w]for v,w in E)
    G=nx.Graph(sorted(E))
    assert max(map(len,nx.find_cliques(G)))==8
    S={u,x,y}
    X,Y=sorted((set(a)for a in nx.connected_components(G.subgraph(set(G)-S))),key=len)
    assert len(X)==9 and Y==H and {edge(*a)for a in G.subgraph(S).edges()}=={edge(x,y)}
    com=set(G[x])&set(G[y])
    assert len(com&X)==expected and com&Y=={13,14,17}
    assert not (set(G[u])&set(G[x])&H) and not (set(G[u])&set(G[y])&H)

    n=z['n']
    c=z['colouring9']
    M=z['quotient_map']
    pages=[set(map(tuple,z['edges_part'+str(j)]))for j in (1,2)]
    assert n==34 and not pages[0]&pages[1] and list(map(len,pages))==[62,61]
    assert sorted(set(M))==list(range(23)) and {edge(M[x],M[y])for x,y in set.union(*pages)}==E
    assert len(c)==n and set(c)==set(range(9))
    for W in pages:
        J=nx.Graph()
        J.add_nodes_from(range(n))
        J.add_edges_from(W)
        ok,em=nx.check_planarity(J)
        assert ok
        em.check_structure()
        assert all(c[u]!=c[v]for u,v in W)
    options=list(it.product(com&X,com&Y))
    diag=double=0
    for U,V in options:
        K=[(a,b)for a,b in options if a!=U and b!=V]
        diag+=len(K)
        double+=sum(a!=u0 and b!=v0 for (a,b),(u0,v0) in it.combinations(K,2))
    return G.degree(),(len(options),diag,double)

if __name__=='__main__':
    other=P.parent/'2026-12-07-one-packet-pole-rim'/'control.json'
    R,A=verify(other,7)
    S,B=verify(P/'two-poles.json',9)
    assert A==(21,252,630) and B==(27,432,1512)
    assert sorted(dict(R).values())!=sorted(dict(S).values())
    print('Two nonisomorphic exact-ten targets and both page-sewing ledgers verified.')
