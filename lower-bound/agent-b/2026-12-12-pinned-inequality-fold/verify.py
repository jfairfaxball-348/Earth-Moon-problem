"""Verify a rank-nine native inequality whose ports separate after the three real pins are removed on one layer."""
import json
from pathlib import Path
from itertools import combinations,product
from rotation_replay import edge,verify_pages
def K(U):return set(combinations(sorted(U),2))
def J(U,V):return {edge(u,v)for u,v in product(U,V)}
def valid(w,F,n):
    assert len(w)==n and set(w)<=set(range(9)) and all(w[u]!=w[v]for u,v in F)
def reach(G,V,a):
    R={a}
    while True:
        Q=R|{u for u in V if any(u!=v and edge(u,v)in G for v in R)}
        if Q==R:return R
        R=Q
for d in json.loads(Path(__file__).with_name('certificate.json').read_text()):
    P=verify_pages(d);F=P[0]|P[1];assert d['n']==13 and [len(Q)for Q in P]==[32,32]
    T={int(u):v for u,v in d['map'].items()}
    A={T[u]for u in [0,1,2]};p,q=[T[u]for u in [3,6]]
    U={T[u]for u in [7,8,9]};R=[T[u]for u in range(10,15)];Z=U|set(R)
    C={edge(a,b)for a,b in zip(R,R[1:]+R[:1])}
    S={T[u]for u in d['orig']}
    # Anchors and three old hubs form K6 joined to the actual pentagon.
    D=K(A|U)|J(A|U,set(R))|C
    assert F==D|J(A,{p,q})|J({p},Z-S)|J({q},S)
    assert S&U and U-S
    # Equality of the ports would forbid that hue across the entire
    # rank-nine body. Both ports see all three common anchor hues.
    valid(d['word9'],F,13);assert d['word9'][p]!=d['word9'][q]
    ev=tuple(d['held']);assert ev in C
    valid(d['before'],F-{ev},13);assert d['before'][p]==d['before'][q]
    assert d['before'][ev[0]]==d['before'][ev[1]]
    V=set(range(13))-A
    B={i:sorted(reach({e for e in Q if set(e)<=V},V,p))for i,Q in enumerate(P)}
    assert B[0]==d['component0'] and q not in B[0]
    print('13/64 rank-nine inequality; real held rim edge; pinned separator on page 0')
