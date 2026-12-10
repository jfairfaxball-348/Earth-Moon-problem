from itertools import combinations
from pathlib import Path
import json

def e(x,y):return tuple(sorted((x,y)))
def K(V):return set(combinations(sorted(V),2))
def triangulate(L):
    if len(L)<=2:
        yield [],set()
        return
    a,b=L[0],L[-1]
    for j,v in enumerate(L[1:-1],1):
        for T,P in triangulate(L[:j+1]):
            for S,Q in triangulate(L[j:]):
                triangle=(a,v,b)
                yield T+S+[triangle],P|Q|K(triangle)
def charts():
    hit=set()
    for T,P in triangulate(list(range(7))):
        for j in range(1,len(T)+1):
            for fs in combinations(T,j):
                edges=[f for face in fs for f in K(face)]
                rim={f for f in edges if edges.count(f)==1}
                V={u for f in rim for u in f}
                if len(rim)!=j+2 or len(rim)!=len(V):
                    continue
                q=(P-(set(edges)-rim))|{(v,7)for v in V}
                assert len(q)==14
                hit.add(tuple(sorted(q)))
    return sorted(hit)

def kuratowski(F):
    assert len(F)==len(set(F))
    F=set(F)
    while True:
        V={x for e in F for x in e}
        v=next((u for u in V if sum(u in g for g in F)==2),None)
        if v is None:break
        X=[f for f in F if v in f]
        a,b=sorted(set(X[0]+X[1])-{v})
        assert (a,b)not in F
        F=(F-set(X))|{(a,b)}
    V={u for f in F for u in f}
    if len(V)==5 and F==K(V):return
    assert len(V)==6 and len(F)==9
    a=min(V);B={u if v==a else v for u,v in F if a in (u,v)}
    assert len(B)==3 and F=={e(u,v)for u in B for v in V-B}

def odd_chart(r):
    assert r>=3 and r%2
    P=set();W={0:0,1:1}
    for i in range(r):
        x,y=2+8*i,3+8*i;Z=range(x,x+8)
        B=(x,y,0,1)
        P|=K([0,1,*Z])-{e(0,x),e(1,y)}
        a,b=(0,2)if i%2==0 else (2,1)
        if i==r-1:a,b=3,4
        W.update({x:a,y:b})
        W.update(zip(range(x+2,x+8),sorted(set(range(10))-{W[u]for u in B})))
        j=(i+1)%r
        P.update([e(x,2+8*j),e(y,3+8*j)])
    assert len(W)==2+8*r and len(P)==1+44*r
    assert len(set(W.values()))==10 and all(W[u]!=W[v]for u,v in P)
    return len(W),len(P)

if __name__=='__main__':
    Q=charts()
    C=json.loads(Path(__file__).with_name('obstructions.json').read_text())
    assert len(Q)==len(C)==330
    for q,j in zip(Q,C):
        E=list(map(tuple,j))
        assert set(E)<=K(range(8))-set(q)
        kuratowski(E)
    print(len(Q),'near-outerplanar K8 candidates, every complement nonplanar')
    for r in (3,5,7,9):
        print('exact-ten abstract parity target',r,*odd_chart(r))

    from rotation import rotation
    Z=json.loads(Path(__file__).with_name('native-wheels.json').read_text())
    P=[set(map(tuple,p))for p in Z['tile']]
    assert not P[0]&P[1]
    assert P[0]|P[1]==K(range(10))-{(0,2),(1,3),(4,5),(6,7)}
    def reached(E,u,ban):
        W={u};Q=[u]
        for a in Q:
            for f in E:
                if a in f:
                    x=f[1]if f[0]==a else f[0]
                    if x!=ban and x not in W:W.add(x);Q.append(x)
        return W
    assert (0,1)in P[0] and (1,2)in P[0] and (0,3)in P[1]
    assert 2 not in reached(P[0],0,1) and 3 not in reached(P[1],1,0)
    for D in Z['wheels']:
        r=D['r'];n=D['n'];Q=[set(map(tuple,q))for q in D['phases']];E=set.union(*Q)
        assert not Q[0]&Q[1] and n==8*r+2 and len(E)==42*r+1
        for R,q in zip(D['rot'],Q):
            assert len(R)==n
            rotation(R,q)
        C=[set(),set()];F=[]
        for i in range(r):
            M={u:u if u<2 else u+8*i for u in range(10)}
            for h in (0,1):
                C[h]|={e(M[u],M[v])for u,v in P[h]}
                C[h].add(e(M[2+h],2+h+8*((i+1)%r)))
            F.extend([(M[4],M[5]),(M[6],M[7])])
        assert C==Q and F==list(map(tuple,D['escapes']))
        seq=range(1,1<<(2*r)) if r<=5 else [1<<i for i in range(2*r)]
        for mask in seq:
            j=next(i for i in range(r)if mask>>(2*i)&3)
            W={0:0,1:1}
            for i in range(r):
                d=(i-j-1)%r
                a,b=(3,4)if i==j else ((0,2)if d%2==0 else (2,1))
                W[2+8*i]=a;W[3+8*i]=b
                avail=iter(sorted(set(range(9))-{0,1,a,b}))
                for k in (4,6):
                    W[k+8*i]=next(avail)
                    W[k+1+8*i]=W[k+8*i]if mask>>(2*i+(k-4)//2)&1 else next(avail)
                for k in (8,9):W[k+8*i]=next(avail)
            assert all(W[u]!=W[v]for u,v in E)
            assert sum((W[u]==W[v])<<i for i,(u,v)in enumerate(F))==mask
        print('native two-pole wheel',r,n,list(map(len,Q)),(1<<(2*r))-1,'exact nonzero escape masks')
