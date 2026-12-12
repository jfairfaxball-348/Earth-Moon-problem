"""Native degree-nine observer triangles, pendant bridge and two-triangle bridge."""
import json
from pathlib import Path
from itertools import combinations,product
from rotation_replay import verify_pages,edge
D=json.loads(Path(__file__).with_name('graphs.json').read_text())
K=lambda V:set(combinations(sorted(V),2))
def join(U,V):return {edge(u,v)for u,v in product(U,V)}
def cycle(a):return {edge(u,v)for u,v in zip(a,a[1:]+a[:1],strict=True)}
A=list(range(5));B=list(range(5,10));H=K(A)|join(A,B)|cycle(B);n=10
# Original rank-eight body; the proper word can't use seven throughout
# an edge replacement, since opposite ends are then equal and their hue
# is forbidden on the inserted rank-seven patch.
for d in D['core']['steps']:
    a,b=e=tuple(d['cut']);U=set(d['new']);A=d['clique'];B=d['rim']
    assert e in H and U==set(range(n,n+len(U))) and U==set(A+B) and not set(A)&set(B)
    if B:
        assert len(A)==4 and len(B)==5
        Q=K(A)|join(A,B)|cycle(B)
    else:
        assert len(A)==7
        Q=K(A)
    assert Q==set(map(tuple,d['edges']))
    T=set(map(tuple,d['spokes']))
    assert len(T)==len(U) and all(sum(edge(u,v)in T for v in (a,b))==1 for u in U)
    H=(H-{e})|Q|T;n+=len(U)
assert n==54
H|={(u,n)for u in range(n)};n+=1
assert n==55 and H==set(map(tuple,D['core']['edges']))
def proper(w,F,m):
    assert len(w)==m and all(0<=c<9 for c in w)
    assert all(w[u]!=w[v]for u,v in F)
def core(F,m):
    A=[set()for _ in range(m)]
    for u,v in F:A[u].add(v);A[v].add(u)
    R=set(range(m))
    while True:
        T={u for u in R if len(A[u]&R)<9}
        if not T:return R
        R-=T
def verify(d):
    P=verify_pages(d);F=P[0]|P[1];m=d['n'];e=tuple(d['held'])
    assert e in F
    if 'held_page'in d:assert e in P[d['held_page']]
    assert F&K(range(n))==H
    proper(d['word9'],F,m);proper(d['before'],F-{e},m);assert d['before'][e[0]]==d['before'][e[1]]
    assert all(sum(v in e for e in F)==9 for v in range(n,m))
    return F,e
def lists(F,S,w):
    return {u:set(range(9))-{w[v]for v in range(n)if edge(u,v)in F}for u in S}
for q in D['chains']:
    w=q['oldword'];proper(w,H,n);T=q['triangle'];Br=q['bridge'];D2=q['barbell']
    F,_=verify(T);G,e=verify(Br);J,f=verify(D2);assert e==f and Br['held_page']==D2['held_page']
    assert (T['n'],Br['n'],D2['n'])==(58,59,61) and (len(F),len(G),len(J))==(292,300,315)
    S=set(range(55,58));r=Br['cut'];z=58
    assert F&K(S)==K(S) and e==edge(r,z)
    assert lists(F,S,w)=={u:set(T['list'])for u in S}
    g=tuple(Br['deleted']);assert g in F and g[0]<n and g[1]==r
    assert {x for x in G if x[1]<59 and z not in x}==F-{g}
    Y=set(T['list']);c=w[g[0]];assert c not in Y
    L=lists(G,S|{z},w)
    assert L[r]==Y|{c} and L[z]=={c} and all(L[u]==Y for u in S-{r})
    # The two degree-two vertices exhaust Y; the first root is c.
    # The same c is forced by the singleton or by the second triangle.
    C=set(range(58,61));P=set(D2['second_names'])
    J0={x for x in J if x[1]<59}
    deleted=set(map(tuple,D2['removed']))
    assert J0==G-deleted and len(deleted)==2 and all(x[1]==z and x[0]<n for x in deleted)
    assert J&K(S|C)==K(S)|K(C)|{e}
    L1=lists(J,S|C,w)
    assert L1[r]==Y|{c} and all(L1[u]==Y for u in S-{r})
    assert L1[z]==P|{c} and all(L1[u]==P for u in C-{z}) and c not in P
    assert not core(F,58) and not core(G,59) and not core(J,61)
    print('58/292 triangle, 59/300 pendant bridge, 61/315 two triangles; checked equal-end words, exact nine, and empty nine-core')
