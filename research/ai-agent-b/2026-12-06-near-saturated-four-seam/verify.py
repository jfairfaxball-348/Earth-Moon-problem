#!/usr/bin/env python3
"""Check literal four-cut rejection cases independently."""
import json,itertools as it,collections
from pathlib import Path
import networkx as nx
def main():
 x=json.loads(Path(__file__).with_name('cases.json').read_text());assert len(x)==24
 count=collections.Counter()
 for d in x:
    n=d['n'];W=[tuple(e) for e in d['edges']];E=set(W);S=set(d['seam'])
    assert n==23 and len(S)==4 and len(W)==len(E)==6*n-13 and all(0<=u<v<n for u,v in E)
    G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(E)
    Z=set(G)-S;parts=list(nx.connected_components(G.subgraph(Z)));assert len(parts)>=2
    F={e for e in E if set(e)<=S};assert len(F)<=4
    good=False
    if len(F)==4 and len(parts)==2:
       for A in it.combinations(sorted(S),3):
          K=set(it.combinations(A,2))
          if K<=F:
             [(u,v)]=F-K
             good|=all(bool(C&set(G[u])&set(G[v])) for C in parts)
    assert not good
    count[d['ledger']]+=1
 print('verified',len(x),'labelled seam exclusions:',dict(count))
if __name__=='__main__':main()
