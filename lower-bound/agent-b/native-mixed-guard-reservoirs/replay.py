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

def colourable(E,Z,k):
    A={u:{v for v in Z if u!=v and edge(u,v) in E} for u in Z}
    W={}
    def step(m):
        if len(W)==len(Z):
            return True
        S={u:{W[v]for v in A[u] if v in W}for u in Z if u not in W}
        u=max(S,key=lambda x:(len(S[x]),len(A[x]),-x))
        for c in range(min(k,m+1)):
            if c not in S[u]:
                W[u]=c
                if step(max(c+1,m)):
                    return True
                W.pop(u)
        return False
    return step(0)

def verify(d):
    E=geom(d);Z=d['z'];B=d['bank'];P=d['heads'];k=d['rankZ']
    assert sorted(Z+B+P)==list(range(d['n'])) and len(B)==len(P)==2
    assert {e for e in E if set(e)<=set(B+P)} == {edge(*B),edge(*P)}
    assert all(edge(u,z)in E for u,z in I.product(B+P,Z))
    F={e for e in E if set(e)<=set(Z)}
    assert F==set(map(tuple,d['donor']))
    w=d['donor_word'];assert set(w)==set(range(k)) and len(w)==len(Z)
    C=dict(zip(Z,w));assert all(C[u]!=C[v]for u,v in F)
    assert not colourable(F,Z,k-1)
    sheets=[set(map(tuple,p))for p in d['pages']]
    typ=[]
    for z in Z:
        T=tuple(b for b in B+P if edge(z,b)in sheets[0]);assert len(T)==2
        typ.append(T)
    assert len(set(typ))>1
    assert d['types0']==list(map(list,typ))
    print(d['n'],len(E),len(Z),len(F),k,len(set(typ)))

if __name__=='__main__':
    for d in json.loads(Path(__file__).with_name('graph.json').read_text()):
        verify(d)
