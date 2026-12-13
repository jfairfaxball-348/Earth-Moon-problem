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

def checks(d):
    A=d['source'];E=geom(A);P=[set(map(tuple,x))for x in A['pages']];V=range(A['n'])
    h=A['heads'];B=A['bank'];p=A['partial'];q=next(u for u in h if u!=p);Z=list(A['donor'].values())
    frame=d['frame'];N=[0,5]if p==11 else [12,17]
    L=[12,13,17,18]if q==23 else [0,1,5,6]
    for r,arms in [(p,N),(q,L)]:
        k=0 if r==11 else 12;I0=list(range(k,k+12))
        F={e for e in E if set(e)<=set(I0)}
        G={(a,b)for a,b in I.combinations(I0,2)if b%12>=5 or (a-b)%5 in (1,4)}
        assert G==F|{edge(r,x)for x in arms}
        assert all(edge(r,x) not in E for x in arms)
    assert all(edge(x,y) in E for x,y in I.product(h+B,Z))
    assert all(edge(b,a)in P[frame] for a,b in I.product(N,B))
    if frame==0:
        b,c=B;assert edge(p,q) in P[1] and edge(q,c) in P[1]
        assert all(edge(b,u)in P[1]for u in L[:2])
        assert all(edge(b,u)in P[0]for u in L[2:])
    else:
        assert edge(p,q)in P[0]
        assert all(edge(b,u)in P[0]for b,u in I.product(B,L[:2]))
        assert all(edge(b,u)in P[1]for b,u in I.product(B,L[2:]))
    word=A['word9'];assert len(word)==A['n'] and set(word)==set(range(9))
    assert all(word[u]!=word[v]for u,v in E)
    for v in d['flips']:
        assert geom(v)==E and v['n']==A['n']
        F=[set(map(tuple,x))for x in v['pages']]
        e=tuple(v['flipped']);assert P[0]^F[0]=={e}==P[1]^F[1]
    print(A['n'],len(E),len(d['flips']))
if __name__=='__main__':
    for d in json.loads(Path(__file__).with_name('graph.json').read_text()):
        checks(d)
