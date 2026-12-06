"""Solve colour extension inside a disjoint two-colour switch pack by parity."""
import itertools
from kempe_matching_bound import audit

def prepare(n,E,c,M):
    G=[set() for _ in range(n)]
    for u,v in E:G[u].add(v);G[v].add(u)
    colour_group={};group=[];component=[None]*n
    assert len(set(itertools.chain.from_iterable(M)))==2*len(M)
    for a,b in M:
        colour_group[a]=colour_group[b]=len(group);D=[]
        V={i for i in range(n) if c[i] in (a,b)}
        while V:
            v=min(V);V.remove(v);Q=[v]
            for u in Q:
                for w in sorted(G[u]&V):V.remove(w);Q.append(w)
            for u in Q:component[u]=len(D)
            D.append(Q)
        group.append((a,b,D))
    return c,colour_group,component,group

def solve(W,F):
    c,idx,comp,groups=W;A=[[[] for _ in D] for a,b,D in groups]
    for u,v in F:
        p,q=c[u],c[v];g=idx.get(p)
        if g is None:
            if p==q:return
            continue
        if idx.get(q)!=g:continue
        x,y=comp[u],comp[v];d=int(p==q)
        if x==y:
            if d:return
        else:
            M=A[g];M[x].append((y,d));M[y].append((x,d))
    out=c.copy()
    for (a,b,D),G in zip(groups,A):
        labels={}
        for j,L in enumerate(G):
            if j in labels:continue
            labels[j]=0;Q=[j]
            for u in Q:
                for v,d in G[u]:
                    k=labels[u]^d
                    if v in labels:
                        if labels[v]!=k:return
                    else:
                        labels[v]=k;Q.append(v)
        for j,val in labels.items():
            if val:
                for u in D[j]:out[u]=b if c[u]==a else a
    assert all(out[u]!=out[v] for u,v in F)
    return out

def automatic(n,E,c):
    Q=sorted(set(c));I={v:i for i,v in enumerate(Q)}
    d=audit(n,E,[I[v] for v in c],len(Q))
    return prepare(n,E,c,[(Q[u],Q[v]) for u,v,_ in d['pack']])

def controls():
    import random
    r=random.Random(260612);trials=0
    for q in range(56):
      k=4;n=r.randrange(6,11);c=list(range(k))+[r.randrange(k) for _ in range(n-k)]
      E={(u,v) for u,v in itertools.combinations(range(n),2) if c[u]!=c[v] and r.randrange(3)==0}
      D=automatic(n,E,c);_,_,_,G=D
      sets=[(a,b,Q) for a,b,C in G for Q in C]
      colors=[]
      for T in range(1<<len(sets)):
       X=c.copy()
       for j,(a,b,Q) in enumerate(sets):
        if (T>>j)&1:
         for u in Q:X[u]=b if X[u]==a else a
       assert all(X[u]!=X[v] for u,v in E)
       colors.append(X)
      P=set(itertools.combinations(range(n),2))-E
      for j in range(34):
       W=set(r.sample(sorted(P),r.randrange(len(P)+1)))
       X=solve(D,W)
       assert (X is not None)==any(all(y[u]!=y[v] for u,v in W) for y in colors)
       if X is not None:assert all(X[u]!=X[v] for u,v in W|E)
       trials+=1
    print('verified',trials,'parity cases against explicit enumeration')
if __name__=='__main__':controls()
