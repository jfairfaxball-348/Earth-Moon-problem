#!/usr/bin/env python3
import json
from pathlib import Path
from itertools import combinations
from rotation_replay import edge, verify_pages

def C(V):
    return {edge(u,v)for u,v in combinations(V,2)}

def folded():
    U=set(range(7))
    return C(U)|{(u,v)for u in U for v in range(7,12)}|{(7,8),(8,9),(9,10),(10,11),(7,11)}

def sewn():
    return ((C(range(2,9))-{(7,8)})|(C([8,*range(9,15)])-{(8,9)})|{(7,9)})

def proper(w,E,k,n):
    assert len(w)==n and set(w)==set(range(k))
    assert all(w[a]!=w[b] for a,b in E)

def contains_clique(E,V,w):
    N={u:set()for u in V}
    for u,v in E:
        if u in N and v in N:N[u].add(v);N[v].add(u)
    def has(S,r):
        if not r:return True
        while len(S)>=r:
            u=min(S)
            S=S-{u}
            if has(S&N[u],r-1):return True
        return False
    return has(set(V),w)

data=json.loads(Path(__file__).with_name('graphs.json').read_text())
P=verify_pages(data['stock'])
assert P[0]|P[1]==C(range(10))-{(2,3),(4,5)}
P=verify_pages(data['folded'])
assert P[0]|P[1]==folded()-{(0,1),(0,7)}
for x in data['targets']:
    L=x['stages'];t=x['tiles'];d=x['twist_distance'];assert len(L)==t
    roots=[z['R']for z in L]
    assert roots[0]==roots[d]and len(set(roots))==t-1 and 2<=d<=t-2
    assert x['sparse']==[i for i,a in enumerate(L)if a['sparse']]
    assert not set(x['redirected'])&({1,d+1}|set(x['sparse']))
    used=set(roots)|{0,1};E={(0,1)}
    for i,y in enumerate(L):
        l,u,r,v=(y[z]for z in ('L','u','R','v'))
        U=set(y['body']);V=set(y['pads'])
        assert r==roots[i]and l==roots[i-1] and l!=r
        assert {u,v}<=U and not {u,v}&{l,r}
        assert U&used=={l,r} and not(V&(used|U))
        if not y['sparse']:
            assert len(U)==6 and len(V)==2 and u!=v
            R=C(U)-{edge(l,u),edge(r,v)}
            if i in x['redirected']:R.remove(edge(l,v))
        elif x['insert_kind']=='folded':
            assert len(U)==9 and len(V)==1 and u==v
            M=dict(zip((0,5,6,8,9,10,11),sorted(U-{l,r})))|{1:l,7:r}
            assert M[0]==u
            R={edge(M[a],M[b])for a,b in folded()-{(0,1),(0,7)} if a in M and b in M}
        else:
            assert x['insert_kind']=='sewn' and len(U)==13 and len(V)==1 and u!=v
            M=dict(zip([i for i in range(2,15)if i not in (2,10)],sorted(U-{l,r})))|{2:l,10:r}
            assert (M[3],M[11])==(u,v)
            R={edge(M[a],M[b])for a,b in sewn()-{(2,3),(10,11)}}
        used|=U|V
        E|=R|C(V)|{edge(a,b)for a in U for b in V}
    for i in range(t):
        j=(i+1)%t
        E.add(edge(L[i]['v'],L[j]['u']))
        if j in x['redirected']:E.add(edge(L[i]['v'],L[j]['v']))
    T=[edge(L[1]['u'],L[d+1]['u']),edge(L[0]['v'],L[d]['v'])]
    assert [tuple(q)for q in x['twist']]==T and not set(T)&E
    E|=set(T)|{(a,v)for a in (0,1)for v in used-{0,1}}
    n=x['n']
    assert used==set(range(n)) and len(E)==len(x['edges']) and {edge(*q)for q in x['edges']}==E
    assert x['slack']==6*n-12-len(E)>=0
    assert not contains_clique(E,set(range(2,n)),7)
    proper(x['word10'],E,10,n)
    f=tuple(x['held'])
    assert f==T[0] and x['word9_blank'][f[0]]==x['word9_blank'][f[1]]
    proper(x['word9_blank'],E-{f},9,n)
    print(f'{n}/{len(E)} exact ten by the two-direction seam argument, K9-free, closing-edge blank has nine; no global planar split asserted')
