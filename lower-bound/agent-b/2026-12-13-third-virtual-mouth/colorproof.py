"""Independently checkable exhaustive proper-colouring search, no dependencies."""
def decision(n,E,k,seed=()):
    N=[0]*n
    for u,v in E:
        if u==v:return None,0
        N[u]|=1<<v; N[v]|=1<<u
    assert len(seed)<=k and len(set(seed))==len(seed)
    assert all(N[u]>>v&1 for i,u in enumerate(seed) for v in seed[:i])
    T=[0]*k
    w=[-1]*n
    left=(1<<n)-1
    for i,u in enumerate(seed):
        T[i]=1<<u;w[u]=i;left^=1<<u
    ct=0
    def visit(left,used):
        nonlocal ct
        ct+=1
        if not left:return True
        P=left;options=None;best=None;u0=None
        while P:
            q=P&-P;u=q.bit_length()-1;P^=q
            ban=sum((1<<j)for j in range(used) if N[u]&T[j])
            if ban.bit_count()==k:return False
            cand=(ban.bit_count(),(N[u]&left).bit_count(),N[u].bit_count())
            if best is None or cand>best:
                best=cand;u0=u;options=((1<<min(used+1,k))-1)^ban
        q=1<<u0
        while options:
            x=options&-options;i=x.bit_length()-1;options^=x
            w[u0]=i;T[i]|=q
            if visit(left^q,max(used,i+1)):return True
            T[i]^=q
        w[u0]=-1
        return False
    return (w if visit(left,len(seed))else None),ct
def fold(E,n,a,b):
    if a>b:a,b=b,a
    f=lambda u:(a if u==b else u-(u>b))
    return {tuple(sorted((f(u),f(v)))) for u,v in E}
