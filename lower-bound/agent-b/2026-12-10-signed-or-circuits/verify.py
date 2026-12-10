"""Independent local replay of the chart controls and signed circuit targets."""
from itertools import combinations, product
from pathlib import Path
import json
import networkx as nx
from pysat.solvers import Solver

base=Path(__file__).resolve().parent

def edge(a,b):
    assert a!=b
    return tuple(sorted((a,b)))

def edges(q,n):
    result={edge(*f) for f in q}
    assert len(result)==len(q)
    assert all(0<=a<b<n for a,b in result)
    return result

def word(w,E,n,k):
    return len(w)==n and min(w)==0 and max(w)<k and all(w[a]!=w[b] for a,b in E)

def verify_chart(P,order,n):
    assert len(order)==n
    T=nx.PlanarEmbedding()
    T.set_data(dict(enumerate(order)))
    T.add_nodes_from(range(n))
    T.check_structure()
    assert {edge(a,b) for a,b in T.edges}==P
    G=nx.Graph()
    G.add_nodes_from(range(n))
    G.add_edges_from(sorted(P))
    assert nx.check_planarity(G)[0]

def verify_controls():
    for row in json.loads((base/'rings.json').read_text()):
        n,k=row['n'],row['k']
        P=[edges(q,n) for q in row['pages']]
        assert not P[0]&P[1] and [len(p) for p in P]==[3*k+7,4*k+11]
        for Q,R in zip(P,row['rot']):
            verify_chart(Q,R,n)
        assert word(row['word'],P[0]|P[1],n,4)
        x=row['x']; h,j=row['poles']; ports=row['ports']
        assert len(ports)==k and k%2
        assert all(edge(h,p) in P[0] for p in ports)
        for i,L in enumerate(row['local']):
            a,b=ports[i],ports[(i+1)%k]
            assert edge(a,b) in P[0]|P[1]
            for g in range(2):
                E=edges(L[g],n)
                assert E<=P[g] and edge(x,a) not in E and edge(x,b) not in E
                for p in (a,b):
                    assert not nx.check_planarity(nx.Graph(E|{edge(x,p)}))[0]
        print('native all-sealed odd control:',n,len(P[0]|P[1]),'exact-four by odd wheel')

def claim_or(E, pairs):
    V=sorted({a for x in E for a in x})
    Vt={a:i for i,a in enumerate(V)}
    v=lambda a,c:1+9*Vt[a]+c
    assert all(edge(*p) not in E for p in pairs)
    G=nx.Graph(sorted(E))
    Q=max(nx.find_cliques(G),key=len)
    F=[[v(a,c)for c in range(9)] for a in V]
    F.extend([-v(a,c),-v(a,d)] for a in V for c,d in combinations(range(9),2))
    F.extend([-v(a,c),-v(b,c)] for a,b in E for c in range(9))
    F.extend([v(a,i)] for i,a in enumerate(Q))
    with Solver(name='cadical195',bootstrap_with=F) as solver:
        assert solver.solve()
        solver.append_formula([-v(a,c),-v(b,c)] for a,b in pairs for c in range(9))
        assert not solver.solve()

def verify_signed():
    scopes=list(product((1,2),(4,5)))
    # None means neither tip agrees with its hub. The adjacent two tips
    # cannot both agree, so this exhausts every potential nine-colouring.
    assert not any(all(a==u or b==v for u,v in scopes)
                   for a,b in product((None,1,2),(None,4,5)))
    for i in range(3):
        d=json.loads((base/f'target-{i}.json').read_text())
        n=d['n']; F=[edges(q,n) for q in d['scopes']]
        E=edges(d['edges'],n)
        assert len(F)==4 and E==set.union(*F)|{(1,2),(4,5)}
        assert word(d['word10'],E,n,10)
        roles=[]
        for (u,v),Q in zip(scopes,F):
            S={a for f in Q for a in f}
            assert S&set(range(6))=={0,3,u,v}
            roles.append(S-set(range(6)))
            claim_or(Q,[(0,u),(3,v)])
        assert sum(map(len,roles))==len(set.union(*roles))
        graph=nx.Graph(sorted(E))
        assert max(map(len,nx.find_cliques(graph)))<=8
        if i==0:
            for u in (1,2):
                L=[Q for (a,b),Q in zip(scopes,F) if a==u]
                A,B=[{a for f in Q for a in f} for Q in L]
                assert A & B=={0,u,3}
                for Q in L:
                    assert max(map(len,nx.find_cliques(nx.Graph(Q|{(0,u)}))))>=9
        print('signed four-OR target:',n,len(E),
              'exact-ten, nonbiplanar by one-hinge lemma' if i==0 else 'exact-ten, geometry not certified')

if __name__=='__main__':
    verify_controls()
    verify_signed()
