"""Replay both actual feedback boards and all surviving flag states."""
from pathlib import Path
from itertools import combinations,product
import json
from rotation_replay import verify_pages,edge
P=Path(__file__).resolve().parent
read=lambda f:json.loads((P/f).read_text())
K=lambda V:set(combinations(sorted(V),2))
base=read('network.json');F=set.union(*verify_pages(base))
assert (base['n'],len(F))==(68,372)
layout=base['layout'];gates=base['gates']
assert len(gates)==6 and {tuple(sorted(p[:2]))for p in layout}==K(range(4))
B=[]
P0=[set(),set()]
for j,((a,b,f),g) in enumerate(zip(layout,gates,strict=True)):
    old=set(g['body']);U=set(g['anchor']);V=list(g['rim'])
    Q=[set(map(tuple,L))for L in g['pages']];G=Q[0]|Q[1]
    assert len(U)==len(set(V))==5 and U|set(V)==old and not U&set(V)
    # Its join of an actual five-clique and a five-cycle needs eight hues.
    assert K(U)|{edge(x,y)for x,y in product(U,V)}|{edge(V[i],V[(i+1)%5])for i in range(5)}<=G
    assert all(any(edge(x,y)in G for x in r)for y,r in product(old,((0,1),(2,3))))
    assert (0,2)in G and (1,3)in G
    M={0:2*a+f,1:2*a+1-f,2:2*b+f,3:2*b+1-f}|{x:8+10*j+x-4 for x in range(4,14)}
    B.append({M[u]for u in old})
    for h in (0,1):P0[h]|={edge(M[x],M[y])for x,y in Q[h^f]}
assert P0==[set(map(tuple,Q))for Q in base['pages']]
for d in read('graphs.json'):
    G=set.union(*verify_pages(d))
    assert d['n']==68 and len(G)in (375,381) and G==F|set(map(tuple,d['additional']))
    a=d['authority'];cell=a['cell'];p=a['carrier'];u=a['blocked_pair'];v=a['literal_pair']
    assert u in layout[cell][:2] and p//2 in set(layout[cell][:2])-{u}
    assert all(edge(p,w)in G for w in B[cell])
    assert any(edge(p,r)in G for r in (2*u,2*u+1)) and (2*v,2*v+1)in G
    # The old body excludes p's hue everywhere, so the graph already needs
    # nine. If flag u matches, its distinct hue is also absent there,
    # contradicting the actual rank-eight body under nine colours.
    keep={(0,0,0,0)}|{tuple(int(j==i)for j in range(4))for i in range(4)if i not in (u,v)}
    assert {tuple(k)for k,w in d['modes']}==keep
    for z,w in d['modes']:
        assert len(w)==68 and all(0<=c<9 for c in w)and all(w[x]!=w[y]for x,y in G)
        assert tuple(int(w[2*j]==w[2*j+1])for j in range(4))==tuple(z)
    print('native',d['n'],len(G),'two forbidden old singleton modes; exact surviving modes',sorted(keep))
