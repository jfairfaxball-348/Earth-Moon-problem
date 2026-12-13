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

def main():
    d=json.loads(Path(__file__).with_name('graph.json').read_text()); E=geom(d)
    H=d['roots'];B=d['bank'];assert len(H)==len(B)==2 and len(set(H+B))==4
    Z=list(range(26,d['n']));assert len(Z)==26 and max(H+B)<min(Z)
    P=[set(map(tuple,p)) for p in d['pages']]
    assert all(edge(u,v) in P[0] for u,v in I.product(H,Z))
    assert all(edge(u,v) in P[1] for u,v in I.product(B,Z))
    F={e for e in E if set(e)<=set(Z)}
    assert F=={(u+Z[0],v+Z[0]) for u,v in d['donor_edges']}
    w=d['donor_word4']
    if len(w)==len(Z):
        assert all(w[u-Z[0]]!=w[v-Z[0]] for u,v in F)
    else:
        assert len(w)==d['n'] and all(w[u]!=w[v] for u,v in F)
    print(d['n'],len(E),len(Z),[len(p) for p in P])
if __name__=='__main__':
    main()
