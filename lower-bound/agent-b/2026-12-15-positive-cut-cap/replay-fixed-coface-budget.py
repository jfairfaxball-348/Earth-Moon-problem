"""Literal dormant words for all native augmentations after at most one old deletion."""
from itertools import combinations
from pathlib import Path
import json
import networkx as nx
ROOT=Path(__file__).resolve().parent
def load(f):
    return json.loads((ROOT/f).read_text())
def check_word(n,P,w,ports,which=(0,1)):
    assert len(w)==n and all(type(c)==int and 0<=c<9 for c in w)
    assert all(w[u]!=w[v]for p in P for u,v in p)
    a,b,c,d,p,q,r=ports
    assert all(w[u]!=w[v]for u,v in [(a,b),(c,d),(p,q),(p,r)])
    pairs=[(u,v)for u,v in combinations(range(n),2)if w[u]==w[v]]
    for j in which:
        G=nx.Graph(sorted(P[j]));G.add_nodes_from(range(n))
        assert nx.check_planarity(G)[0]
        for u,v in pairs:
            assert not G.has_edge(u,v)
            G.add_edge(u,v)
            assert not nx.check_planarity(G)[0],(j,u,v)
            G.remove_edge(u,v)
    return len(pairs)
def proved(source):
    d,item=load(source),load('fixed-coface-words.json')[source]
    n=d['n'];P=[set(map(tuple,p))for p in d['pages']];ports=d['ports'];w=item['word9']
    assert not P[0]&P[1] and P[0]|P[1]==set(map(tuple,d['edges']))
    base=check_word(n,P,w,ports)
    exc={(tuple(f),j):w0 for f,j,w0 in item['exceptions']}
    assert len(exc)==len(item['exceptions'])
    assert all(f in P[j]for f,j in exc)
    for j in (0,1):
        for f in P[j]:
            Q=[p-{f}for p in P]
            if (f,j)in exc:check_word(n,Q,exc[f,j],ports)
            else:check_word(n,Q,w,ports,(j,))
    return base,sum(map(len,P)),len(exc)
if __name__=='__main__':
    for source in load('fixed-coface-words.json'):
        print(source,proved(source),'blocked same-hue pairs before edits; checked old deletions; replacement words')
