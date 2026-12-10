"""Standard-library replay of the two banks of named rim readers."""
import json
from pathlib import Path
from itertools import combinations,product
from rotation import rotation
def e(*p):return tuple(sorted(p))
def K(V):return set(combinations(sorted(V),2))
def join5(V,C):
    return K(V)|{e(a,b)for a,b in product(V,C)}|{e(C[i],C[(i+1)%5])for i in range(5)}
def drawing(d):
    L=[set(map(tuple,P))for P in d['pages']]
    assert len(L)==2 and not L[0]&L[1]
    for p,r in zip(L,d['rot'],strict=True):
        assert len(r)==d['n'] and all(0<=u<v<d['n']for u,v in p)
        rotation(r,p)
    return L
def proper(w,n,E):
    assert len(w)==n and set(w)<=set(range(9)) and all(w[u]!=w[v]for u,v in E)
D=json.loads(Path(__file__).with_name('certificate.json').read_text())
B,C=D['seed'],D['neg'];X,Q=drawing(B),drawing(C)
E0=X[0]|X[1];E1=Q[0]|Q[1]
F=join5(range(6),list(range(6,11)));R=set(range(11,16));G={0,2,6,7,8}
H=[tuple(g)for g in B['holes']]
assert B['n']==16 and H==[(12,13),(11,15)] and len(E0)==83
assert E0==F|(K(R)-set(H))|{e(a,b)for a,b in product(G,R)}
assert F&K(G)==K(G)-{(6,8)}
assert len({v for g in H for v in g})==4
T=[tuple(g)for g in C['flags']]
assert C['n']==15 and len(E1)==62 and T==[(9,13),(10,14),(11,12)]
assert E1&K(range(9))==join5(range(4),list(range(4,9)))
assert all(any(e(u,v)in E1 for v in t)for u,t in product(range(9),T))
assert all(any(e(u,v)in E1 for u,v in product(s,t))for s,t in combinations(T,2))
# All three agreeing flags would cost three distinct hues on K4+C5.
W=C['words']
assert set(W)=={f'{b},{c}'for b,c in product(range(2),range(9))if (b,c)!=(1,0)}
for k,w in W.items():
    b,c=map(int,k.split(','));proper(w,15,E1)
    assert (w[9],w[13],w[11],w[12])==(1,1 if b else 2,0,c) and w[10]==w[14]
assert {u for f in Q[1]for u in f}.isdisjoint({9,10,11})
assert {u for f in Q[0]for u in f}.isdisjoint({13,14})
def rim(i):
    w=list(range(6))+[None]*5;w[i]=8
    for j in range(1,5):w[6+(i+j-6)%5]=6+(j-1)%2
    proper(w,11,F);return w
for A in D['boards']:
    n=A['n'];L=drawing(A);E=L[0]|L[1];V=set(range(16));U=[p.copy()for p in X]
    for r in A['receivers']:
        z=r['pivot'];a,b=r['input'];p=r['bank'];y=r['centre'];h=r['phase']
        M={int(u):v for u,v in r['map'].items()}
        assert set(M)==set(range(15)) and len(set(M.values()))==14 and M[10]==M[14]
        assert [M[u]for u in (9,13,11,12)]==[a,b,z,y]
        assert e(a,b)==H[p] and z in (6,7,8) and V&set(M.values())=={a,b,z}
        V.update(M.values());old=e(a,z)
        Z=[{e(M[u],M[v])for u,v in Q[k^h]}for k in range(2)]
        assert not Z[0]&Z[1]
        for k in range(2):
            assert not Z[k]&U[1-k] and Z[k]&U[k]==({old}if k==h else set())
        U=[U[k]|Z[k]for k in range(2)]
    assert V==set(range(n)) and U==L
    def word(i,row):
        w=rim(i)+[None]*(n-11)
        hit=[any(c==w[r['pivot']]for c,r in zip(row,A['receivers'])if r['bank']==p)for p in range(2)]
        if w[6]!=w[8] and all(hit):return None
        reps={u:u for u in R}
        if w[6]!=w[8]:
            a,b=H[hit.index(False)];reps[b]=a
        slots=dict(zip(sorted(set(reps.values())),sorted(set(range(9))-{w[u]for u in G})))
        for u in R:w[u]=slots[reps[u]]
        for r,c in zip(A['receivers'],row):
            a,b=r['input'];z=r['pivot']
            P={0:w[z],1:w[a]}
            if w[a]!=w[b]:P[2]=w[b]
            h=next((k for k,v in P.items()if v==c),None)
            if h is None:h=min(set(range(9))-set(P));P[h]=c
            P.update(zip(sorted(set(range(9))-P.keys()),sorted(set(range(9))-set(P.values()))))
            v=W[f'{int(w[a]==w[b])},{h}']
            for u,k in r['map'].items():
                j=P[v[int(u)]]
                assert w[k] is None or w[k]==j
                w[k]=j
        proper(w,n,E);return w
    r0=sum(r['bank']==0 for r in A['receivers']);r1=len(A['receivers'])-r0;m=r0+r1
    assert len(E)==83+61*m and n==16+11*m
    for i in range(6,11):
        w=rim(i);hot=w[6]==w[8]
        if m==2:
            assert sum(word(i,row)is not None for row in product(range(9),repeat=m))==(81 if hot else 80)
        else:
            for p,q in product(range(2),repeat=2):
                row=[w[r['pivot']]if(p,q)[r['bank']]else 0 for r in A['receivers']]
                assert (word(i,row)is not None)==(hot or not(p and q))
            for c in range(9):
                hits=[any(w[r['pivot']]==c for r in A['receivers']if r['bank']==j)for j in range(2)]
                assert (word(i,[c]*m)is not None)==(hot or not all(hits))
    print(f'{n}/{len(E)} native, exact two banks of {r0}+{r1}; layers',list(map(len,L)))

