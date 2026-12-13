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
def ore(d):
    F=draw(d)
    A,B=d['body_a'],d['body_b']
    F0,F1=set(map(tuple,A['edges'])),set(map(tuple,B['edges']))
    assert A['n']==B['n']==17
    assert all(E(q)&H for H in(F0,F1)for q in I.combinations(range(17),3))
    u,v=d['ports'];a=d['split'];Z=set(d['vside']);r=edge(u,v)
    assert r in F0
    M={u:i for i,u in enumerate([u for u in range(17)if u!=a],17)}
    a1=set()
    for b,c in F1:
        if a in (b,c):
            q=c if b==a else b
            a1.add(edge(v if q in Z else u,M[q]))
        else:a1.add(edge(M[b],M[c]))
    assert F==(F0-{r})|a1
    return F
for z in D['controls']:
    d=z['chart'];F=draw(d);n=d['n'];P=ore(D['parents'][z['parent']]);assert P<=F and n==35
    a,b=d['reserved'];r=edge(a,b);assert r in F and d['before_word'][a]==d['before_word'][b]
    proper(d['word9'],F,9,n)
    proper(d['before_word'],F-{r},len(set(d['before_word'])),n)
    for u,w in z['singleton'].items():
        assert w[int(u)]==8 and w.count(8)==1
        proper(w,F,9,n)
    assert len(F)+len(z['singleton'])>6*(n+1)-12
    print(f'{n}/{len(F)}, native exact nine, held edge; {len(z["singleton"])} explicit singleton words.')
