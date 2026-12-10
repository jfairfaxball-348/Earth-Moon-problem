"""Independent edge, chart, palette and separator proofs."""
from itertools import combinations
from pathlib import Path
import json
import networkx as nx
from pysat.solvers import Solver

root=Path(__file__).resolve().parent
def rk(P,S):
    G=nx.Graph();G.add_nodes_from(S);G.add_edges_from(P)
    return len(P)-len(S)+nx.number_connected_components(G)
def e(a,b):
    assert a!=b
    return tuple(sorted((a,b)))
def es(P):return {e(*f)for f in P}
def load(name):return json.loads((root/name).read_text())
def chart(D):
    n=D['n'];P=list(map(es,D['pages']));assert not P[0]&P[1]
    for Q,R in zip(P,D['rot']):
        H=nx.PlanarEmbedding();H.set_data(dict(enumerate(R)));H.add_nodes_from(range(n));H.check_structure()
        assert {e(a,b)for a,b in H.edges}==Q
        assert nx.check_planarity(nx.Graph(Q))[0]
    return P[0]|P[1]
def satword(n,E,k,pins=()):
    v=lambda a,c:1+k*a+c
    C=[[v(a,c)for c in range(k)]for a in range(n)]
    C.extend([-v(a,c),-v(a,d)]for a in range(n)for c,d in combinations(range(k),2))
    C.extend([-v(a,c),-v(b,c)]for a,b in E for c in range(k))
    C.extend([v(a,c)]for a,c in pins)
    with Solver(name='cadical195',bootstrap_with=C)as s:return s.solve()
def rim_word(R,i):
    return {R[i]:0}|{R[(i+j)%5]:1+j%2 for j in range(1,5)}
def cap_drop(T,H,P):
    L=set(T)
    assert {v for f in H for v in f}<=L
    k=len(T);G=nx.Graph();G.add_nodes_from(T);G.add_edges_from(H)
    if k==8:
        assert H==set(combinations(sorted(T),2))
    else:
        assert k==10 and len(H)==40
        U={u for u,d in G.degree if d==9}
        V=L-U
        assert len(U)==len(V)==5 and nx.is_isomorphic(G.subgraph(V),nx.cycle_graph(5))
    a,b=P[0];c,d=P[1]
    assert len({a,b,c,d})==4
def local():
    for f in ('clique-rim-13.json','nonclique-path-14.json','nonclique-rim-15.json'):
        D=load(f);n=D['n'];E=chart(D)
        assert not satword(n,E,7) and satword(n,E,8)
        if f=='nonclique-path-14.json':
            assert satword(n,E,9,[(0,0),(1,1),(2,2),(3,3)])
            assert not satword(n,E,9,[(0,0),(1,1),(2,0),(3,1)])
            print(n,len(E),'exact eight, P4 two-hue mode excluded in nine')
            continue
        R=D['rim']
        assert set(R)==({0,1,2,3,4} if n==13 else {0,1,2,3,14})
        assert {e(a,R[(i+1)%5])for i,a in enumerate(R)} <= E
        modes=[i for i in range(5)if satword(n,E,9,rim_word(R,i).items())]
        assert len(modes)==4
        print(n,len(E),'exact eight, singleton indices in nine',modes)
def accepts(P,R,K,w):
    B=nx.Graph();Z=[('c',i)for i in range(9)];B.add_nodes_from(K+Z)
    for u in K:
        seen={w[v]for v in R if e(u,v)in P}
        B.add_edges_from((u,('c',c))for c in range(9)if c not in seen)
    M=nx.algorithms.bipartite.maximum_matching(B,top_nodes=set(K))
    return all(u in M for u in K)
def global_():
    for D in load('targets.json'):
        n=D['n'];R=D['rim'];E=es(D['edges']);parts=[es([f for p in P for f in p])for P in D['parts']]
        assert E==set.union(*parts)
        K0,H0,H1=D['core_vertices'];U=D['upper']
        C={e(a,R[(i+1)%5])for i,a in enumerate(R)}
        assert parts[1]==C|set(combinations(sorted(U),2))|{e(a,b)for a in U for b in R}
        assert len(K0)==8 and set(combinations(sorted(K0),2))<=parts[0]
        modes=[i for i in range(5)if accepts(parts[0],R,K0,rim_word(R,i))]
        assert modes==D['blocked_singletons'] and len(modes)==2
        for H,P,i in zip((H0,H1),parts[2:],modes):
            assert len(H)==8 and set(combinations(sorted(H),2)) <= P
            ports=[R[(i+1+j)%5]for j in range(4)]
            rimpart=rim_word(R,i)
            assert all(len({rimpart[v]for v in ports if e(v,u)in P})==2 for u in H)
            assert len({rimpart[v]for v in ports})==2
        q=D['word10'];assert len(q)==n and max(q)==9 and all(q[a]!=q[b]for a,b in E)
        assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))==8
        print(n,len(E),'exact ten')
        if D['variant']==2:
            S=set(R)|{D['hinge']};W=sorted(e for e in E if set(e)<=S);G=nx.Graph(sorted(E))
            cc=nx.number_connected_components(G.subgraph(set(G)-S));assert cc==4
            need=2*(cc-1)
            budget=min(sum(max(0,cc-1-rk(A,S))for A in [
                         [f for j,f in enumerate(W)if m>>j&1],
                         [f for j,f in enumerate(W)if not(m>>j&1)]])for m in range(1<<len(W)))
            assert budget==3 and 6*n-12-len(E)==2
            print('Shared wheel needs at least 3 units of separator slack; only 2 available')
        elif D['variant']==0:
            assert len(set(U)&(set(H0)|set(H1)))==0
            print('Separated Sulanke cap and private K8 forbidden by cross-port contraction')
if __name__=='__main__':local();global_()
