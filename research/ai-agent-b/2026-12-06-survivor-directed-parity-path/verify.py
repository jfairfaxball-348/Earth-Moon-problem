"""Replay literal two-page geometry and sparse path gate, without a SAT solver."""
import itertools
import json
from pathlib import Path
import networkx as nx
z=json.loads(Path(__file__).with_name('control.json').read_text())
n=z['n'];assert n==100
def edge(u,v):return (u,v) if u<v else (v,u)
def pages(prefix):
    P=[set(map(tuple,z[prefix+'edges_part'+str(j)]))for j in (1,2)]
    assert not P[0]&P[1]
    for E in P:
        assert all(0<=u<v<n for u,v in E)
        A=nx.Graph();A.add_nodes_from(range(n));A.add_edges_from(E)
        ok,R=nx.check_planarity(A);assert ok;R.check_structure()
    return P[0]|P[1]
old=pages('original_');new=pages('')
assert len(old)==579 and len(new)==585
assert min(sum(u in e for e in new)for u in range(n))>=9
def proper(C,E):
    assert len(C)==n and all(c in range(9)for c in C)and all(C[u]!=C[v]for u,v in E)
proper(z['colouring9'],new)
B=z['wire_bank'];S=set(B);J={e for e in new if set(e)<=S}
assert len(B)==len(S)==5 and J=={edge(u,v)for u,v in zip(B,B[1:])}
assert z['newly_blocked_surviving_palettes']
for a in z['newly_blocked_surviving_palettes']:
    C=a['colouring'];proper(C,old)
    proper(C,{e for e in new if not S&set(e)})
    L=[[h for h in range(9)if all(C[u]!=h for u in range(n)if u not in S and edge(u,v)in new)]for v in B]
    assert L==a['available'] and L==[[1],[0,1],[0,1],[0,1],[0]]
    def possible(W):
        return any(all(s[B.index(u)]!=s[B.index(v)]for u,v in W)for s in itertools.product(*L))
    assert not possible(J)and all(possible(J-{e})for e in J)
print('Checked: a real full-core path redraw excludes a formerly legal nine-colouring by pure endpoint parity.')
