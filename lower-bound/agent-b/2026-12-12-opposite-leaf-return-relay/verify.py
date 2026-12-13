"""Replay exact local palette clauses and their genuine edge-sum composition."""
import json
from pathlib import Path
from itertools import combinations,product
from exact import can_colour
from rotation_replay import verify_pages,edge
K=lambda V:set(combinations(sorted(V),2))
D=json.loads(Path(__file__).with_name('graphs.json').read_text())
a,b,p=10,11,12;ab=(a,b);ap=(a,p);bp=(b,p)
B=set(range(10));H=K(range(5))|{edge(i,j)for i,j in product(range(5),range(5,10))}|{edge(i,5+(i-5+1)%5)for i in range(5,10)}
def word(n,F,w):
    assert len(w)==n and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in F)
def verify(z):
    P=verify_pages(z);F=P[0]|P[1];assert z['n']==13 and len(F)==61
    x,=z['hole_a'];T=set(z['hole_b']);assert x not in T
    assert F==H|{ab,ap}|{(u,a)for u in B-{x}}|{(u,b)for u in B-T}|{(u,p)for u in T}
    flags=list(map(tuple,z['marks']));assert flags==[(x,a),bp]+[(u,b)for u in sorted(T)]
    found=set()
    for m,w in z['exact']:
        word(13,F,w);assert tuple(int(w[u]==w[v])for u,v in flags)==tuple(m)
        found.add(tuple(m))
    assert found=={m for m in product((0,1),repeat=len(flags))if can_colour(13,F,flags,m)}
    assert all(not m[1] or m[0]for m in found)
    w=z['equal_before'];word(13,F-{ab},w);assert w[a]==w[b]
    return P,found,x
A=[verify(d)for d in D['senders']];C=[verify(d)for d in D['receivers']]
for d in D['relays']:
    P,A0,x=A[d['source']];Q,B0,y=C[d['receiver']];R=verify_pages(d);F=R[0]|R[1]
    Z={int(u):v for u,v in d['map'].items()};assert Z==({a:b,b:a,p:x}|{u:13+u for u in range(10)})
    assert d['n']==23 and len(F)==120
    # The shared third site is genuinely isolated in the corresponding component.
    assert ab in P[0] and ab in Q[0] and all(p not in e for e in Q[0])
    assert edge(b,x) in P[1] and ap in Q[1] and all(a not in e for e in P[1])
    assert R==[P[h]|{edge(Z[u],Z[v])for u,v in Q[h]}for h in (0,1)]
    assert list(map(tuple,d['marks']))==[bp,(x,a),(b,Z[y])]
    expected={(c[1],c[0],e[0])for c,e in product(A0,B0)if c[0]==e[1]}
    assert expected=={(0,0,0),(0,0,1),(0,1,1),(1,1,1)}
    assert {tuple(k)for k,w in d['modes']}==expected
    for m,w in d['modes']:
        word(23,F,w);assert tuple(int(w[u]==w[v])for u,v in d['marks'])==tuple(m)
    w=d['pre'];word(23,F-{ab},w);assert w[a]==w[b]
    print('native 23/120 relay: four exact modes, both physical edge sums, and true pre-reserve word')
