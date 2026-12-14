"""Replay both two-reader fibre cuts without a SAT or planarity dependency."""
from itertools import product
from pathlib import Path
import json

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

def valid(d):
    n=d['n'];E=set(map(tuple,d['edges']))
    P=[set(map(tuple,p))for p in d['pages']]
    assert d['status']=='CONTROL' and len(E)==len(d['edges'])
    assert all(0<=a<b<n for a,b in E)
    assert len(P)==len(d['rot'])==2 and not P[0]&P[1] and P[0]|P[1]==E
    for p,r in zip(P,d['rot']):faces(n,p,r)
    w=d['word9'];assert len(w)==n and set(w)==set(range(9)) and all(w[a]!=w[b]for a,b in E)
    return E,P

def independent(E,n):
    N=[set()for _ in range(n)]
    for u,v in E:N[u].add(v);N[v].add(u)
    def clique(S,k):
        while len(S)>=k:
            a=min(S);S.remove(a)
            if k==1 or clique(S&N[a],k-1):return True
        return False
    assert not clique(set(range(n)),8)

def check(d,expected):
    base=d['base'];B,Q=valid(base);E,P=valid(d)
    n=base['n']
    assert n==35 and d['n']==37 and d['removed'] is None
    S,T=map(set,d['sets'])
    assert len(S)==len(T)==8 and min(S|T)>=0 and max(S|T)<31 and S!=T
    assert E==B|{(u,n)for u in S}|{(u,n+1)for u in T}|{(n,n+1)}
    assert all(q<=p for q,p in zip(Q,P))
    independent(E,37)
    w=d['blocked'];assert len(w)==31 and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in B if v<31)
    L=[set(range(9))-{w[u]for u in range(31)if (u,v)in B}for v in range(31,n)]
    C=[(u-31,v-31)for u,v in B if u>=31]
    M=[z for z in product(*L)if all(z[u]!=z[v]for u,v in C)]
    assert len(M)==expected
    A=set(range(9))-{w[u]for u in S}
    B=set(range(9))-{w[u]for u in T}
    assert A==B and len(A)==1
    assert sum(a!=b for a,b in product(A,B))==0
    assert sum(len(A)*len(B) for _ in M)==expected # deletion of bridge restores full fibre
    print(37,len(E),list(map(len,P)),expected,'old extensions; missing hue',min(A),'all eliminated by comparison')

if __name__=='__main__':
    data=json.loads(Path(__file__).with_name('native-bridges.json').read_text())
    assert len(data)==2
    for d,k in zip(data,(29,104)): check(d,k)
