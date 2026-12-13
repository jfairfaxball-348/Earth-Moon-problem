"""Pure Python replay of the shared-name multi-probe plates."""
import itertools as I
import json
from pathlib import Path

def edge(a,b):
    assert a!=b
    return tuple(sorted((a,b)))

def geom(d):
    n=d['n']; E=list(map(tuple,d['edges']))
    assert len(E)==len(set(E)) and all(0<=u<v<n for u,v in E)
    P=[set(map(tuple,p)) for p in d['pages']]
    assert len(P)==2 and P[0]|P[1]==set(E) and not P[0]&P[1]
    assert len(d['rot'])==2
    for Q,R in zip(P,d['rot']):
        arcs={(u,v) for u,v in Q}|{(v,u) for u,v in Q}
        assert len(R)==n and all(len(x)==len(set(x)) for x in R)
        assert {(u,v) for u,row in enumerate(R) for v in row}==arcs
        left=set(range(n))
        while left:
            u=left.pop(); V=[u]
            for v in V:
                for w in R[v]:
                    if w in left:
                        left.remove(w);V.append(w)
            U={x for x in arcs if x[0] in V}; m=len(U)//2; f=0
            while U:
                s=z=next(iter(U)); f+=1
                while z in U:
                    U.remove(z)
                    a,b=z; z=b,R[b][R[b].index(a)-1]
                assert z==s
            if m:
                assert len(V)-m+f==2
    return set(E)

def word(E,n,k,w):
    assert len(w)==n and set(w)==set(range(k))
    assert all(w[u]!=w[v] for u,v in E)

def verify(d):
    E=geom(d); n=d['n']; B=d['bank']; C,U=d['kind']; P=d['heads']; A=d['names'][0]
    Z=C+U
    assert sorted(B+C+U+P+A)==list(range(n))
    assert len(U)==5 and len(B)+len(C)==5
    assert d['names']==[A]*len(P) and d['old']=='rim'
    assert all(edge(a,b) in E for a,b in I.combinations(B+C,2))
    assert all(edge(a,b) in E for a,b in I.product(B+C,U))
    assert all(edge(a,b) in E for a,b in zip(U,U[1:]+U[:1]))
    assert all(edge(a,b) in E for a,b in I.product(B,A))
    assert all(edge(a,b) in E for a,b in I.combinations(A,2))
    assert all(edge(a,b) in E for a,b in I.product(P,Z))
    H={e for e in E if all(a in P for a in e)}
    available=set()
    for s in range(len(P)+1):
        for X in I.combinations(P,s):
            if any(edge(a,b) in H for a,b in I.combinations(X,2)):
                continue
            for a in A if X else [None]:
                available.add(tuple((q,a) for q in X))
    seen=set()
    for X,w in d['modes']:
        X=tuple(map(tuple,X)); word(E,n,9,w)
        assert X==tuple((p,a) for p in P for a in A if w[p]==w[a])
        seen.add(X)
    assert seen==available
    word(E,n,8,d['word8'])
    print(n,len(E),len(available),max(map(len,available)))

if __name__=='__main__':
    for chart in json.loads(Path(__file__).with_name('graph.json').read_text()):
        verify(chart)
