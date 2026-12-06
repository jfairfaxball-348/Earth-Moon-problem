#!/usr/bin/env python3
"""Check a labelled literal K7 inside each colour-obstructing support."""
import argparse,json
from itertools import combinations
from pathlib import Path
import networkx as nx

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--atlas',type=Path,required=True);a=p.parse_args()
    expected=[6100,6156,190,190,5474,2860,2860,6156,5474,5474]
    total=0
    for r,N in enumerate(expected):
        f=a.atlas/f'root-{r:02}.json';d=json.loads(f.read_text())
        n=d['n'];E={tuple(e) for e in d['old_edges']};S=d['unavoidable']
        assert n==21 and len(E)==99 and len(S)==len(set(S))==N
        G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(E)
        C=[]
        for X in nx.find_cliques(G):
            if len(X)<7:continue
            assert all(e in E for e in combinations(sorted(X),2))
            C.append(sum(1<<x for x in X))
        for s in S:
            assert s>>n==0 and 8<=s.bit_count()<=12
            c=next(m for m in C if (s&m).bit_count()>=7)
            seven=sorted(i for i in range(n) if ((s&c)>>i)&1)[:7]
            assert len(seven)==7 and all(e in E for e in combinations(seven,2))
        total+=N
        print(r,N,'verified clique witnesses')
    assert total==40934
    print('total',total)
if __name__=='__main__':main()
