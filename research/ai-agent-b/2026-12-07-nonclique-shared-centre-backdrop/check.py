import itertools as it
import json
from pathlib import Path
import sys
import networkx as nx

def e(u,v):
    assert u!=v
    return tuple(sorted((u,v)))

def check(p):
    z=json.loads(p.read_text())
    P=[set(map(tuple,z['edges_part'+str(j)]))for j in (1,2)]
    n=z['n']
    assert not P[0]&P[1]
    for W in P:
        g=nx.Graph()
        g.add_nodes_from(range(n))
        g.add_edges_from(W)
        b,x=nx.check_planarity(g)
        assert b
        x.check_structure()
    c=z['colouring9']
    assert len(c)==n and set(c)==set(range(9)) and all(c[u]!=c[v]for u,v in set.union(*P))
    M=z['quotient_map']
    q=z['target']
    N=q['n']
    E=set(map(tuple,q['edges']))
    assert sorted(set(M))==list(range(N)) and len(set.union(*P))==len(E)
    assert {e(M[u],M[v])for u,v in set.union(*P)}==E
    c=q['colouring10']
    assert len(c)==N and set(c)==set(range(10)) and all(c[u]!=c[v]for u,v in E)
    assert len(E)<=6*N-12
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))<9

    A=set(range(5))
    B=set(range(5,10))
    F=set(it.combinations(sorted(A),2))|{e(u,v)for u,v in it.product(A,B)}|{(5,6),(6,7),(7,8),(8,9),(5,9)}
    assert {x for x in E if set(x)<=A|B}==F  # exactly K5 joined to C5, hence chi 8
    U,V=map(set,q['shells'])
    D0,D1=tuple({tuple(a)for a in W}for W in q['flags'])
    for W,D in ((U,D0),(V,D1)):
        assert len(W)==10
        assert {b for b in it.combinations(sorted(W),2)if b not in E}==D
    for a in D0|D1:
        assert all(any(e(u,w)in E for w in a)for u in A|B)
    for a,b in it.product(D0,D1):
        assert any(e(u,v)in E for u,v in it.product(a,b)if u!=v)
    # In any nine-word each ten-label shell needs a repeated marked
    # pair. Each pair covers the entire regulator, so the repeats must
    # use its single spare hue. A literal conflict forbids this.
    G=nx.Graph(sorted(E))
    for u,v in q['extra_cross_contacts']:
        assert (u,v)in E and u in set(range(1,10)) and v not in A|B|{10,11}
    if q['extra_cross_contacts']:
        assert nx.is_connected(G.subgraph(set(G)-{0,10,11}))
    print(p.name,'actual',n,list(map(len,P)),'exact ten',N,len(E),'new bridges',len(q['extra_cross_contacts']))

if __name__=='__main__':
    for f in sys.argv[1:] or sorted(Path(__file__).parent.glob('control-*.json')):
        check(Path(f))
