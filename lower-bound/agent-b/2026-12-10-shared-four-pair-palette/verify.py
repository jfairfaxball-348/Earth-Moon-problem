"""Check native four-pair banks and distributed pair intersection. Python standard library only."""
from itertools import combinations,product
from pathlib import Path
import json

def e(u,v):
    return tuple(sorted((u,v)))

def plane(n,page,rotation):
    assert len(rotation)==n
    assert all(len(x)==len(set(x))for x in rotation)
    darts={(v,u)for v,ns in enumerate(rotation)for u in ns}
    assert len(darts)==2*len(page) and darts=={d for u,v in page for d in ((u,v),(v,u))}
    todo=set(range(n))
    while todo:
        seed=min(todo);W={seed};stack=[seed]
        while stack:
            for v in rotation[stack.pop()]:
                if v not in W:W.add(v);stack.append(v)
        todo-=W
        if len(W)==1:continue
        L={(u,v)for u,v in darts if u in W}
        m=len(L)//2;f=0
        while L:
            start=min(L);u,v=start
            while True:
                L.remove((u,v));q=rotation[v]
                u,v=v,q[(q.index(u)-1)%len(q)]
                if (u,v)==start:break
            f+=1
        assert len(W)-m+f==2


def K(Q):return set(combinations(sorted(Q),2))
def es(E):return set(map(tuple,E))

def graph(d):
    n=d['n'];P=[es(p)for p in d['pages']]
    assert len(P)==2 and not P[0]&P[1]
    assert all(0<=u<v<n for E in P for u,v in E)
    for p,r in zip(P,d['rot']):plane(n,p,r)
    return P,set.union(*P)

def word(n,E,w,k):
    assert len(w)==n and all(type(x)is int and 0<=x<k for x in w)
    assert all(w[u]!=w[v]for u,v in E)

def main():
    D=json.loads((Path(__file__).parent/'certificate.json').read_text())
    receipts=[]
    for d in D['matching']:
        _,E=graph(d);n=d['n'];C=set(d['body']);R=d['pairs'];U={x for f in R for x in f}
        assert len(C)==6 and len(U)==2*len(R) and C|U==set(range(n)) and not C&U
        P={e(*r)for r in R}|es(d.get('links',[]))
        assert E==K(C)|P|{e(x,y)for x,y in product(C,U)}
        word(n,E,d['word8'],8)
        receipts.append((n,len(E)))
    d=D['distributed'];_,E=graph(d);n=d['n'];C=set(d['body']);T=set(range(n))-C
    (x,y),(z,w)=d['pairs'];u,v,t=d['private']
    assert n==12 and len(E)==57 and len(C)==5 and T=={x,y,z,w,u,v,t}
    Q={e(x,y),e(z,w),e(u,v),e(v,t),e(u,w),e(t,y)}|{e(i,j)for i,j in product({x,z},{u,v,t})}
    assert E==K(C)|{e(i,j)for i,j in product(C,T)}|Q
    count=0
    for X,Y,Z,W in product(range(4),repeat=4):
        if X==Y or Z==W:continue
        D0={x:X,y:Y,z:Z,w:W}
        choices=[{0,1,2,3}-{D0[j]for j in D0 if e(i,j)in Q}for i in [u,v,t]]
        feasible=any(a!=b and b!=c for a,b,c in product(*choices))
        assert feasible==bool({X,Y}&{Z,W})
        count+=feasible
    assert count==120
    word(n,E,d['word8'],8)
    print('Verified matching controls',receipts,'and distributed 12/57 Hall gate with 120 exact ordered relations.')
if __name__=='__main__':main()
