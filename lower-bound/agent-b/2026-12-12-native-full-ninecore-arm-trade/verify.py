#!/usr/bin/env python3
from itertools import combinations
from collections import Counter
from pathlib import Path
import json
from rotation_replay import edge,verify_pages

def E(d):
    A={edge(*e)for e in d['edges']}
    assert len(A)==len(d['edges'])
    return A

def clique(S):
    return {edge(a,b)for a,b in combinations(S,2)}

def word(w,A,n):
    assert len(w)==n and set(w)==set(range(9))
    assert all(w[u]!=w[v]for u,v in A)

def planar(d):
    P=verify_pages(d)
    A=E(d)
    assert P[0]|P[1]==A
    word(d['word9'],A,d['n'])
    return A,P

def core(A,n):
    V=set(range(n))
    while V:
        deg=Counter(v for f in A if set(f)<=V for v in f)
        Q={v for v in V if deg[v]>=9}
        if Q==V:return len(V)
        V=Q
    return 0

data=json.loads(Path(__file__).with_name('graphs.json').read_text())
D=data['activated'];X=data['trim']
A0,_=planar(D)
assert D['n']==59 and len(A0)==332 and core(A0,59)==0
assert sorted(v for v in range(59) if sum(v in f for f in A0)<9)==[52]
A,P=planar(X)
n=X['n'];assert n==53 and len(A)==296 and core(A,n)==0
M={x:i for i,x in enumerate(X['old_relabelling'])}
assert set(range(59))-set(M)==set(X['deleted_old_labels'])==set(range(47,53))
assert {edge(M[u],M[v])for u,v in A0 if u in M and v in M}=={edge(*e)for e in X['old_edges']}
assert A=={edge(*e)for e in X['old_edges']}|{edge(*e)for e in X['addition_order']}
for d in data['finished']:
    F,Q=planar(d)
    f=tuple(d['trade']);g=tuple(d['added'])
    assert d['n']==53 and len(F)==296 and tuple(map(len,Q))==(150,146)
    assert f in A and g not in A and F==(A-{f})|{g}
    assert g in F and min(Counter(v for f in F for v in f).values())==9 and core(F,n)==n
    assert all(any(v in e for e in F)for v in range(n))
    w=d['word9_blank']
    word(w,F-{g},n)
    assert w[g[0]]==w[g[1]]
    # The untouched first arm, labels 0..14, contains K2 joined to the K7 Hajós splice.
    body=clique(range(2,9))-{(7,8)}
    body|=clique([8,*range(9,15)])-{(8,9)}
    body.add((7,9))
    mandatory=body|{(0,1)}|{(u,v)for u in (0,1)for v in range(2,15)}
    assert mandatory<=F and len(mandatory)==68
    print(f'53/296 with full 53-vertex nine-core and exact nine colours; trade {f} to held {g}')
