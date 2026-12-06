"""Verify the palette lower-bound census directly; no SAT solver required."""
import itertools
import json
from pathlib import Path
import networkx as nx

D=Path(__file__).parent
g=json.loads((D.parent/'2026-12-06-three-routed-banks-seven-active'/'control.json').read_text())
def edge(u,v):
    return tuple(sorted((u,v)))
def normalized(C):
    table={}
    return tuple(table.setdefault(x,len(table)) for x in C)
n=g['n'];assert n==95
P=[set(map(tuple,g['edges_part'+str(j)]))for j in (1,2)]
E=P[0]|P[1]
assert not P[0]&P[1] and len(E)==556 and all(nx.check_planarity(nx.Graph(sorted(J)))[0]for J in P)
assert all(g['colouring9'][u]!=g['colouring9'][v]for u,v in E)
assert min(sum(v in e for e in E)for v in range(n))>=9
A=json.loads((D/'routed.json').read_text())+json.loads((D/'uniform.json').read_text())
assert sorted(a['bank']for a in A)==sorted(g['bank_sets']+[q['bank']for q in g['chain_bank_checks']])
for a in A:
    B=a['bank'];S=set(B)
    R={v:{u for u in range(n)if u not in S and edge(u,v)in E}for v in B}
    assert set(itertools.combinations(B,2))<=E
    U=sorted(set.union(*R.values()));assert U==a['neighbours']
    V={e for e in E if not S&set(e)}
    Z=set()
    for word,H in a['witnesses']:
        C=list(map(int,word));assert len(C)==n and all(c in range(9)for c in C)
        assert all(C[u]!=C[v]for u,v in V)
        h=set(H);assert len(h)>=10-len(B)and all(h<={C[u]for u in R[v]}for v in B)
        k=normalized(C[u]for u in U);assert k not in Z
        Z.add(k)
    assert len(Z)==(120 if B[0]==90 else 75)
    print(f'{B}: {len(Z)} locally distinct blocked palettes on {len(U)} contacted labels.')
