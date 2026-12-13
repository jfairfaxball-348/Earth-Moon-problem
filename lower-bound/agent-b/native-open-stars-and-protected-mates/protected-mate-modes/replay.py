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
    assert len(w)==n and set(w)<=set(range(k)) and all(w[u]!=w[v]for u,v in F)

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

from exact_colour import coloring
for g in json.loads(Path(__file__).with_name('graphs.json').read_text()):
    F=draw(g);n=g['n']
    x,y=g['protected_pair'];r=x,y
    assert r in F and g['reserved']==[x,y]
    before=g['before_word']
    assert before[x]==before[y]
    proper(before,F-{r},9,n)
    proper(g['word9'],F,9,n)
    AU=set(range(n))-{x,y}
    S=[{u for u in AU if edge(u,w) not in F}for w in r]
    assert len(S[0])==len(S[1])==6
    assert all(E(a)<=F for a in S)
    modes={tuple(sorted((a,b)))for a,b in I.product(*S)if a!=b}
    Q={tuple(a):b for a,b in g['mate_status']}
    assert modes==Q.keys() and all(isinstance(x,bool)for x in Q.values())
    for m,b in Q.items():
        w=coloring(AU-set(m),F,7)
        assert (w is not None)==b
        if w is not None:assert all(w[u]!=w[v]for u,v in F if u in w and v in w)
    if 'blocked_literal_clique'in g:
        K=set(g['blocked_literal_clique'])
        assert len(K)==8 and E(K)<=F
        assert [m for m in modes if not set(m)&K]==[(2,4)]
    print(f"{n}/{len(F)} native; {sum(Q.values())}/{len(Q)} feasible mate pairs; held edge and proper nine-words checked.")
