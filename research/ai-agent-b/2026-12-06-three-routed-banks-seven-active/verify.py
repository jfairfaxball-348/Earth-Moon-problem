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
assert n==95 and len(E)==556
def colouring(C,E):
    assert len(C)==n and all(x in range(9) for x in C) and all(C[u]!=C[v] for u,v in E)
colouring(g['colouring9'],E)
degree=[sum(u in e for e in E) for u in range(n)]
assert min(degree)>=9
assert len(g['donors'])==1
for d in g['donors']:
    A,B=d['ring'],d['bank']
    assert len(A)==5 and len(B)==6 and len(set(A+B))==11
    cycle={edge(u,v) for u,v in zip(A,A[1:]+A[:1])}
    assert (cycle|pairs(B)|cross(A,B))<=E
assert len(g['port_sets'])==len(g['bank_sets'])==len(g['bank_necessity'])==4
assert len(set(sum(g['bank_sets'],[])))==13
assert sorted(map(len,g['bank_sets']))==[3,3,3,4]
for U,B,a in zip(g['port_sets'],g['bank_sets'],g['bank_necessity']):
    assert len(U)==len(set(U))==10-len(B) and len(B)==len(set(B)) and not(set(U)&set(B))
    assert pairs(B)|cross(U,B)<=E
    assert a['result']=='SAT'
    H={e for e in E if not set(e)&set(B)}
    colouring(a['rainbow'],H)
    assert len({a['rainbow'][u] for u in U})==len(U)
    print(f'Cap {B}: {len(U)}-colour pattern on {U} exists after deleting only this bank.')
def partition(C):
    D={}
    return tuple(D.setdefault(x,len(D)) for x in C)

R=g['chain_bank_checks']
assert len(R)==3 and [v['bank'] for v in R]==[list(range(k,k+5)) for k in (80,85,90)]
for a in R:
    B=a['bank']
    assert pairs(B)<=E and a['blocked']
    Q={e for e in E if not set(e)&set(B)}
    K=[]
    for p in a['blocked']:
        C=p['colouring']
        colouring(C,Q)
        H=set(p['blocked_hues'])
        assert len(H)==5
        assert all(H<={C[u] for u in range(n) if u not in B and edge(u,v) in E} for v in B)
        K.append(partition(C[u] for u in range(n) if u not in B))
    assert len(K)==len(set(K))
assert len(R[-1]['blocked'])>=3
print('Verified: 95 labels, 556 planar-page edges, a full 9-core, seven individually active caps, and three distinct host partitions blocked by the newest bank.')
