"""Verify rank nine, literal planar layers, and fixed old colours that no longer extend."""
from pathlib import Path
import json
from itertools import combinations,product
from rotation_replay import verify_pages,edge
D=json.loads(Path(__file__).with_name('graphs.json').read_text())
K=lambda V:set(combinations(sorted(V),2))
def join(U,V):return {edge(u,v)for u,v in product(U,V)}
def cycle(a):return {edge(u,v)for u,v in zip(a,a[1:]+a[:1],strict=True)}
C=list(range(5));R=list(range(5,10));F=K(C)|cycle(R)|join(C,R);n=10
# Rank-eight induction: removing an old edge forces equal ends in every
# hypothetical seven-colouring. One contact from each new site to an
# old end then removes that common hue from the whole rank-seven patch.
for s in D['core']['steps']:
    a,b=tuple(s['cut']);U=set(s['new']);C=s['clique'];R=s['rim']
    assert (a,b)in F and U==set(range(n,n+len(U))) and U==set(C+R) and not set(C)&set(R)
    if R:
        assert len(C)==4 and len(R)==5;Q=K(C)|cycle(R)|join(C,R)
    else:
        assert len(C)==7;Q=K(C)
    assert Q==set(map(tuple,s['edges']))
    T=set(map(tuple,s['spokes']))
    assert len(T)==len(U) and all(sum(edge(u,v)in T for v in(a,b))==1 for u in U)
    F=(F-{(a,b)})|Q|T;n+=len(U)
assert n==54
F|={(u,n)for u in range(n)};n+=1
assert n==55 and F==set(map(tuple,D['core']['edges']))
def word(W,G,k):
    assert len(W)==k and all(0<=c<9 for c in W)
    assert all(W[u]!=W[v]for u,v in G)
def ext(G,N,w):
    L=[set(range(9))for _ in range(N-n)];A=[set()for _ in L]
    for u,v in G:
        if v<n:continue
        if u<n:L[v-n].discard(w[u])
        else:A[u-n].add(v-n);A[v-n].add(u-n)
    def look(T,Z):
        if not T:return True
        v=min(T,key=lambda u:len(Z[u]))
        return any(look(T-{v},[Q-{c}if j in A[v]else Q for j,Q in enumerate(Z)])for c in Z[v])
    return look(set(range(len(L))),L)
def verify(d):
    P=verify_pages(d);G=P[0]|P[1];N=d['n'];e=tuple(d['held']);j=d['held_page']
    assert e==(55,56) and e in P[j]
    assert {e for e in G if e[1]<n}==F
    word(d['word9'],G,N);word(d['before'],G-{e},N)
    assert d['before'][55]==d['before'][56]
    return G,j
W=D['prior']
assert len({tuple(w)for w in W})==len(W)==8
for w in W:
    word(w,F,n)
    names={}
    assert list(w)==[names.setdefault(c,len(names))for c in w]
for d in D['charts']:
    t,j=verify(d['triangle']);G,k=verify(d)
    assert j==k and K(range(55,58))<=t
    T=t.copy();N=d['triangle']['n']
    for v,S in enumerate(d['step'],N):
        assert len(S)==len(set(S)) and all(0<=u<v for u in S)
        T|={(u,v)for u in S}
    assert N+len(d['step'])==d['n'] and T==G
    blocked=sum(not ext(G,d['n'],w)for w in W)
    assert d['blocked']==blocked==7
    print('native',d['n'],len(G),'same actual closing edge and 7/8 prior fixed colour partitions no longer extend; a proper 9-word remains')
for d in D['paired']:
    G,k=verify(d);H,j=verify(d['parent']);N=d['parent']['n']
    assert j==k and N==61 and d['n']==63 and {e for e in G if e[1]<N}==H
    x,y=tuple(d['pair']);assert (x,y)==(61,62) and (x,y)in G
    w=d['parent']['word9']
    R=[{u for u in range(N)if edge(u,v)in G}for v in (x,y)]
    assert all(len(S)==8 for S in R)
    L=[set(range(9))-{w[u]for u in S}for S in R]
    assert L[0]==L[1] and len(L[0])==1
    print(f'{len(G)} edges: a real adjacent observer pair closes an older whole-word branch; the project remains at nine')
