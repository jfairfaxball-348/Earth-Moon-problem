import itertools as it
import json
from pathlib import Path
import networkx as nx

def edge(u,v):
    assert u!=v
    return tuple(sorted((u,v)))

def clique(S):
    return set(it.combinations(sorted(S),2))

def cycle(L):
    return {edge(u,L[i-1])for i,u in enumerate(L)}

def join(A,B):
    return {edge(u,v)for u,v in it.product(A,B)}

def main():
    z=json.loads(Path(__file__).with_name('control.json').read_text())
    q=z['target'];E=set(map(tuple,q['edges']))
    W=set(map(tuple,q['ore_edges']))
    D=set(map(tuple,q['inequality_edges']))
    F=clique(range(8))-{(0,1)}|clique(range(8,15))|join(range(15),[15,16])
    U={a for a in range(8,15)if (0,a)in W}
    V={a for a in range(8,15)if (1,a)in W}
    assert U and V and not U&V and U|V==set(range(8,15))
    assert W==F|join([0],U)|join([1],V)
    R=q['donor_clique'];S=q['donor_cycle'];J=clique(R)|cycle(S)|join(R,S)
    assert len(R)==6 and len(S)==5 and not set(R)&set(S)
    assert J<=D<=J|join([15,16],R+S)
    assert all((15,v)in D or (16,v)in D for v in R+S)
    a,b=q['anchor_pair'];M=q['parent_map']
    assert a in R+S and b in range(15) and M[a]==M[b]
    assert len(set(M))==27 and len(M)==28
    assert E=={edge(M[u],M[v])for u,v in W|D} and len(E)==145
    # The two ports must agree in nine colours by the eight-Ore
    # donor. They must disagree by complete combined nine-donor coverage.
    t=q['colouring10']
    assert len(t)==27 and set(t)==set(range(10)) and all(t[u]!=t[v]for u,v in E)
    assert nx.node_connectivity(nx.Graph(sorted(E)))==3
    n=z['n'];c=z['colouring9'];P=[set(map(tuple,z['edges_part'+str(j)]))for j in (1,2)]
    assert n==36 and len(c)==n and set(c)==set(range(9)) and not P[0]&P[1]and list(map(len,P))==[73,72]
    assert {edge(z['quotient_map'][u],z['quotient_map'][v])for u,v in set.union(*P)}==E
    for Q in P:
        g=nx.Graph()
        g.add_nodes_from(range(n))
        g.add_edges_from(Q)
        ok,em=nx.check_planarity(g)
        assert ok and all(c[u]!=c[v]for u,v in Q)
        em.check_structure()
    print('Opposite palettes with one anchor, exact-ten target and actual 36-label lift verified.')

if __name__=='__main__':
    main()
