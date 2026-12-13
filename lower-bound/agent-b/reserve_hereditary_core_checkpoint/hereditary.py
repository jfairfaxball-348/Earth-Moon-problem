"""Return an explicit induced Euler obstruction, or None after exhaustive seeded max flow."""
from itertools import combinations
from collections import deque

def violating_subset(n,edges,*,seeds=None,p=6,b=12):
    """Decide e(S)>p*|S|-b for >=3 vertices if seeds is omitted.
    With a seed list, restrict S to contain at least one listed triple.
    Use p=4,b=8 on any known triangle-free subgraph.
    """
    E=sorted({tuple(sorted(e))for e in edges})
    assert all(0<=u<v<n for u,v in E)
    if n<3:return None
    m=len(E);s=n+m;t=s+1;inf=m+p*n+b+1
    def flow(seed):
        A=[[]for _ in range(t+1)]
        def add(u,v,c):
            A[u].append([v,c,len(A[v])]);A[v].append([u,0,len(A[u])-1])
        for u in range(n):add(u,t,p)
        for i,(u,v) in enumerate(E):
            w=n+i;add(s,w,1);add(w,u,inf);add(w,v,inf)
        for u in seed:add(s,u,inf)
        f=0
        while True:
            L=[-1]*(t+1);L[s]=0;Q=[s]
            for u in Q:
                for v,c,r in A[u]:
                    if c>0 and L[v]<0:L[v]=L[u]+1;Q.append(v)
            if L[t]<0:return f,{u for u in range(n)if L[u]>=0}
            I=[0]*(t+1)
            def dfs(u,g):
                if u==t:return g
                while I[u]<len(A[u]):
                    v,c,r=A[u][I[u]]
                    if c and L[v]==L[u]+1:
                        q=dfs(v,min(g,c))
                        if q:
                            A[u][I[u]][1]-=q;A[v][r][1]+=q;return q
                    I[u]+=1
                return 0
            while (q:=dfs(s,inf)):f+=q
    if seeds is None:
        d=[0]*n
        for a,z in E:d[a]+=1;d[z]+=1
        seeds=combinations(sorted(range(n),key=lambda u:-d[u]),3)
    for R in seeds:
        R=set(R);assert len(R)==3 and all(0<=u<n for u in R)
        q,X=flow(R)
        if q<m+b:
            z=sum(u in X and v in X for u,v in E)
            assert R<=X and q==m-z+p*len(X) and z>p*len(X)-b
            return tuple(sorted(X)),z
    return None
if __name__=='__main__':
    assert violating_subset(10,combinations(range(10),2)) is None
    A=[(u,v)for u,v in combinations(range(12),2)if u<11]
    x=violating_subset(12,A)
    assert x is not None
    print('Click-through labelled obstruction:',x)
