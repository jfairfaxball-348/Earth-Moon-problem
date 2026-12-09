"""Replay exact local palette composition around two real Ore-wing apertures."""
import json
import itertools as I
from pathlib import Path
from collections import Counter

D=Path(__file__).parent
J=json.loads((D/'certificate.json').read_text())
Q0=json.loads((D/'../2026-12-09-sparse-spare-return/body-26-105.json').read_text())

def edge(a,b):return tuple(sorted((a,b)))
def clique(s):return {edge(a,b)for a,b in I.combinations(s,2)}
def pages(g):
    P=[set(map(tuple,p))for p in g['pages']]
    assert len(P)==2 and not P[0]&P[1] and all(a<b for p in P for a,b in p)
    assert list(map(len,P))==list(map(len,g['pages']))
    return P
def rot(s,F):
    s={int(u):R for u,R in s.items()} if isinstance(s,dict) else dict(enumerate(s))
    T={(u,v)for u,R in s.items()for v in R}
    assert all(u!=v and (v,u)in T for u,v in T)
    assert len(T)==sum(map(len,s.values())) and {edge(u,v)for u,v in T}==F
    V=set(s)
    while V:
        x=min(V);S={x};L=[x]
        for v in L:
            for u in s[v]:
                if u not in S:S.add(u);L.append(u)
        V-=S
        P={(a,b)for a,b in T if a in S};m=len(P)//2;f=int(not P)
        while P:
            d=a,b=min(P)
            while (a,b)in P:
                P.remove((a,b));a,b=b,s[b][(s[b].index(a)+1)%len(s[b])]
            assert (a,b)==d;f+=1
        assert len(S)-m+f==2

def canonical(t):
    p={}
    return tuple(p.setdefault(c,len(p))for c in t)
def flags(w,T):return sum((w[a]==w[b])<<i for i,(a,b)in enumerate(T))
def proper(w,E,k):
    assert all(0<=w[a]<k and 0<=w[b]<k and w[a]!=w[b]for a,b in E)

def exact(V,E,K,term,ports,k):
    assert clique(K)<=E
    w=dict(zip(K,range(len(K))));R={}
    adj={u:{v for v in V if edge(u,v)in E}for u in V}
    def rec(t):
        if len(w)==len(V):
            m=(canonical(w[u]for u in term),flags(w,ports))
            if m not in R:R[m]=w.copy()
            return
        _,_,u,B=max((len(B),len(adj[u]),u,B)for u in V if u not in w
                    for B in [{w[v]for v in adj[u]if v in w}])
        for c in range(min(k,t+1)):
            if c not in B:w[u]=c;rec(max(c+1,t));del w[u]
    rec(len(K))
    return R

def join(w,s,g,k):
    H={};r={}
    for a,b in g.items():
        if b in w:
            if s[a]in H:assert H[s[a]]==w[b]
            H[s[a]]=w[b]
    assert len(H)==len(set(H.values()))
    unused=iter(sorted(set(range(k))-set(H.values())))
    for c in range(k):
        if c not in H:H[c]=next(unused)
    r=w|{b:H[s[a]]for a,b in g.items()}
    assert all(r[u]==c for u,c in w.items())
    return r

L=J['left'];R=J['sourceRight'];A=J['demand'];F=J['folded'];B=J['whole']
P=pages(L);U=pages(R);Z=pages(A);W=pages(B);P0=set.union(*P);U0=set.union(*U);Z0=set.union(*Z)
s=tuple(R['splitEdge']);g=(4,5);assert s==(21,22)
X=set(range(30,37));Arc=tuple([*s,28,29]);right=set(v for p in U0 for v in p)-X
O=set.union(*pages(Q0))
oldRight={e for e in set.union(*(set(map(tuple,p))for p in R['originalPages']))}
oldLeft={e for e in P0 if set(e)<=set(range(13))}
assert O==oldLeft|{e for e in oldRight if set(e)<={4,5,*range(13,26)}}
assert s in O and set(U0)==(oldRight-{s})|clique(X)|set(map(tuple,R['splitLinks']))|set(map(tuple,R['apexEdges']))
assert (28,29)in oldRight and all(any(edge(t,v)in oldRight for v in s) for t in (28,29))
assert sorted(next(v for v in e if v not in X)for e in R['splitLinks']).count(s[0])>0
assert set(next(v for v in e if v not in X)for e in R['splitLinks'])==set(s)
assert Counter(next(v for v in e if v in X)for e in R['splitLinks'])==Counter(X)
for p,r in zip(P,L['augment_rot']):rot(r,p|{g})
for p,r in zip(U,R['augment_rot']):rot(r,p|{g,s})
for p,r in zip(Z,A['ghost_rot']):rot(r,p|{(0,1)})
mp={int(a):b for a,b in J['demandMap'].items()}
assert (mp[0],mp[1])==s and set(mp.values())&set(range(37))==set(s)
assert W==[a|b|{edge(mp[u],mp[v])for u,v in z}for a,b,z in zip(P,U,Z)]
assert list(map(len,W))==[116,118]
for p,r,q in zip(W,B['rot'],B['augmented']):rot(r,p);rot(q,p|{g,s})

fx=lambda x:s[0] if x==s[1] else x
E0,E1=[{edge(fx(a),fx(b))for a,b in u}for u in U]
assert pages(F)==[E0,E1-E0]
for p,r in zip(pages(F),F['augment_rot']):rot(r,p|{g})
holes=[edge(a,u)for a,u in I.product((28,29),sorted(X))if edge(a,u)not in U0]
assert holes==[(28,33),(28,36),(29,30),(29,36)]
wantAP=list(map(tuple,A['ports']))
assert wantAP==[(0,1),(2,10),(3,11)]
classes=A['classes']
assert sorted(sum(classes,[]))==list(range(12))
for i,j in I.combinations(range(len(classes)),2):
    if (i,j)==(0,1):continue
    assert any(edge(a,b)in Z0 for a,b in I.product(classes[i],classes[j]))
# If the two split pairs agree, the quotient reads K10 minus the control.
# Thus in nine colours the control must agree, and eight colours are impossible.

sourceTerms=[*Arc,4,5]
wing=U0-{e for e in U0 if set(e)<=right}
wing|={(28,29)}|{edge(a,b)for a,b in I.product(s,(28,29))if edge(a,b)in U0}
assert set(U0)=={e for e in U0 if set(e)<=right}|wing
Lports=[(4,5)]+[edge(u,a)for a,H in zip(L['apices'],L['omits'])for u in H]
stats={}
for k in (8,9):
    S=exact(sorted(X|set(Arc)),wing,sorted(X),Arc,holes,k)
    C=next(q for q in I.combinations(sorted(right),6)if clique(q)<=U0)
    T=exact(sorted(right),{e for e in U0 if set(e)<=right},C,sourceTerms,(),k)
    work={}
    for (key,_),w in T.items():
        for (wingkey,h),u in S.items():
            if canonical(key[:4])!=wingkey:continue
            v=join(w,u,{a:a for a in u},k);proper(v,U0,k)
            work[flags(v,[g,s,*holes])]=v
    assert len(work)==(20 if k==8 else 30)
    folded={bits for bits in work if bits&2}
    assert len(folded)==(6 if k==8 else 14)
    assert all((bits>>2).bit_count()>=(2 if k==8 else 1) for bits in folded)
    if k==9:assert all(any(b>>2==1<<i for b in folded)for i in range(4))
    G=exact(range(12),Z0,[],(),wantAP,k)
    mset={m for _,m in G}
    if k==9:assert mset==set(range(8))-{6}
    else:assert all(m&6!=6 for m in mset)
    candidates=exact(L['sites'],P0,[0,1,2,4,6,7],(),Lports,k)
    mounted={}
    for (bit,a),(r,w),((_,b),v) in I.product(G.items(),work.items(),candidates.items()):
        _,bit=bit
        if (r^b)&1 or bool(bit&1)!=bool(r&2):continue
        word=join(w,v,{a:a for a in v},k)
        word=join(word,a,mp,k)
        proper(word,W[0]|W[1],k)
        if bit&6==6:assert r&2 and r>>2
        mounted[(b,r,bit)]=word
    stats[k]=(len(mounted),sum(b&6==6 for a,r,b in mounted))
    assert mounted
# At least eight colours follow from the retained 13-vertex left body plus
# the right 7-colour relation. The old right relation survives the Ore step:
# distinct splice hues allow restoration of the old edge; equal splice hues
# forbid that common hue on the entire new K7.
S0=set(range(13));S1={4,5,*range(13,26)}
f=lambda a:4 if a==5 else a
E0={e for e in O if set(e)<=S0}|{g}
E1={edge(f(a),f(b))for a,b in O if {a,b}<=S1}
assert not exact(sorted(S0),E0,[4,5,8,9,10,11,12],(),(),7)
assert not exact(sorted(S1-{5}),E1,[4,13,14,16,17,18,19],(),(),7)
print('Verified 23/111 folded four-return; 47/234 native demand, exact eight, exact modes:',stats)
