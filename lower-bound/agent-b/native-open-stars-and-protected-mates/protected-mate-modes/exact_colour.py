"""Small portable exact colour finder using saturation branching."""
from functools import lru_cache

def coloring(V,E,k):
    V=sorted(V);n=len(V);I={u:i for i,u in enumerate(V)}
    A=[0]*n
    for u,v in E:
        if u in I and v in I:
            a,b=I[u],I[v];A[a]|=1<<b;A[b]|=1<<a
    def indices(M):
        while M:
            e=M&-M;M^=e;yield e.bit_length()-1
    @lru_cache(None)
    def go(M,classes):
        if not M:return classes
        u=max(indices(M),key=lambda u:(sum(bool(s&A[u])for s in classes),(M&A[u]).bit_count(),A[u].bit_count(),-u))
        e=1<<u;L=[]
        for i,c in enumerate(classes):
            if not c&A[u]:
                K=tuple(sorted(classes[:i]+classes[i+1:]+(c|e,)))
                if K not in L:L.append(K)
        if len(classes)<k:L.append(tuple(sorted(classes+(e,))))
        for q in L:
            h=go(M^e,q)
            if h is not None:return h
        return None
    answer=go((1<<n)-1,())
    return None if answer is None else {V[u]:c for c,m in enumerate(answer)for u in indices(m)}
