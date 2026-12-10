"""Balance the actual reserved-edge core before optimizing any colour route."""
from collections import deque

def peel(n,E,k=9):
    N=[set()for _ in range(n)]
    for u,v in E:N[u].add(v);N[v].add(u)
    d=list(map(len,N));S=set(range(n));L=deque(u for u in range(n)if d[u]<k);dead=[]
    while L:
        u=L.popleft()
        if u not in S:continue
        S.remove(u);dead.append(u)
        for v in N[u]&S:
            d[v]-=1
            if d[v]==k-1:L.append(v)
    return S,dead,N

def extend_escape(n,E,p,w):
    """If the core misses an endpoint, lift w from the core greedily."""
    S,dead,N=peel(n,E)
    if set(p)<=S:return None
    z=[w[u]if u in S else None for u in range(n)]
    assert all(z[a]!=z[b]for a,b in E if a in S and b in S)
    for v in reversed(dead):
        x={z[u]for u in N[v]}
        a=next(c for c in range(9)if c not in x)
        z[v]=a
    assert all(z[a]!=z[b]for a,b in E)
    return z
