"""Verify native eight-palette readers and exact opened-star XOR without SAT."""
from pathlib import Path
import itertools as I,json
from functools import lru_cache

def edge(u,v):
    return min(u,v),max(u,v)
def E(S):
    return set(I.combinations(sorted(S),2))
def bits(M):
    while M:
        a=M&-M;M^=a;yield a.bit_length()-1
def code(S):
    return sum(1<<u for u in S)

def proper(w,F,k,n):
    assert len(w)==n and set(w)==set(range(k)) and all(w[u]!=w[v]for u,v in F)

def draw(d):
    n=d['n']
    S=set(map(tuple,d['edges']))
    P=[set(map(tuple,q))for q in d['pages']]
    assert len(P)==len(d['rot'])==2 and not P[0]&P[1] and S==P[0]|P[1]
    assert all(0<=u<v<n for u,v in S)
    for G,R in zip(P,d['rot']):
        if isinstance(R,dict): R=[R[str(u)]for u in range(n)]
        assert len(R)==n and all(len(set(L))==len(L)for L in R)
        assert {(u,v)for u,L in enumerate(R)for v in L}=={z for a,b in G for z in ((a,b),(b,a))}
        T=set(range(n))
        while T:
            x=min(T);T.remove(x);Q=[x]
            for u in Q:
                for v in R[u]:
                    if v in T:T.remove(v);Q.append(v)
            if len(Q)==1:continue
            D={(u,v)for u in Q for v in R[u]};m=len(D)//2;f=0
            while D:
                x=y=min(D);f+=1
                while y in D:
                    D.remove(y);u,v=y;L=R[v];y=(v,L[(L.index(u)-1)%len(L)])
                assert x==y
            assert len(Q)-m+f==2
    return S

D=json.loads(Path(__file__).with_name('graphs.json').read_text())
F=draw(D['donor']);V=range(25);U=(1<<25)-1
assert all(E(x)&F for x in I.combinations(V,4))
proper(D['donor']['word9'],F,9,25)
TT=[t for t in I.combinations(V,3)if not E(t)&F]
for v in sorted({g['root']for g in D['charts']}):
    T=[(t,code(t))for t in TT if v not in t]
    A=[[]for u in V]
    for t,m in T:
        for u in t:A[u].append(m)
    @lru_cache(None)
    def pack(M):
        if not M:return True
        L=min(([x for x in A[u]if x&M==x]for u in bits(M)),key=len)
        return any(pack(M^x)for x in L)
    N={a for a in V if edge(a,v)in F}
    modes={frozenset(set(t)&N)for t,m in T if pack(U^(1<<v)^m)}
    assert frozenset() not in modes
    for g in (g for g in D['charts']if g['root']==v):
        S=set(g['spokes'])
        assert S<=N
        actual={x for x in modes if x<=S}
        assert actual=={frozenset({u})for u in S}
        H=F-{edge(u,v)for u in S}
        assert len(g['mode_words'])==len(S)
        for u,w in zip(g['spokes'],g['mode_words']):
            proper(w,H,8,25)
            assert [a for a in g['spokes'] if w[a]==w[v]]==[u]
        print(f'{v}: {len(S)} exact one-hot modes; {len(E(S)-F)} literal port nonedges')
