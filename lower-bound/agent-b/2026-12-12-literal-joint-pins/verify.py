"""Replay both planar layers and the local proof after real old label identifications."""
from pathlib import Path
from itertools import combinations
import json
from rotation_replay import verify_pages,edge
A=json.loads(Path(__file__).with_name('certificate.json').read_text());D=A['source'];F0={tuple(e)for Q in D['pages']for e in Q}
def proper(w,F,k,n):
    assert len(w)==n and all(0<=c<k for c in w) and all(w[u]!=w[v]for u,v in F)
def match(L):
    if not L:return True
    C=min(L,key=len);R=L.copy();R.remove(C)
    return any(match([Q-{c}for Q in R])for c in C)
def non8(d):
    n=d['n'];F={tuple(e)for e in d['edges']};K=sorted(d['clique'])
    assert len(K)==8 and set(combinations(K,2))<=F
    N=[set()for _ in range(n)]
    for u,v in F:N[u].add(v);N[v].add(u)
    T=set(range(n))-set(K);C=[set(range(8))for u in range(n)]
    for i,u in enumerate(K):
        for v in N[u]&T:C[v].discard(i)
    def go():
        if not T:return True
        u=min(T,key=lambda v:(len(C[v]),-len(N[v]),v));T.remove(u)
        for c in C[u]:
            L=[v for v in T&N[u]if c in C[v]]
            for v in L:C[v].remove(c)
            if go():return True
            for v in L:C[v].add(c)
        T.add(u);return False
    assert not go()
    return F
Z0=non8(A['rank_donor']);old_pins={u:c for u,c in D['pin_template']};old_receiver={q for q in F0 if q[1]>=107}
for d in A['stages']:
    n=d['n'];M={int(u):v for u,v in d['reps'].items()};assert set(M)==set(range(120))
    assert set(M.values())==set(range(n))
    P=verify_pages(d);F=P[0]|P[1];ev=tuple(d['held'])
    mapped=lambda E:{edge(M[u],M[v])for u,v in E}
    assert mapped(Z0)<=F and mapped(old_receiver)<=F
    assert ev==edge(*(M[u]for u in D['held'])) and ev in P[d['held_page']]
    proper(d['word9'],F,9,n);proper(d['before'],F-{ev},9,n)
    assert d['before'][ev[0]]==d['before'][ev[1]]
    pins={(M[u],c)for u,c in old_pins.items()};assert pins==set(map(tuple,d['pin_template']))
    assert len(pins)==len(old_pins)-(120-n)
    assert len({u for u,c in pins})==len(pins)
    g=[(u,v)for (u,c),(v,d)in combinations(sorted(old_pins.items()),2)if M[u]==M[v]]
    assert all(old_pins[u]==old_pins[v]for u,v in g)
    # Retained contacts suffice. Extra edges can only shrink the lists.
    J=mapped(old_receiver);w=dict(pins);A0={M[u]for u in range(107,114)};B0={M[u]for u in range(114,120)}
    s=M[108];Q=lambda v:set(range(9))-{w[u]for u in w if edge(u,v)in J}
    L0=[];L1=[]
    for c in sorted(Q(s)):
        if match([Q(v)-{c}for v in A0-{s}]):L0.append(c)
        if match([Q(v)-({c}if edge(s,v)in J else set())for v in B0]):L1.append(c)
    assert L0==[1] and L1==[6]
    print('native quotient',n,len(F),'minimum degree',min(sum(u in q for q in F)for u in range(n)),
          'literal equalities',120-n,'remaining pins',len(pins),'shared palettes',L0,L1)

d=A['released'];M={int(u):v for u,v in d['reps'].items()};n=d['n'];P=verify_pages(d);F=P[0]|P[1];ev=tuple(d['held'])
assert n==116 and len(F)==627 and ev in P[d['held_page']]
proper(d['word9'],F,9,n);proper(d['before'],F-{ev},9,n)
assert d['before'][ev[0]]==d['before'][ev[1]]
old_pins0={(M[u],c)for u,c in old_pins.items()}
R0={edge(M[u],M[v])for u,v in old_receiver}
added={tuple(q)for q in d['new_real_contacts']}
assert R0|added<=F and {edge(M[u],M[v])for u,v in Z0}<=F
w0=dict(d['pin_template']);r=d['released_pin'];assert len(w0)==11 and set(w0.items())=={(u,c)for u,c in old_pins0 if u!=r}
s=M[108];A0={M[u]for u in range(107,114)};B0={M[u]for u in range(114,120)}
J=R0|added
def palette(w):
    Q=lambda u:set(range(9))-{w[v]for v in w if edge(u,v)in J}
    L0=[];L1=[]
    for c in sorted(Q(s)):
        if match([Q(v)-{c}for v in A0-{s}]):L0.append(c)
        if match([Q(v)-({c}if edge(s,v)in J else set())for v in B0]):L1.append(c)
    return set(L0),set(L1)
for c in range(9):
    w=w0|{r:c};L0,L1=palette(w);assert not L0&L1
a0,a1=palette(dict(old_pins0));assert a0 and a1
print('native 116/627: one new real contact makes a previously pinned label free in all nine cases; 11 pins remain')

d=A['released2'];M={int(u):v for u,v in d['reps'].items()};n=d['n'];P=verify_pages(d);F=P[0]|P[1];ev=tuple(d['held'])
assert n==116 and len(F)==627 and ev in P[d['held_page']]
proper(d['word9'],F,9,n);proper(d['before'],F-{ev},9,n)
assert d['before'][ev[0]]==d['before'][ev[1]]
assert {edge(M[u],M[v])for u,v in Z0}<=F
w0=dict(d['pin_template']);r1=d['released_pin'];r2=d['released_pin2']
old_pins0={(M[u],c)for u,c in old_pins.items()}
assert len(w0)==10 and set(w0.items())=={(u,c)for u,c in old_pins0 if u not in (r1,r2)}
s=M[108];A0={M[u]for u in range(107,114)};B0={M[u]for u in range(114,120)}
J={tuple(e)for e in d['proof_edges']}
assert J<=F and set(combinations(sorted(A0),2))|set(combinations(sorted(B0),2))<=J
for c in range(9):
    for b in range(9):
        L0,L1=palette(w0|{r1:c,r2:b});assert not L0&L1
a0,a1=palette(dict(old_pins0));assert a0 and a1
print('native 116/627 reroute: 10 pins, both released labels free in every one of 81 colour assignments')
