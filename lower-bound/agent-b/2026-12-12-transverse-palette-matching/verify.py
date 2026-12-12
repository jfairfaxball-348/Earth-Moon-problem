from itertools import combinations,product
import json
from pathlib import Path
from rotation_replay import verify_pages,edge
A=json.loads(Path(__file__).with_name('graphs.json').read_text())
assert {sum(map(len,d['pages']))for d in A}=={118,119}
for d in A:
    P=verify_pages(d);F=P[0]|P[1]
    a,b,x=10,11,d['x'];S={a,b,x};U=set(range(10))-{x};V=set(range(12,22))
    assert S|U|V==set(range(d['n'])) and not(S&U or S&V or U&V)
    w=d['word9'];assert len(w)==22 and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in F)
    z={tuple(e)for e in d['cut']};G={tuple(e)for e in d['old_edges']}
    J={tuple(e)for e,h in d['added']};assert len(G)==120 and F==(G-z)|J and z<=G
    assert all(tuple(e)in P[h]for e,h in d['added'])
    assert z<={edge(u,v)for u,v in combinations(U,2)}
    assert J<={edge(u,v)for u,v in product(U,V)}
    assert all(edge(u,v)in F for u,v in product(U,S))
    assert len({w[u]for u in S})==3
    # The untouched donor on V is K5+C5, with a universal b.
    K=set(range(12,17));C=set(range(17,22))
    H=set(combinations(sorted(K),2))|{edge(u,v)for u,v in product(K,C)}|{edge(i,17+(i-16)%5)for i in C}
    assert H=={e for e in F if set(e)<=V} and all(edge(b,u)in F for u in V)
    print(f'{len(F)} edges: native exact nine, true cross contacts, and no fixed hue on the sending private side')
