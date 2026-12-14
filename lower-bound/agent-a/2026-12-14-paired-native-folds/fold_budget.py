"""Exact edge loss for simultaneous disjoint independent-pair folds."""
from itertools import combinations

def edge(u,v):
    return (min(u,v),max(u,v))

def losses(n,edges,pairs):
    E=set(edges); N=[set() for _ in range(n)]
    for u,v in E:
        assert 0<=u<v<n
        N[u].add(v);N[v].add(u)
    flat=sum((list(p) for p in pairs),[])
    assert all(0<=v<n for v in flat) and len(set(flat))==len(flat)
    assert all(edge(a,b) not in E for a,b in pairs)
    correction=0
    for (a,b),(c,d) in combinations(pairs,2):
        mat=[len({c,d}&N[u])for u in (a,b)]
        k=sum(mat)
        if k==2 and mat==[1,1] and len((N[a]|N[b])&{c,d})==2:
            correction+=1
        if k==4:
            correction-=1
    return sum(len(N[a]&N[b])for a,b in pairs)+correction

def minimum_loss(n,m,folds):
    assert n-folds>=3
    return 6*folds-(6*n-12-m)

def selftest():
    import random
    rng=random.Random(1910)
    cases=0
    for n in range(4,17):
        for _ in range(100):
            A=list(range(n));rng.shuffle(A)
            pairs=list(zip(A[1::2],A[::2]))[:rng.randrange(1,n//2+1)]
            unavailable={edge(*p)for p in pairs}
            E={p for p in combinations(range(n),2)if p not in unavailable and rng.randrange(2)}
            f=dict(pairs)
            Q={edge(f.get(a,a),f.get(b,b))for a,b in E}
            assert len(E)-len(Q)==losses(n,E,pairs)
            cases+=1
    for mask in range(16):
        block=list((u,v)for u in (0,1)for v in (2,3))
        E={p for j,p in enumerate(block)if mask&(1<<j)}
        assert losses(4,E,[(0,1),(2,3)])==max(0,len(E)-1)
    print('verified',cases,'seeded controls and all 16 cross-blocks')
if __name__=='__main__':selftest()
