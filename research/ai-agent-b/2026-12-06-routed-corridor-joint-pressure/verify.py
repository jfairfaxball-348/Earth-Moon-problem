"""Standalone audit. Requires Python 3 with NetworkX."""
import itertools
import json
from pathlib import Path
import networkx as nx

g=json.loads(Path(__file__).with_name('control.json').read_text())
n=g['n']
def edge(u,v):
    return tuple(sorted((u,v)))
def pairs(U):
    return {edge(u,v) for u,v in itertools.combinations(U,2)}
def cross(U,V):
    return {edge(u,v) for u in U for v in V}
P=[]
for k in (1,2):
    edges=[tuple(e) for e in g[f'edges_part{k}']]
    assert len(edges)==len(set(edges)) and all(0<=u<v<n for u,v in edges)
    A=nx.Graph()
    A.add_nodes_from(range(n))
    A.add_edges_from(edges)
    ok,R=nx.check_planarity(A)
    assert ok and nx.is_connected(A)
    R.check_structure()
    seen=set()
    fs=[]
    for u,v in A.edges():
        for a,b in ((u,v),(v,u)):
            if (a,b) not in seen:
                fs.append(tuple(R.traverse_face(a,b,seen)))
    assert len(seen)==2*len(edges) and n-len(edges)+len(fs)==2
    P.append(set(edges))
assert not P[0]&P[1]
E=P[0]|P[1]
assert n==78 and len(E)==456
def colouring(C,E):
    assert len(C)==n and all(x in range(9) for x in C) and all(C[u]!=C[v] for u,v in E)
colouring(g['colouring9'],E)
degree=[sum(u in e for e in E) for u in range(n)]
assert min(degree)>=9
assert len(g['donors'])==4
for d in g['donors']:
    A,B=d['ring'],d['bank']
    assert len(A)==5 and len(B)==6 and len(set(A+B))==11
    cycle={edge(u,v) for u,v in zip(A,A[1:]+A[:1])}
    assert (cycle|pairs(B)|cross(A,B))<=E
assert len(g['port_sets'])==len(g['bank_sets'])==len(g['bank_necessity'])==2
assert len(set(sum(g['bank_sets'],[])))==6
assert sorted(map(len,g['bank_sets']))==[3,3]
for U,B,a in zip(g['port_sets'],g['bank_sets'],g['bank_necessity']):
    assert len(U)==len(set(U))==10-len(B) and len(B)==len(set(B)) and not(set(U)&set(B))
    assert pairs(B)|cross(U,B)<=E
    assert a['result']=='SAT'
    H={e for e in E if not set(e)&set(B)}
    colouring(a['rainbow'],H)
    assert len({a['rainbow'][u] for u in U})==len(U)
    print(f'Cap {B}: {len(U)}-colour pattern on {U} exists after deleting only this bank.')
B=g['routed_bank']
assert B==list(range(73,78)) and pairs(B)<=E
c=g['blocked_host_colouring9']
H=set(g['routed_hues'])
assert len(c)==73 and all(x in range(9) for x in c) and len(H)==5
assert all(c[u]!=c[v] for u,v in E if v<73)
for b in B:
    assert H<={c[u] for u in range(73) if edge(u,b) in E}

J=json.loads(Path(__file__).with_name('joint.json').read_text())
assert len(J)==8
for j in J:
    R=j['repeats']
    parent=list(range(n))
    def rep(u):
        while parent[u]!=u:
            u=parent[u]
        return u
    assumed_inequalities=set()
    for U,(a,b),m in zip(g['port_sets'],R,j['marginals']):
        assert a in U and b in U and m['result']=='SAT'
        C=m['colouring9']
        colouring(C,E)
        assert C[a]==C[b] and len({C[u] for u in U})==6
        parent[rep(b)]=rep(a)
        assumed_inequalities|=pairs(U)-{edge(a,b)}
    Q={edge(rep(u),rep(v)) for u,v in E|assumed_inequalities}
    if 'clique' in j['quotient']:
        V=[rep(u) for u in j['quotient']['clique']]
        assert len(V)==len(set(V))==10 and pairs(V)<=Q
    else:
        assert j['quotient']['collision'] and any(u==v for u,v in Q)
print('Verified: full 78-label 9-core, 456 disjoint planar-page edges, four donors, three active caps, and eight genuine joint palette losses.')
