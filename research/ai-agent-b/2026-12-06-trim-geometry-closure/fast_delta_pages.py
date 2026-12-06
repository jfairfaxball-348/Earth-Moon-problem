"""Update clique and common-neighbour rosters only where literal fills change them."""
import itertools as it
from functools import lru_cache
from fast_fixed_faces import host

def bit_indices(B):
    while B:
        b=B&-B;B^=b;yield b.bit_length()-1

@lru_cache(maxsize=24)
def base(n,E):
    N,C3,C4,C5=host(n,E)
    H=tuple(sum(1<<u for u in Q) for Q in N)
    triples={}
    for u,v,w in it.combinations(range(n),3):
        z=H[u]&H[v]&H[w]
        if z.bit_count()>=3:triples[u,v,w]=z
    return H,(C3,C4,C5),triples

@lru_cache(maxsize=80)
def structural(n,E,X):
    H,cl,old=base(n,E)
    if not X:
        return [set(bit_indices(z)) for z in H],cl,tuple(sorted((a,tuple(bit_indices(b))) for a,b in old.items()))
    assert all(e not in E for e in X)
    N=list(H)
    for u,v in X:N[u]|=1<<v;N[v]|=1<<u
    C=[set(Y) for Y in cl]
    for u,v in X:
        W=list(bit_indices(N[u]&N[v]))
        for k in range(1,4):
            for F in it.combinations(W,k):
                if all(N[a]>>b&1 for a,b in it.combinations(F,2)):
                    C[k-1].add(tuple(sorted((u,v,*F))))
    marked=set()
    for x,y in X:
        for u,v in ((x,y),(y,x)):
            W=[w for w in bit_indices(N[v]) if w!=u]
            for a,b in it.combinations(W,2):marked.add(tuple(sorted((u,a,b))))
    R=old.copy()
    for a,b,c in marked:
        z=N[a]&N[b]&N[c]
        if z.bit_count()>=3:R[a,b,c]=z
    return [set(bit_indices(z)) for z in N],tuple(tuple(sorted(B)) for B in C),tuple(sorted((a,tuple(bit_indices(b))) for a,b in R.items()))
