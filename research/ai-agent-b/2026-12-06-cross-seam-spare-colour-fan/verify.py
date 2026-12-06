"""Replay the complementary seam and the literal cross-bank repair."""
import json,itertools
from pathlib import Path
import networkx as nx
g=json.loads(Path(__file__).with_name('control.json').read_text())
n=g['n'];assert n==18
P=[set(map(tuple,g['base_edges_part'+str(j)]))for j in (1,2)]
Q=[set(map(tuple,g['edges_part'+str(j)]))for j in (1,2)]
assert not(P[0]&P[1]or Q[0]&Q[1])
assert all(nx.check_planarity(nx.Graph(sorted(W)))[0]for W in P+Q)
E=P[0]|P[1];F=Q[0]|Q[1];assert len(E)==77 and len(F)==95 and E<=F
c=g['colouring9'];assert len(c)==n and all(x in range(9)for x in c)and all(c[u]!=c[v]for u,v in F)
a,b,C=g['literal_parent_blocked_by_fan'];assert len(C)==n and all(x in range(9)for x in C)
assert all(C[u]!=C[v]for u,v in E)and C[a]==C[b] and (a,b)in F-E
assert len(set(C[:9]))==7 and C[0] not in C[1:9]
B=[range(9,12),range(12,18)]
def edge(a,b):
    return tuple(sorted((a,b)))
assert not any(v<9 for u,v in E)
assert all(set(itertools.combinations(Q,2))<=E for Q in B)
assert not any(9<=u<12<=v for u,v in E)
assert all(edge(v,b)in E for v in range(9) for b in (10,11))
assert all(edge(v,9)in E for v in range(1,9)) and (0,9)not in E
assert set(g['new_pair_targets'])=={v for v in B[1] if (10,v)in F and (11,v)in F}
assert g['new_pair_targets']
def extend(Q,C):
    L=[set(range(9))-{C[u]for u in range(9)if edge(u,v)in E}for v in Q]
    return any(len(set(p))==len(p)for p in itertools.product(*L))
def colours(blocks):
    C=[-1]*9;C[0]=0;k=1
    for A in blocks:
        for u in A:C[u]=k
        k+=1
    for u in range(1,9):
        if C[u]==-1:C[u]=k;k+=1
    return C
R=[]
for A in itertools.combinations(range(1,9),3):R.append(colours([A]))
for A in itertools.combinations(range(1,9),4):
    for j in range(1,4):R.append(colours([(A[0],A[j]),tuple(u for i,u in enumerate(A)if i not in (0,j))]))
assert len(R)==266
for c in R:
    assert len(set(c))==7 and all(extend(Q,c)for Q in B)
print('Checked: all 266 seven-colour port partitions with port 0 singleton extend in the base; the 95-edge augmentation blocks a literal old palette through a real cross-bank fan.')
