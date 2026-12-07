import collections
import json
from pathlib import Path
import networkx as nx

p=Path(__file__).resolve().parent
r=json.loads((p.parent/'2026-12-07-two-indirect-spare-supports'/'control-45.json').read_text())['target']
z=json.loads((p/'control.json').read_text())

def edge(a,b):
    assert a!=b
    return tuple(sorted((a,b)))

E=set(map(tuple,r['edges']))
M=list(range(r['n']))
C=r['core']
S=[set(h['misses'])for h in r['shells']]
for t in z['steps']:
    a,b=t['missed_guard_seam']
    assert a<b and (a,b) not in E
    assert any(a in x and b in y for i,x in enumerate(S)for j,y in enumerate(S)if i!=j)
    G=nx.Graph(sorted(E))
    H=set(G[a])&set(G[b])
    assert len(H)==t['duplicates_saved'] and len(H&set(C))==t['shared_regulator_contact_count']
    V=[i-int(i>b)for i in range(len(set(M)))]
    V[b]=V[a]
    E={edge(V[u],V[v])for u,v in E}
    M=[V[u]for u in M]
    S=[{V[u]for u in W}for W in S]
    C=[V[i]for i in C]
q=z['target']
assert M==z['base_to_new'] and r==z['base_target'] and E==set(map(tuple,q['edges']))
assert q['n']==43 and len(E)==246 and nx.node_connectivity(nx.Graph(sorted(E)))==4
assert nx.node_connectivity(nx.Graph(r['edges']))==3
assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))<9
c=q['colouring10']
assert set(c)==set(range(10)) and len(c)==43 and all(c[a]!=c[b]for a,b in E)
P=[set(map(tuple,z['edges_part'+str(i)]))for i in (1,2)]
assert not P[0]&P[1] and list(map(len,P))==[123,123]
for W in P:
    g=nx.Graph()
    g.add_nodes_from(range(50))
    g.add_edges_from(W)
    ok,R=nx.check_planarity(g)
    assert ok
    R.check_structure()
A=z['quotient_map']
assert {edge(A[u],A[v])for u,v in set.union(*P)}==E
c=z['colouring9']
assert len(c)==z['n']==50 and set(c)==set(range(9)) and all(c[a]!=c[b]for a,b in set.union(*P))
print('Two cross-shell guard identifications and balanced literal lift verified.')
