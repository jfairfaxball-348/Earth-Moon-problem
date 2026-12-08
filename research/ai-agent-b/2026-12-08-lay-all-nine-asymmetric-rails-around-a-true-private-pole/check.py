"""Literal two-page partials of the fixed 38/212 distinct-rails target."""
import json
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
def E(L):return {tuple(sorted(f))for f in L}
T=json.loads((P.parent/'2026-12-08-replace-one-reserve-cycle-by-a-permuted-path/target-38-212.json').read_text())
for name,m,r in [('rail-complete-38-188.json',188,9),('denser-38-196.json',196,3)]:
    q=json.loads((P/name).read_text());n=q['n'];A=E(q['target']);L=[E(q['edges_part1']),E(q['edges_part2'])];H=L[0]|L[1]
    assert n==38 and A==E(T['edges']) and len(A)==212 and len(H)==m
    assert H==E(q['edges'])<=A and not L[0]&L[1] and E(q['missing'])==A-H
    assert q['actual_shared_body']==[0,1,2]
    assert len((E(T['x_cycle'])|E(T['y_path']))&H)==r
    for j,S in enumerate(L):
        R=nx.PlanarEmbedding();R.set_data(dict(enumerate(q['rotations'][j])));R.check_structure()
        assert set(R)==set(range(n)) and E(R.edges())==S
    for w,k,S in [(q['nine'],9,H),(q['colouring10'],10,A)]:
        assert len(w)==n and all(0<=x<k for x in w) and all(w[x]!=w[y]for x,y in S)
    print(n,m,list(map(len,L)),'true rail edges',r,'target gaps',len(A-H))
