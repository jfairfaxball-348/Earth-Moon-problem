"""Independent literal replay; Python 3.10+ and NetworkX. No SAT needed."""
import itertools as it
import json
from pathlib import Path
import networkx as nx

def uv(x,y):
    assert x!=y
    return tuple(sorted((x,y)))

def edges(items,n):
    q={uv(*e) for e in items}
    assert len(q)==len(items) and all(0<=u<v<n for u,v in q)
    return q

def rotation(n,E):
    G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(E)
    result,rot=nx.check_planarity(G)
    assert result
    rot.check_structure()
    assert {uv(u,v) for u,v in rot.edges()}==E
    return G

def colour(word,n,k,E):
    assert len(word)==n and all(isinstance(x,int) and 0<=x<k for x in word)
    assert all(word[u]!=word[v] for u,v in E)

def main():
    z=json.loads(Path(__file__).with_name('control.json').read_text())
    n=z['n'];N=z['quotient_order'];assert N==21 and n==23
    A,B=(edges(z[f'edges_part{i}'],n)for i in (1,2));assert not A&B
    for Q in (A,B):rotation(n,Q)
    P=A|B;colour(z['colouring9'],n,9,P)
    M=z['quotient_map'];assert len(M)==n and set(M)==set(range(N))
    X=edges(z['abstract_edges'],N);assert {uv(M[u],M[v])for u,v in P}==X
    p,q=z['rectangle'];assert p==q==2
    C=set(range(p));L=set(range(p,p+q));D=set(range(10,N))
    miss={uv(u,v) for u,v in it.product(C,L)}
    assert {e for e in X if e[1]<10}==set(it.combinations(range(10),2))-miss
    DD={e for e in X if set(e)<=D}
    G=nx.Graph();G.add_nodes_from(D);G.add_edges_from(DD)
    clique={v for v in D if G.degree(v)==10};cycle=D-clique
    assert len(clique)==6 and len(cycle)==5
    H=G.subgraph(cycle);assert nx.is_connected(H) and set(dict(H.degree()).values())=={2}
    assert len(DD)==50
    S0={10+u for u in z['guard_side0']};S1={10+u for u in z['guard_side1']};assert S0|S1==D and not S0&S1
    assert {e for e in X if e[0]<10<=e[1]}==set(it.product(C,S0))|set(it.product(L,S1))
    # K6 joined to an odd 5-cycle uses at least 9 colours. In any proper
    # nine-colouring an equal C,L pair would exclude that hue from the entire
    # donor. Then the host vertices are all different, i.e. use ten hues.
    colour(z['abstract_colouring10'],N,10,X)
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(X)))))==8
    pairs=[(u,v) for u,v in it.combinations(range(n),2) if M[u]==M[v]]
    assert len(pairs)==2 and list(map(tuple,z['remaining_pairs']))==pairs
    for phase in ('00','01','10'):
        c=z['same_phase_profiles'][phase];colour(c,n,9,P)
        assert phase==''.join(str(int(c[u]==c[v]))for u,v in pairs)
    # Phase 11 would descend to a proper nine-colouring of the verified exact-ten quotient.
    assert z['same_phase_profiles']['11'] is None
    print(f'Verified {n}/{len(P)} lift, layers {len(A)} + {len(B)}, phases 00/01/10, exact-ten {N}/{len(X)} quotient, clique 8')
if __name__=='__main__':
    main()
