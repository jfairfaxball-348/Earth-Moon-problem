"""An explicit packing of two triangulated spheres. Python 3.9+."""
from random import Random

def sleeve(m,t):
    # t m-cycles joined by consistently triangulated annuli, with two caps.
    n=m*t+2
    P=[set() for _ in range(n)]
    def join(x,y):
        P[x].add(y)
        P[y].add(x)
    for i in range(t):
        for j in range(m):
            x=2+i*m+j
            y=2+i*m+(j+1)%m
            join(x,y)
            if i==0:
                join(0,x)
            if i==t-1:
                join(1,x)
            else:
                join(x,x+m)
                join(x,y+m)
    assert sum(map(len,P))==6*n-12
    return P

def square(P):
    return [p.union(*(P[x] for x in p))-{v} for v,p in enumerate(P)]

def pack(m,t=450,seed=318):
    assert m>=8 and t>=450 and t%5==0
    P=sleeve(m,t)
    Q=sleeve(5,m*t//5)
    A,B=square(P),square(Q)
    n=len(P)
    assert max(map(len,A))<=6*m and max(map(len,B))<=36
    rng=Random(m+seed)
    f=list(range(n))
    rng.shuffle(f)
    for u,z in enumerate([2+5*4,2+5*16]):
        j=f.index(z)
        f[u],f[j]=f[j],f[u]
    def valid(u,z):
        return (len(P[u])!=5 or len(Q[z])!=5) and all(f[x] not in B[z] for x in A[u])
    swaps=0
    for u in range(2,n):
        if valid(u,f[u]):
            continue
        start=rng.randrange(n)
        for j in range(n):
            v=(start+j)%n
            if v<=1 or v==u or v in A[u]:
                continue
            if valid(u,f[v]) and valid(v,f[u]):
                f[u],f[v]=f[v],f[u]
                swaps+=1
                break
        else:raise AssertionError('No legal exchange')
    assert all(valid(u,f[u]) for u in range(n))
    return P,Q,f,swaps
