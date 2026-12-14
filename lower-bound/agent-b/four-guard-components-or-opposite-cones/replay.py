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

def guards(d,Z):
    geom(d);G=set(d['bank']+d['heads']);U=G|set(Z);out=[]
    for q in d['pages']:
        F=[(a,b)for a,b in q if a in U and b in U];L=set(G);C=[]
        while L:
            R={L.pop()}
            while True:
                W=R|{u for e in F if R.intersection(e)for u in e}
                if W==R:
                    break
                R=W
            L-=R;C.append(sorted(R&G))
        out.append(sorted(C))
    return out
if __name__=='__main__':
    for d,Z,p in json.loads(Path(__file__).with_name('graph.json').read_text()):
        Q=guards(d,Z);assert Q==p
        print(d['n'],len(d['edges']),Q)
