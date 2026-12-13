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

def solve(n,F,Q,extra):
    D=[set()for _ in range(n)]
    for u,v in F:D[u].add(v);D[v].add(u)
    w={u:c for c,u in enumerate(Q)}
    L={u:set(range(9))-{w[v]for v in D[u] if v in w}for u in range(n)if u not in w}
    for u,S in extra.items():L[u]&=S
    def rec(V):
        if not V:return dict(w)
        z=min(V,key=lambda u:(len(L[u]-{w[v]for v in D[u]if v in w}),-len(D[u])))
        for c in sorted(L[z]-{w[v]for v in D[z]if v in w}):
            w[z]=c
            a=rec(V-{z})
            if a is not None:return a
            del w[z]
        return None
    return rec(set(L))
for d in json.loads(Path(__file__).with_name('graphs.json').read_text()):
    F=draw(d);n=d['n'];Q=d['clique'];u,v=d['spare_pair']
    assert len(set(Q))==8 and not {u,v}&set(Q) and E(Q)<=F and edge(u,v)in F
    proper(d['word9'],F,9,n)
    assert solve(n,F,Q,{u:set(range(8)),v:set(range(8))})is None
    for a in (u,v):
        w=solve(n,F,Q,{a:{8}});assert w is not None and w[a]==8
        assert all(w[x]!=w[y]for x,y in F)
    print(f'{n}/{len(F)}, native exact nine; an adjacent pair uses the spare in exactly one place, both modes occur.')
