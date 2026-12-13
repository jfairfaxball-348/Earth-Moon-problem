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

for q in json.loads(Path(__file__).with_name('graphs.json').read_text()):
    d=q['ore'];F=draw(d);n=d['n'];A,B=d['body_a'],d['body_b'];u,v=d['ports'];r=edge(u,v);s=d['split'];Z=set(d['vside'])
    assert n==33 and len(F)==163 and A['n']==B['n']==17
    Ea,Eb=set(map(tuple,A['edges'])),set(map(tuple,B['edges']))
    for E0 in (Ea,Eb):
        assert all(E(s)&E0 for s in I.combinations(range(17),3))
        assert all(not E(s)<=E0 for s in I.combinations(range(17),8))
    assert r in Ea;M={a:i for i,a in enumerate([a for a in range(17)if a!=s],17)};X=set()
    for a,b in Eb:
        if s in (a,b):
            j=b if a==s else a
            X.add(edge(v if j in Z else u,M[j]))
        else:X.add(edge(M[a],M[b]))
    assert F==(Ea-{r})|X
    for (w,L),V in zip(d['eight_lobes'],[set(range(17)),{u,v,*range(17,33)}]):
        assert set(L)==V
        j={a:i for i,a in enumerate(L)}
        E1={edge(j[a],j[b])for a,b in F if a in j and b in j}
        proper(w,E1,8,len(L))
    proper(d['word9'],F,9,n)
    for k,S,d0 in [(3,q['triple_cover'],17),(4,q['quad_cover'],10)]:
        assert len(set(S))==d0
        assert all(E(x)&F for x in I.combinations(sorted(set(range(n))-set(S)),k))
    print('33/163 genuine Ore body; exact transversal numbers 17 for triples and 10 for quartets by the hand bounds and these hits.')
