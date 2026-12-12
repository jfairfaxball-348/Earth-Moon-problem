"""One rank-nine body, two readouts, and their actual comparison edge."""
from itertools import combinations,product
from pathlib import Path
import json
from rotation_replay import edge,verify_pages
D=Path(__file__).parent
PINS={0,1,2};H=[0,1,2,5,6,7];R=[8,9,10,11,12];T=[3,4,13];V=set(range(14))
K=lambda U:set(combinations(sorted(U),2))
body=K(H)|{edge(u,v)for u,v in product(H,R)}|{edge(u,v)for u,v in zip(R,R[1:]+R[:1])}
def proper(w,F):
    assert len(w)==14 and set(w)<=set(range(9))and all(w[u]!=w[v]for u,v in F)
def component(v,Q,U):
    Z={v}
    while True:
        R=Z|{u for u in U-Z if any(edge(u,w)in Q for w in Z)}
        if R==Z:return Z
        Z=R
def project(F):
    S={}
    for rim in product(range(6,9),repeat=5):
        w=dict(zip(H,range(6)))|dict(zip(R,rim))
        if any(w[u]==w[v]for u,v in body):continue
        sites=[set(range(9))-{w[v]for v in w if edge(u,v)in F}for u in T]
        for seq in product(*sites):
            z=w|dict(zip(T,seq))
            if any(z[u]==z[v]for u,v in F):continue
            S.setdefault((int(z[4]==z[1]),int(z[13]==z[2])),[z[u]for u in sorted(V)])
    return S
A=json.loads((D/'certificate.json').read_text())
for a in A:
    P=verify_pages(a);F=P[0]|P[1];assert a['n']==14 and len(F)==69
    U=set(H)|set(R);assert F&K(U)==body
    for u in U:
        assert (edge(u,4)in F or edge(u,3)in F) and (edge(u,4)in F or edge(u,13)in F)
    for Q in P:
        Q0={e for e in Q if not(set(e)&PINS)}
        assert {3,13}.isdisjoint(component(4,Q0,V-PINS))
    assert (3,13)in F and all(edge(0,u)in F for u in T)
    # The two virtual inequalities and the real readout comparison
    # give three distinct actual port hues. A common real neighbour
    # rules out anchor hue 0 at all three.
    proper(a['word9'],F);assert len({a['word9'][u]for u in T+[0]})==4
    proper(a['before'],F-{(3,13)});assert a['before'][3]==a['before'][13]
    assert set(project(F))=={(0,0),(0,1),(1,0),(1,1)}
    print('14/69: actual closing comparison and both quiet sides; exact four residual pin-match modes')
