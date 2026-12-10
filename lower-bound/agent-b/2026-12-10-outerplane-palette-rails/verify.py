"""Check two-outerplane palette blocks and bypass profiles. Python standard library only."""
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

def cone(d,key='cones'):
    n=d['n'];P=[es(a)for a in d['outer_pages']]
    assert len(P)==2 and not P[0]&P[1]
    S={e(i,n)for i in range(n)}
    for p,q,r in zip(P,d[key],d['cone_rot']):
        assert es(q)==p|S
        plane(n+1,p|S,r)
    return P,set.union(*P)

def seen(E,a,c,b):
    W={a}
    while True:
        if c in W:return True
        Q=W|{t for x,y in E for u,t in [(x,y),(y,x)]if u in W and t!=b}
        if Q==W:return False
        W=Q

def main():
    D=json.loads((Path(__file__).parent/'certificate.json').read_text())
    docks=[];banks=[]
    for d in D['docks']:
        P,E=cone(d);n=d['n'];word(n,E,d['word6'],6)
        C=d['core'];R=d['rim'];U=d['ports'];Q={e(*p)for p in zip(R,R[1:]+R[:1])}
        assert len(C)==3 and len(R)==5 and E==K(C)|Q|{e(a,b)for a,b in product(C+U,R)}|{e(u,v)for u,T in zip(U,d['added'])for v in T}
        # The K3 and odd rim need six, disjoint. The reader sees the
        # entire rim and only the listed names of the old K3.
        if U:
            p=U[0];docks.append((n,len(E),len(set(C)-set(d['added'][0]))))
    for d in D['banks']:
        _,E=cone(d);n=d['n'];word(n,E,d['word6'],6)
        C=d['core'];U=d['ports'];P=es(d['port_edges'])
        assert E==K(C)|{e(a,b)for a,b in product(C,U)}|P
        if d['shape'].startswith('K4-P'):
            assert len(C)==4 and P=={e(x,y)for x,y in zip(U,U[1:])}
        elif d['shape'].startswith('K3-'):
            assert len(C)==3 and P=={e(x,y)for x,y in zip(U[::2],U[1::2])}
        else:
            assert len(C)==2
            x,y,z,w,u,v,t=U
            assert P=={e(x,y),e(z,w),e(u,v),e(v,t),e(u,w),e(t,y)}|{e(i,j)for i,j in product({x,z},{u,v,t})}
            count=0
            for X,Y,Z,W in product(range(4),repeat=4):
                if X==Y or Z==W:continue
                B={x:X,y:Y,z:Z,w:W}
                L=[set(range(4))-{B[j]for j in B if e(i,j)in P}for i in (u,v,t)]
                q=any(a!=b and b!=c for a,b,c in product(*L))
                assert q==bool({X,Y}&{Z,W})
                count+=q
            assert count==120
        banks.append((d['shape'],n,len(E)))
    for d in D['bypasses']:
        P,E=cone(d,'cone_pages');a,b,c=d['roles']
        assert E==K(range(7))-{e(a,c)}
        assert list(map(lambda p:seen(p,a,c,b),P))==d['bypass']
    assert {tuple(d['bypass'])for d in D['bypasses']}==set(product((False,True),repeat=2))
    print('Verified outerplane six-colour docks',docks, 'plus banks',banks,'and four actual bypass modes.')
if __name__=='__main__':main()
