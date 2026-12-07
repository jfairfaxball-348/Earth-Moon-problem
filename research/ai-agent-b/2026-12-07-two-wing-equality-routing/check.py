import itertools as it
import json
from pathlib import Path

import networkx as nx

root=Path(__file__).resolve().parent.parent

def clique(V):
    return set(it.combinations(sorted(V),2))

def check(E,m):
    p,q=sorted((m[15],m[16]));assert (p,q) not in E
    A={m[u]for u in [*range(1,8),15,16]}
    B={m[u]for u in [*range(8,15),15,16]}
    assert len(A)==len(B)==9 and len(A&B) in (2,3)
    assert clique(A)-{(p,q)}<=E and clique(B)-{(p,q)}<=E
    return sorted((A&B)-{p,q})

def main():
    parent=json.loads((root/'2026-12-07-split-equal-regulator-anchors/control-31.json').read_text())['target']
    fold=json.loads((root/'2026-12-07-split-equal-regulator-anchors/control-30.json').read_text())['target']
    checks=[
        (parent,parent['equality_source_map'],[]),
        (fold,[fold['parent_map'][u]for u in parent['equality_source_map']],[8]),
    ]
    alt=json.loads((root/'2026-12-07-lean-equal-window-drawings/alternate-31.json').read_text())['target']
    checks.append((alt,alt['equality_source_map'],[]))
    q27=json.loads((root/'2026-12-07-one-anchor-opposite-palettes/control.json').read_text())['target']
    checks.append((q27,q27['parent_map'][:17],[]))
    for q,m,A in checks:
        E=set(map(tuple,q['edges']))
        assert check(E,m)==A
        print(q['n'],len(E),'exact image; two wings share',A)
    for h in (3,6,7,8):
        nn=h+7;U=set(range(2*h-1,nn))
        h2=2*h-1
        H=clique(range(h))-{(0,1)}|clique(range(h,h2))|{(0,h)}|{(1,u)for u in range(h+1,h2)}
        H|=clique(U)|set(it.product(range(h2),sorted(U)))
        G=nx.Graph(sorted(H));W=[set(A)for A in nx.find_cliques(G)if len(A)==7]
        assert min(len(A&B)for A,B in it.combinations(W,2))==8-h
        print('Ore order',h,'least shared wing anchors',8-h)

if __name__=='__main__':main()
