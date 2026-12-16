"""Compact exact single-link ordering constraints for a directed triangular face model."""
from itertools import combinations

def extend(graph,triangles,edge_id,face_id,top):
    """IDs one-based. Returns (new top, CNF clauses). Triangle darts follow cyclic order."""
    n=max(max(e)for e in graph)+1
    N=[[]for _ in range(n)]
    for a,b in graph:N[a].append(b);N[b].append(a)
    for L in N:L.sort()
    key=lambda a,b:(a,b)if a<b else (b,a)
    C=[];order={}
    for v,L in enumerate(N):
        for a,b in combinations(L,2):
            top+=1;order[v,a,b]=top
        for a,b,c in combinations(L,3):
            x,y,z=order[v,a,b],order[v,b,c],order[v,a,c]
            C.extend(([-x,-y,z],[x,y,-z]))
    def before(v,a,b):
        a,b=key(a,b)
        return order[v,a,b]
    for T in triangles:
        assert len(set(T))==len(T)==3
        z=face_id[T]
        for a,v,b in zip(T[-1:]+T[:-1],T,T[1:]+T[:1]):
            k=before(v,a,b)*(1 if a<b else -1)
            for x in N[v]:
                if x>=b:break
                C.append([-z,k,-edge_id[key(v,x)]])
    return top,C

def assignment(graph,rot,top):
    """Canonical satisfying order values for a literal set of rotations."""
    n=len(rot);N=[[]for _ in range(n)];J=set()
    for a,b in graph:N[a].append(b);N[b].append(a)
    for v,L in enumerate(N):
        active=list(rot[v]);off=set(L)-set(active)
        if active:
            k=active.index(min(active));active=active[k:]+active[:k]
        rank={a:i for i,a in enumerate(active+sorted(off))}
        for a,b in combinations(sorted(L),2):
            top+=1
            if rank[a]<rank[b]:J.add(top)
    return J

def connected(graph,edge_id,top,root=0):
    """Require a spanning rooted tree ordered by a shared total precedence."""
    n=max(max(e)for e in graph)+1;N=[[]for _ in range(n)];C=[];order={}
    for a,b in graph:N[a].append(b);N[b].append(a)
    for a,b in combinations(range(n),2):
        top+=1;order[a,b]=top
    for a,b,c in combinations(range(n),3):
        x,y,z=order[a,b],order[b,c],order[a,c]
        C.extend(([-x,-y,z],[x,y,-z]))
    for a,L in enumerate(N):
        if a==root:continue
        S=[]
        for b in L:
            t=(a,b)if a<b else(b,a);top+=1;S.append(top)
            C.extend(([-top,edge_id[t]],[-top,order[t]*(1 if b<a else -1)]))
        C.append(S)
        # This exact page is a spanning triangulation, so all vertices have degree >=3.
        for e1,e2 in combinations(L,2):
            C.append([edge_id[tuple(sorted((a,b)))]for b in L if b not in (e1,e2)])
    return top,C

def connect_pinned(graph,edge_id,pinned,top,root=0):
    """Require connectivity after contracting already-present edges."""
    n=max(max(e)for e in graph)+1;U=list(range(n));C=[]
    def rep(a):
        while U[a]!=a:a=U[a]
        return a
    for a,b in pinned:U[rep(a)]=rep(b)
    R=sorted({rep(a)for a in range(n)});idx={a:i for i,a in enumerate(R)}
    v=[idx[rep(a)]for a in range(n)]
    order={};links={}
    for a,b in combinations(range(len(R)),2):
        top+=1;order[a,b]=top
    for a,b,c in combinations(range(len(R)),3):
        x,y,z=order[a,b],order[b,c],order[a,c]
        C.extend(([-x,-y,z],[x,y,-z]))
    for e in graph:
        a,b=sorted(v[u]for u in e)
        if a!=b:links.setdefault((a,b),[]).append(edge_id[e])
    parent=[[]for a in R]
    for (a,b),L in sorted(links.items()):
        for g,h in [(a,b),(b,a)]:
            if g==v[root]:continue
            top+=1;parent[g].append(top)
            C.extend(([-top,*L],[-top,order[a,b]*(1 if h<g else -1)]))
    C.extend(z for a,z in enumerate(parent)if a!=v[root])
    return top,C,v
