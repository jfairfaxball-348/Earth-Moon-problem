"""Independently check every conditional state and the strict guard."""
from itertools import combinations,product
from pathlib import Path
import json
from exact import can_colour
from rotation_replay import verify_pages,edge
D=json.loads(Path(__file__).with_name('graphs.json').read_text())
K=lambda V:set(combinations(sorted(V),2))
a,b,p=10,11,12;ab=(a,b);ap=(a,p);bp=(b,p)
H=set(range(10));C=set(range(5));R=list(range(5,10))
body=K(C)|{edge(v,w)for v,w in product(C,R)}|{edge(R[i],R[(i+1)%5])for i in range(5)}
def word(F,w):
    assert len(w)==13 and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in F)
graphs=[]
for d in D['clients']:
    P=verify_pages(d);F=P[0]|P[1];assert d['n']==13 and len(F)==61
    assert ab in F and ap in F and bp not in F and F&K(H)==body
    x,=d['hole_a'];B=d['hole_b'];assert len(set(B))==3 and x not in B and K(B)<=F
    assert F==body|{ab,ap}|{(u,a)for u in H-{x}}|{(u,b)for u in H-set(B)}|{(u,p)for u in B}
    flags=list(map(tuple,d['marks']));assert flags==[(x,a),bp]+[(u,b)for u in sorted(B)]
    modes=set()
    for m,w in d['exact']:
        word(F,w);assert tuple(int(w[u]==w[v])for u,v in flags)==tuple(m);modes.add(tuple(m))
    assert len(modes)==8 and modes=={m for m in product((0,1),repeat=len(flags))if can_colour(13,F,flags,m)}
    # p=b excludes that hue on the entire rank-eight body. Since a
    # differs, a's hue must appear and its only hole is x.
    assert all(not m[1]or m[0]for m in modes) and any(m[1]for m in modes)
    w=d['equal_before'];word(F-{ab},w);assert w[a]==w[b]
    Q=[P[h]|set(map(tuple,d['ghosts'][h]))for h in (0,1)]
    verify_pages(dict(n=13,pages=[Q[0],set()],rot=[d['ghost_rot'][0],[[]for _ in range(13)]]))
    verify_pages(dict(n=13,pages=[set(),Q[1]],rot=[[[]for _ in range(13)],d['ghost_rot'][1]]))
    print('13/61 native client, eight exact modes and the real reserve')
    graphs.append((P,flags))
for d in D['strict']:
    P=verify_pages(d);F=P[0]|P[1];Q,L=graphs[d['source']];e=tuple(d['added'])
    assert e==L[0] and F==Q[0]|Q[1]|{e} and len(F)==62
    word(F,d['word9']);assert d['word9'][b]!=d['word9'][p]
    assert not can_colour(13,F,[bp],[1])
    w=d['pre'];word(F-{ab},w);assert w[a]==w[b]
    print('13/62 native strict client: no nine-word with p=b')
