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

def verify(d,layer):
    E=geom(d); H=d['heads'];B=d['bank'];p=d['partial'];q=next(x for x in H if x!=p);Z=list(d['donor'].values())
    P=[set(map(tuple,p))for p in d['pages']]
    U=set(B+H+Z);F={e for e in P[layer] if set(e)<=U}
    assert edge(p,q) in P[1-layer]
    assert all(edge(x,z) in E for x,z in I.product(B+H,Z))
    assert all(edge(b,a) in P[layer] for b,a in I.product(B,d['names']))
    assert all(edge(p,a) not in E for a in d['names'])
    i=H.index(p);C=list(range(12*i,12*(i+1)))
    base={(a,b) for a,b in E if a in C and b in C}
    R={(a,b) for a,b in I.combinations(C,2) if b%12>=5 or (a-b)%5 in (1,4)}
    assert R==base|{edge(a,p)for a in d['names']}
    assert len(d['names'])==2 and sum(a%12<5 for a in d['names'])==1
    reach={p}
    while True:
        extend={u for edge0 in F if set(edge0)&reach for u in edge0}
        if not extend-reach:
            break
        reach|=extend
    assert not (reach&set(B))
    print(d['n'],len(E),layer,len(reach&set(Z)),len(Z))
if __name__=='__main__':
    for d,l in json.loads(Path(__file__).with_name('graph.json').read_text()):
        verify(d,l)
