#!/usr/bin/env python3
"""Replay the ten labelled applications of the two-terminal cut theorem."""
import json
from pathlib import Path
import networkx as nx

def canon(rows,n):
    E=set()
    for a,b in rows:
        assert 0<=a<b<n and (a,b) not in E
        E.add((a,b))
    return E

def main():
    data=json.loads(Path(__file__).with_name('roots.json').read_text())
    assert len(data)==len(set(x['name'] for x in data))==10
    union=[]
    for d in data:
        n=21; a=d['a']; X,Y=map(set,d['split'])
        assert min(len(X),len(Y))>=2 and not X&Y and X|Y|{a}==set(range(n)) and a not in X|Y
        pages=list(map(lambda es:canon(es,n),d['old_pages']));assert len(pages)==2
        assert not pages[0]&pages[1]
        E=pages[0]|pages[1];assert len(E)==5*n-6
        for L in pages:
            G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(L)
            assert nx.check_planarity(G)[0]
        cross={(b,c) for b,c in E if (b in X and c in Y) or (b in Y and c in X)}
        assert cross==canon(d['cross'],n) and (len(cross)<=2 or len(cross)==3 and set.intersection(*(set(e) for e in cross)))
        G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(E)
        assert not any(nx.is_isomorphic(G,H) for H in union)
        union.append(G)
        print(d['name'],a,sorted(cross),'excluded')
if __name__=='__main__':main()
