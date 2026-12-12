"""Complete colour projection after equality contraction."""

def can_colour(n,F,L,flags,k=9):
    key=list(range(n))
    for bit,(a,b) in zip(flags,L,strict=True):
        if bit:
            x,y=key[a],key[b]
            key=[x if z==y else z for z in key]
    F=set(F)|{q for bit,q in zip(flags,L,strict=True)if not bit}
    if any(key[a]==key[b] for a,b in F):return False
    V=sorted(set(key));N={u:set()for u in V}
    for a,b in F:
        a,b=key[a],key[b];N[a].add(b);N[b].add(a)
    # Pin a maximal clique by colour permutation; growing it greedily is safe.
    C=[]
    P=set(V)
    while P:
        u=max(P,key=lambda v:(len(P&N[v]),len(N[v]),-v))
        C.append(u);P&=N[u]
    if len(C)>k:return False
    w={u:c for c,u in enumerate(C)}
    def visit(R,used):
        if not R:return True
        rows=[]
        for u in R:
            T={w[v]for v in N[u]if v in w}
            if len(T)==k:return False
            rows.append((len(T),len(N[u]&R),len(N[u]),u,T))
        _,_,_,u,T=max(rows)
        for c in range(min(used+1,k)):
            if c in T:continue
            w[u]=c
            if visit(R-{u},max(used,c+1)):return True
            del w[u]
        return False
    return visit(set(V)-w.keys(),len(w))

