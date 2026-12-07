"""Replay a genuinely biplanar, clique-four, six-chromatic right palette."""
import base64,gzip,itertools as it,json,runpy
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
h=runpy.run_path(str(P.parent/'2026-12-07-give-the-real-tetrahedron-a-roomier-private-donor'/'check.py'))
u,donor,e,es,join,cl=map(h.get,('u','donor','e','es','join','cl'))
obj=json.loads(gzip.decompress(base64.b64decode((P/'K5-free-native-palette.json.gz.b64').read_text())))
s=obj['right'];C=es(e(v,(v+1)%5)for v in range(5))
M=C|{e(a,5+b)for g in C for a,b in (g,g[::-1])}|{e(v,10) for v in range(5,10)}
assert C==es(s['source_pentagon']) and M==es(s['mycielski']) and len(M)==20
R=M|{(11,12)}|{e(v,w)for v,w in it.product(range(11),(11,12))}
assert s['n']==13 and R==es(s['edges']) and len(R)==43
assert max(map(len,nx.find_cliques(nx.Graph(R))))==4
# If M has three colours, replace every original pentagon entry using
# the apex hue by its own clone's hue. Clone edges ensure the new word
# is proper, and the apex misses all clone hues. This would 2-colour C5.
# Therefore M contributes four, and its joined K2 contributes two.
u['colour'](13,R,s['colouring6'],6)
for d in s['drawings']:
    W=list(map(es,d));assert set.union(*W)==R
    u['sheets'](13,*W)
print('native exact-six right palette',s['n'],len(R),len(s['drawings']))
for z,pairs in obj.get('targets',[]):
    q=z['target'];E=es(q['edges']);A=set(q['right']);ps=q['probes']
    assert A==set(range(13)) and {f for f in E if set(f)<=A}==R and len(ps)==4 and cl(ps)<=E
    for p,S,L,b,pair in zip(ps,q['reserves'],q['maps'],q['donors'],pairs,strict=True):
        n=b['n'];F=es(b['edges']);H={f for f in F if max(f)<n-1}
        if pair is None:assert n==12;join(H,range(11),6)
        else:assert n==22 and F==donor(*pair)[0]
        assert len(set(L))==len(L)==n and L[-1]==p and set(S)=={L[v]for v in b['omit']}
        assert F==H|{e(u0,n-1)for u0 in set(range(n-1))-set(b['omit'])}
        assert {e(L[a],L[b])for a,b in F}<=E
        assert all(e(p,a)in E or all(e(a,b)in E for b in S)for a in A)
    Z=R|cl(ps)|{e(a,b)for a,b in it.product(A,ps)}
    assert max(map(len,nx.find_cliques(nx.Graph(Z))))==8
    u['colour'](q['n'],E,q['colouring10'],10)
    J,W,_=u['draw'](z,E)
    assert all(J.count(p)==1 for p in ps)
    print('rank-six K5-free palette plus four real probes',q['n'],len(E),len(J),list(map(len,W)))
