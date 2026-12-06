"""Literal five-signature replay for the additional complete new block."""
import argparse,collections,itertools,json
from pathlib import Path
def masks(n,k):
    return [(sum(1<<u for u in x),x) for x in itertools.combinations(range(n),k)]
def cs(c,S):
    E=0
    for u in S:E|=1<<c[u]
    return E
def run():
    p=argparse.ArgumentParser();p.add_argument('evidence');a=p.parse_args()
    z=json.loads(Path(a.evidence).read_text());Q=z['root'];n=Q['n'];E=set(map(tuple,Q['edges']));u,v=Q['ports'];P=z['palettes']
    assert n==19 and len(E)==95 and (u,v) not in E and P
    assert all(len(c)==n and set(c)<=set(range(9)) and all(c[x]!=c[y] for x,y in E) and c[u]!=c[v] for c in P)
    K=[w for w,S in masks(n,4) if all(e in E for e in itertools.combinations(S,2))]
    F=collections.defaultdict(list)
    for m,S in masks(n,5):
        q=[]
        for c in P:
            t=cs(c,S)
            if t.bit_count()!=5:break
            q.append(t)
        else:F[tuple(q)].append(m)
    W={d:[(m,S) for m,S in masks(n,5+d)] for d in (1,2)}
    D=collections.Counter()
    for q,X in F.items():
        Y={d:[m for m,S in W[d] if all(cs(c,S)&t==t for c,t in zip(P,q))] for d in (1,2)}
        for j in (1,2):D[f'eligible +{j}']+=len(Y[j])
        for delta in [(),(1,),(2,),(1,1)]:
            for A in itertools.combinations_with_replacement(X,5-len(delta)):
                s=(1<<n)-1
                for m in A:s&=m
                C=[w for w in K if w&s==w]
                # Projection to the set of shared cliques is exact for the
                # K9 test; two large supports may be equal.
                H=[{frozenset(i for i,w in enumerate(C) if w&m==w) for m in Y[d]} for d in delta]
                for B in itertools.product(*H):
                    p=set(range(len(C)))
                    for b in B:p.intersection_update(b)
                    assert p,(A,delta,B)
                    D[f'profiles {delta}']+=1
    print('literal K5 cover',len(F),'groups',sum(map(len,F.values())),'light masks',dict(D))
if __name__=='__main__':run()
