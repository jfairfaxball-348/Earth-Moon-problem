"""Independently verify the actual crossed-leak graphs and their colour proofs."""
import json
from pathlib import Path
from itertools import combinations,product,permutations
D=Path(__file__).parent
E=lambda a,b:tuple(sorted((a,b)))
K=lambda U:set(combinations(sorted(U),2))
J=lambda U,V:{E(a,b)for a,b in product(U,V)}
A=set(range(13));B=set(range(13,22));r,s,t,w=22,23,24,25;c,d=13,17
def proper(F,z,k):
    assert len(z)==26 and set(z)<=set(range(k))and all(z[u]!=z[v]for u,v in F)
def before(k,h,leak):
    if h>=7:
        g={0:0,1:0,**{u:u-1 for u in range(2,7)},h:6}
        g.update(zip(sorted(set(range(7,13))-{h}),range(1,6)))
    else:
        g={u:u for u in range(7)}
        pts=sorted(set(range(7))-{h})
        word=next(t for t in permutations(pts)if all(c!=(0 if i<k else 1)for i,c in enumerate(t)))
        g.update(zip(range(7,13),word))
    q={g[h]:0};q.update(zip(sorted(set(range(7))-{g[h]}),range(3,9)))
    g={u:q[x]for u,x in g.items()}
    hub=list(range(13,17));rim=list(range(17,22));col=list(range(3,9))
    if leak in hub:
        f={leak:0};f.update(zip([u for u in hub if u!=leak],col[:3]))
        f.update(zip(rim,[col[3],col[4],col[3],col[4],col[5]]))
    else:
        f=dict(zip(hub,col[:4]));f[leak]=0
        f.update(zip([17+(leak-17+i)%5 for i in range(1,5)],[col[4],col[5],col[4],col[5]]))
    ww={**g,**f,r:0,s:1,t:2,w:2}
    return [ww[u]for u in range(26)]
def clique9(F):
    adj={u:{v for v in range(26)if u!=v and E(u,v)in F}for u in range(26)}
    def go(S,k):
        if not k:return True
        while len(S)>=k:
            u=min(S);S=S-{u}
            if go(S&adj[u],k-1):return True
        return False
    return go(set(range(26)),9)
D0=json.loads((D/'targets.json').read_text())
for x in D0:
    assert x['n']==26;k=x['ore'];h=x['cross_site'];assert 1<=k<6 and h in A
    L=K(range(7))-{(0,1)}|K(range(7,13))|{E(0 if a<7+k else 1,a)for a in range(7,13)}
    rim=list(range(17,22));R=K(range(13,17))|J(range(13,17),rim)|{E(a,b)for a,b in zip(rim,rim[1:]+rim[:1])}
    # L needs seven colours: in six colours the ends of the missing
    # edge of K7 agree, ruling out that hue on the whole second K6.
    # R needs seven because its K4 and odd pentagon are joined.
    G=L|R|J(A,[s,t])|J(A-{h},[r])|J(B,[s,w])|J(B-{c,d},[r])|J([c,d],[t,h])|{(22,23),(22,25),(23,24),(23,25)}
    assert set(map(tuple,x['coreA']))==L and set(map(tuple,x['coreB']))==R
    assert set(map(tuple,x['edges']))==G and len(x['edges'])==143 and not clique9(G)
    # A uses every hue other than the distinct s,t. If r != t,
    # r occurs at h. B uses every hue other than distinct s,w;
    # r differs from both and therefore occurs at one of c,d.
    # These are joined to both t and h: either r=t or r=h rules
    # out the required occurrence in B.
    proper(G,x['word10'],10)
    for leak in [c,d]:
        e=E(h,leak);z=before(k,h,leak)
        proper(G-{e},z,9);assert z[h]==z[leak]
print(f'{len(D0)} exact-ten 26/143 targets; both real cross edges are colour-essential; no two-layer certificate asserted')
