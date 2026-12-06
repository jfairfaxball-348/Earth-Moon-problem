"""Independently replay literal pages and all three conditional bank relations."""
import itertools
import json
from pathlib import Path
import networkx as nx
z=json.loads(Path(__file__).with_name('control.json').read_text())
n=z['n'];B=z['bank_sets'];U=set().union(*map(set,B));C=z['conditional_old_colouring']
def edges(prefix):
    P=[set(map(tuple,z[prefix+'edges_part'+str(j)]))for j in (1,2)]
    assert not P[0]&P[1]
    for A in P:
        assert all(0<=u<v<n for u,v in A)
        G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(A)
        ok,R=nx.check_planarity(G);assert ok;R.check_structure()
    return P[0]|P[1]
def proper(C,E):
    assert len(C)==n and all(c in range(9)for c in C)and all(C[u]!=C[v]for u,v in E)
def ed(u,v):return tuple(sorted((u,v)))
old=edges('original_');E=edges('')
assert n==95 and len(E)==556 and min(sum(u in e for e in E)for u in range(n))>=9
proper(C,old);proper(z['colouring9'],E)
proper(C,[e for e in E if not U&set(e)])
D=[]
for Q in B:
    assert set(itertools.combinations(Q,2))<=E
    W=[[h for h in range(9)if all(C[v]!=h for v in range(n)if v not in U and ed(u,v)in E)]for u in Q]
    D.append([d for d in itertools.product(*W)if len(set(d))==len(Q)])
assert all(D)
scopes=list(itertools.combinations(range(3),2))
def compatible(i,j,a,b):
    return all(a[k]!=b[l] for k,u in enumerate(B[i])for l,v in enumerate(B[j])if ed(u,v)in E)
R={}
for i,j in scopes:
    M=[]
    for a in D[i]:
        M.append(sum(1<<s for s,b in enumerate(D[j])if compatible(i,j,a,b)))
    assert any(M)
    R[i,j]=M
for i,P in enumerate(R[0,1]):
    while P:
        x=P&-P;P^=x;j=x.bit_length()-1
        assert not (R[0,2][i]&R[1,2][j])
assert [tuple(a['pair'])for a in z['block_ablations']]==scopes
for a in z['block_ablations']:
    i,j=a['pair'];A={ed(u,v)for u in B[i]for v in B[j]}&E
    assert A==set(map(tuple,a['removed'])) and A
    q=a['col'];proper(q,E-A)
    assert all(q[u]==C[u]for u in range(n)if u not in U)
assert len(z['extra_cross_bank_edges'])==8
assert all(tuple(e)in E-old for e in z['extra_cross_bank_edges'])
print('Domain sizes:',list(map(len,D)))
print('Pair relations:',[sum(v.bit_count() for v in R[q])for q in scopes])
print('Verified: no compatible triple, and omitting any pair-link block restores one.')
