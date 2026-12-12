"""Actual shared hub, two old rank-nine bodies, and a guarded mode veto."""
import json
from pathlib import Path
from itertools import combinations
from rotation_replay import edge,verify_pages

A=json.loads(Path(__file__).with_name('certificate.json').read_text())
def proper(w,F,n):
    assert len(w)==n and min(w)>=0 and max(w)<9 and all(w[u]!=w[v]for u,v in F)
def sulanke(W,F):
    E={q for q in F if set(q)<=W}
    assert len(W)==11 and len(E)==50
    J={u for u in W if sum(u in q for q in E)==10};R=W-J
    assert len(J)==6 and len(R)==5
    assert set(combinations(sorted(J),2))<=E and all(edge(u,v)in E for u in J for v in R)
    assert all(sum(u in q and set(q)<=R for q in E)==2 for u in R)
for d in A:
    n=d['n'];P=verify_pages(d);F=P[0]|P[1];assert n==28 and len(F)==142
    assert min(sum(v in e for e in F)for v in range(n))>=8
    T={int(u):v for u,v in d['map_old'].items()};H={int(u):v for u,v in d['mapping'].items()}
    L=set(range(11));R=set(T.values())
    assert L&R=={H[0]}
    sulanke(L,F);sulanke(R,F)
    assert {tuple(e)for Q in d['first_old']['pages']for e in Q}<=F
    assert {edge(T[u],T[v])for Q in d['second_old']['pages']for u,v in Q}<=F
    a,x,y,c,g,h=[H[j]for j in range(6)]
    assert len({a,x,y,c,g,h})==6 and edge(a,x) in F and edge(a,y) in F
    assert edge(c,a)in F and any(edge(c,u)in F for u in [x,y])and any(edge(c,u)in F for u in [g,h])
    U={H[u]for u in range(6,12)}
    assert set(combinations(sorted(U),2))<=F
    shell=[{u for u in [a,x,y,c,g,h]if edge(u,v)in F}for v in U]
    # Under x=y and g=h, the old four forced forbidden colours are
    # represented at every private vertex by these actual labelled contacts.
    assert all(a in Q and c in Q and Q&{x,y}and Q&{g,h}for Q in shell)
    ev=tuple(d['held']);assert ev in P[d['held_page']] and set(ev)<=U
    w=d['before'];proper(w,F-{ev},n);assert w[ev[0]]==w[ev[1]]
    assert w[x]==w[y]and w[g]==w[h]and len({w[a],w[x],w[g],w[c]})==4
    proper(d['word9'],F,n)
    print('28/142: two native rank-nine lobes share one hub; actual cross-mode veto and real reserve')
