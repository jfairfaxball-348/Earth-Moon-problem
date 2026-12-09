"""Verify a 33-vertex 8-Ore body and its literal 35-vertex spare-return mount."""
import itertools as I
import json
from pathlib import Path

D=Path(__file__).parent
base=json.loads((D/'../2026-12-09-sparse-spare-return/body-26-105.json').read_text())
old=json.loads((D/'../2026-12-09-sparse-spare-return/native-28-147.json').read_text())
J=json.loads((D/'certificate.json').read_text());G=J['native'];T=J['replay']

def edge(a,b):return tuple(sorted((a,b)))
def clique(s):return {edge(a,b) for a,b in I.combinations(s,2)}
def pages(q):
    p=[set(map(tuple,w))for w in q['pages']]
    assert not p[0]&p[1]
    assert all(len(R)==len(q['rot'][0]) for R in q['rot'])
    for R,Q in zip(q['rot'],p):
        N=len(R); darts={(u,v)for u,L in enumerate(R)for v in L}
        assert len(darts)==sum(map(len,R))
        assert {edge(u,v)for u,v in darts}==Q and all(u!=v and (v,u)in darts for u,v in darts)
        V=set(range(N))
        while V:
            m=min(V);S={m};W=[m]
            for v in W:
                for u in R[v]:
                    if u not in S:S.add(u);W.append(u)
            V-=S
            D0={(u,v)for u,v in darts if u in S}
            e=len(D0)//2;f=int(not D0)
            while D0:
                start=u,v=min(D0)
                while (u,v)in D0:
                    D0.remove((u,v));w=R[v][(R[v].index(u)+1)%len(R[v])];u,v=v,w
                assert (u,v)==start;f+=1
            assert len(S)-e+f==2
    return p

def has_word(V,E,anchor,k):
    assert clique(anchor)<=E
    adj={u:{b if u==a else a for a,b in E if u in (a,b)}for u in V}
    word=dict(zip(anchor,range(len(anchor))))
    def go(U):
        if not U:return True
        F={v:set(range(k))-{word[u]for u in adj[v] if u in word}for v in U}
        v=min(U,key=lambda u:(len(F[u]),-len(adj[u]&U),u))
        for c in F[v]:
            word[v]=c
            if go(U-{v}):return True
            del word[v]
        return False
    return go(set(V)-set(anchor))

def check(word,V,E,k):
    assert all(word[u] is not None and 0<=word[u]<k for u in V)
    assert all(word[a]!=word[b] for a,b in E if a in V and b in V)

P=pages(G);P0=pages(old);B0=set.union(*pages(base))
assert list(map(len,P))==[93,91] and len(B0)==105
A=set(range(26));X=set(range(28,35));V=A|X;edge0=j,k=tuple(G['splitEdge'])
L={u:v for v,u in G['splitLinks']}
assert set(L)==X and set(L.values())=={j,k} and edge0 in B0
C=clique(X);assert C==set(map(tuple,G['coreNew']))
Q=(B0-{edge0})|C|{edge(v,u)for u,v in L.items()}
U=set.union(*P);spokes=set(map(tuple,G['apexEdges']))
assert U==((P0[0]|P0[1])-{edge0})|C|{edge(v,u)for u,v in L.items()}|spokes
assert all(x in (26,27) and y in X for x,y in spokes)
assert len(V)==33 and len(Q)==132
assert Q=={e for e in U if set(e)<=V}

# The old 8-obstruction imposes opposite statuses at the two-cut in seven colours.
S={4,5};left=set(range(13));right=(A-left)|S
E0={e for e in B0 if set(e)<=left}|{(4,5)}
assert not has_word(left,E0,[4,5,8,9,10,11,12],7)
merge=lambda x:4 if x==5 else x
E1={edge(merge(a),merge(b))for a,b in B0 if {a,b}<=right}
assert not has_word(right-{5},E1,[4,13,14,16,17,18,19],7)
assert all(set(e)<=left or set(e)<=right for e in B0)
# Seven colours on the extension would force j=k in hue (else restore
# edge0 and seven-colour the old body). That common hue is forbidden to
# the entire new K7, which cannot fit in the remaining six hues.
check(T['body8'],V,Q,8); check(T['word8'],set(range(35)),U,8)
check(T['word9'],set(range(35)),U,9)
w=G['word7DeletedEdge'];check(w,A,B0-{edge0},7);assert w[j]==w[k]

def extend(oldword,S,palette):
    w=list(oldword)+[None]*(35-len(oldword));S=sorted(S)
    for Z in I.permutations(palette,len(S)):
        if all(w[L[u]]!=c for u,c in zip(S,Z)):
            for u,c in zip(S,Z):w[u]=c
            return w
    raise AssertionError("no branch extension")

deleted={}
for u in A:
    w=list(base['deleted_words'][u])
    check(w,A-{u},B0,7)
    deleted[u]=extend(w,X,range(7))
for u in X:
    w=G['word7DeletedEdge'];deleted[u]=extend(w,X-{u},set(range(7))-{w[j]})
for u,w in deleted.items():check(w,V-{u},Q,7)

M=[sorted(u for u in V if edge(u,a) not in U) for a in (26,27)]
assert M==T['omit'] and (26,27)in U
sets=[[set(S)for k0 in range(len(A)+1)for S in I.combinations(A,k0)if not clique(S)&Q]for A in M]
count=0
for S,R in I.product(*sets):
    if not S|R or S&R:continue
    d=min(S|R);w=deleted[d].copy();w[26],w[27]=7,8
    for u in S:w[u]=7
    for u in R:w[u]=8
    check(w,set(range(35)),U,9)
    assert {u for u in V if w[u]==7}==S and {u for u in V if w[u]==8}==R
    count+=1
assert count==T['projection']==2771
print('Verified 33/132 vertex-critical eight body, 35/184 exact eight, and 2771 literal nine-colour return modes')
