"""Check labelled plane layers and exact rank of the Ore donors."""
from pathlib import Path
from itertools import combinations,product
import json
from rotation_replay import verify_pages,edge
K=lambda V:set(combinations(sorted(V),2))
def check(d):
    n=d['n'];k=d['k'];q=d['split'];P=verify_pages(d);F=P[0]|P[1];U=set(range(2*k-1));A=set(d['anchor'])
    assert A==set(range(len(U),n)) and len(A)+k==9
    X=set(range(k));S=set(range(k,k+q));T=set(range(k+q,2*k-1))
    assert S and T and [sorted(S),sorted(T)]==d['arms']
    H=(K(X)-{(0,1)})|K(S|T)|{(0,u)for u in S}|{(1,v)for v in T}
    assert H==set(map(tuple,d['body_edges']))
    assert F==H|K(A)|{edge(u,v)for u,v in product(A,U)}
    # A (k-1)-word on the edge-side would force 0=1. The private
    # (k-1)-clique would then exclude that common hue at every site.
    # Thus the Ore body needs k; each universal named site adds one.
    w=d['word9'];assert len(w)==n and all(0<=z<9 for z in w) and all(w[u]!=w[v]for u,v in F)
    if d['profile']=='separate-opposite':
        assert {(0,u)for u in S}<=P[0] and {(1,v)for v in T}<=P[1]
    for r in d['ports']:
        e=tuple(r['edge']);h=r['ghost_page'];assert e in P[h^1] and A&set(e)
        verify_pages(dict(n=n,pages=[[],P[h]|{e}],rot=[[[]for _ in range(n)],r['rot']]))
    print('native exact-nine Ore cone',n,len(F),d['profile'],'apex apertures',len(d['ports']))
for d in json.loads(Path(__file__).with_name('graphs.json').read_text()):check(d)
