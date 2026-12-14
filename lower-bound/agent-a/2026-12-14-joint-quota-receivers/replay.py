"""Recompute planar rotations, nine-colouring, and literal comparison cuts."""
from itertools import product
from pathlib import Path
import json,sys

def faces(n,P,R):
    assert len(R)==n and all(len(row)==len(set(row)) for row in R)
    D={(u,v) for u,row in enumerate(R) for v in row}
    assert D=={(u,v) for a,b in P for u,v in ((a,b),(b,a))}
    todo=set(range(n))
    while todo:
        q=[min(todo)];todo.remove(q[0])
        for u in q:
            for v in R[u]:
                if v in todo:todo.remove(v);q.append(v)
        if len(q)==1:continue
        F={(u,v) for u in q for v in R[u]};m=len(F)//2;k=0
        while F:
            x,y=start=min(F);k+=1
            while (x,y) in F:
                F.remove((x,y));x,y=y,R[y][(R[y].index(x)-1)%len(R[y])]
            assert (x,y)==start
        assert len(q)-m+k==2

def check(path):
    d=json.loads(path.read_text())
    n,b=d['n'],d['board_n']; assert b==31 and n-b in (5,7,9)
    E=set(map(tuple,d['edges']));assert len(E)==len(d['edges']) and all(0<=a<c<n for a,c in E)
    P=[set(map(tuple,q)) for q in d['pages']]
    assert len(P)==len(d['rot'])==2 and not P[0]&P[1] and P[0]|P[1]==E
    for p,r in zip(P,d['rot']):faces(n,p,r)
    N0=[set() for _ in range(n)]
    for u,v in E:N0[u].add(v);N0[v].add(u)
    def clique(S,k):
        while len(S)>=k:
            u=min(S);S.remove(u)
            if k==1 or clique(S&N0[u],k-1):return True
        return False
    assert not clique(set(range(n)),8)
    W=d['word9'];assert len(W)==n and set(W)==set(range(9)) and all(W[u]!=W[v]for u,v in E)
    w=d['blocked_word'];assert len(w)==b and set(w)==set(range(9))
    assert all(w[u]!=w[v]for u,v in E if v<b)
    V=list(range(b,n));A=[set(range(9))-{w[u]for u in range(b)if (u,v)in E}for v in V]
    C={(u,v)for u,v in E if u>=b}
    r=(n-b-1)//2
    assert C=={q for i in range(r)for q in ((b,b+2*i+1),(b,b+2*i+2),(b+2*i+1,b+2*i+2))}
    assert all(A[2*i+1]==A[2*i+2] and len(A[2*i+1])==2 for i in range(r))
    assert A[0] <= set().union(*(A[2*i+1]for i in range(r)))
    N=lambda Q:sum(all(w2[u-b]!=w2[v-b]for u,v in Q)for w2 in product(*A))
    assert not N(C) and all(N(C-{q}) for q in C)
    print(path.name,n,len(E),list(map(len,P)),'lists',list(map(sorted,A)),'one-edge replays',[N(C-{q})for q in sorted(C)])

if __name__=='__main__':
    for name in sys.argv[1:]:check(Path(name))
