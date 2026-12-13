#!/usr/bin/env python3
"""Exact fractional-nine certificates for restored and annular native weighted sums."""
from pathlib import Path
from collections import defaultdict
from base64 import b85decode
from gzip import decompress
import json
from controls import geom,word
from rotation import edge,edges,sheet
P=Path(__file__).resolve().parent

def stable_cap(E,w,cap):
    n=len(w);A=[0]*n
    assert all(isinstance(v,int) and v>=0 for v in w)and isinstance(cap,int) and cap>0
    for a,b in E:A[a]|=1<<b;A[b]|=1<<a
    def f(S,c):
        assert c<=cap
        while S:
            bit=S&-S;S-=bit;v=bit.bit_length()-1
            f(S&~A[v],c+w[v])
    f(sum(1<<u for u,v in enumerate(w)if v),0)
    assert sum(w)==9*cap

def dual_face_bound(R):
    D={(u,v)for u,Q in enumerate(R)for v in Q}
    O=[]
    while D:
        a=min(D);u,v=a;F=set()
        while (u,v)in D:
            D.remove((u,v));F.add(u);u,v=v,R[v][(R[v].index(u)-1)%len(R[v])]
        assert a==(u,v);O.append(F)
    O.extend({u}for u,V in enumerate(R)if not V)
    return O

def restored(d):
    E=geom(d);word(d,E,9)
    src=d['source'];E0=geom(src);word(src,E0,9)
    n=src['n'];w=src['weight'];c=src['cap']
    stable_cap(E0,w,c)
    assert d['n']==2*n and d['weight']==[w[u//2]for u in range(2*n)] and d['cap']==2*c
    old={edge(2*u+s,2*v+s)for u,v in E0 for s in (0,1)}
    assert old<=E and all(u%2!=v%2 for u,v in E-old)
    # Every independent set decomposes into two parent independent sets.
    assert sum(d['weight'])==9*d['cap']
    print('Restored native fractional-nine pair',d['n'],len(E),len(E-old))
    return E

def overlap(d):
    old=d['source'];E0=restored(old);E=geom(d);word(d,E,9)
    groups=d['groups'];n=d['n'];assert len(groups)==n
    assert sorted(sum(groups,[]))==list(range(old['n']))
    M={u:i for i,S in enumerate(groups)for u in S}
    assert all(M[a]!=M[b]for a,b in E0)
    assert E=={edge(M[a],M[b])for a,b in E0}
    assert all(len(S)==1 or (len(S)==2 and S[0]%2!=S[1]%2)for S in groups)
    assert d['cap']==old['cap'] and d['weight']==[sum(old['weight'][u]for u in S)for S in groups]
    # Actual quotient groups preserve the total weight. An independent
    # set lifts to an independent set on both parent copies.
    print('True shared weighted site',n,len(E),old['n']-n)

def annular(d):
    E=geom(d);word(d,E,9);src=d['source'];E0=geom(src)
    n=src['n'];w=src['weight'];c=src['cap']
    assert d['n']==2*n and d['weight']==w*2 and d['cap']==2*c
    R=[E0-edges(q,n)for q in d['removed']]
    assert len(R)==2 and all(r<=E0 for r in R)
    for r in R:stable_cap(r,w,c)
    assert {e for e in E if e[1]<n}==R[0]
    assert {(u-n,v-n)for u,v in E if u>=n}==R[1]
    P0={edge(u,v)for u,v,h in d['crosses']}
    assert P0=={(u,v)for u,v in E if u<n<=v}
    Q=[edges(p,2*n)for p in d['pages']]
    for u,v,h in d['crosses']:
        assert (u,v)in Q[h] and u in d['faces'][0][h] and v-n in d['faces'][1][h]
    for i in (0,1):
        for h,p in enumerate(d['trimmed_rot'][i]):
            S={(u-n*i,v-n*i)for u,v in Q[h]if n*i<=u<v<n*(i+1)}
            G={(u,n)for u in d['faces'][i][h]}
            sheet(n+1,S|G,p)
    # Same capacity proof as a restored pair, now using the checked
    # locally thinned weighted halves before the real far contacts.
    print('Native weighted annular weld',d['n'],len(E),[len(s)for s in Q],len(P0))

def mix(d):
    E=geom(d);word(d,E,9)
    W=d['weight'];c=d['cap'];old=d['old_weight'];den=d['old_cap']
    stable_cap(E,W,c);stable_cap(E,old,den)
    assert all(W) and all(old)
    def count(w,d):
        A=[0]*len(w)
        for a,b in E:A[a]|=1<<b;A[b]|=1<<a
        value=0
        def f(S,T):
            nonlocal value
            if T==d:value+=1
            while S:
                bit=S&-S;S-=bit;u=bit.bit_length()-1
                f(S&~A[u],T+w[u])
        f((1<<len(w))-1,0);return value
    assert count(old,den)==d['original_tight']
    assert count(W,c)==len(d['tight_sets'])
    print('Exact weighted-nine mixture',d['n'],d['original_tight'],len(d['tight_sets']))

if __name__=='__main__':
    d=json.loads(decompress(b85decode(''.join((P/'weighted-sums.b85').read_text().split()))))
    for v in d['restored']:restored(v)
    for v in d['overlap']:overlap(v)
    for v in d['annular']:annular(v)
    for v in d.get('mixed_weights',[]):mix(v)
