import itertools as it
from functools import lru_cache

def edge(u,v):return min(u,v),max(u,v)

@lru_cache(None)
def polygon(a):
    if len(a)<=2:return (frozenset(),)
    O=set()
    for i in range(1,len(a)-1):
       X=a[:i+1];Y=a[i:];T={edge(a[0],a[i]),edge(a[i],a[-1]),edge(a[0],a[-1])}
       for P,Q in it.product(polygon(X),polygon(Y)):
          O.add(P|Q|T)
    return tuple(sorted(O,key=lambda z:sorted(z)))

def one_inner(B,w):
    for k in range(3,len(B)+1):
       for Q in it.combinations(range(len(B)),k):
          P=[B[j] for j in Q];S=[(j,Q[(i+1)%k]) for i,j in enumerate(Q)]
          K={edge(u,w) for u in P}|{edge(P[i],P[(i+1)%k]) for i in range(k)}
          M=[polygon(B[i:j+1] if j>i else B[i:]+B[:j+1]) for i,j in S]
          for L in it.product(*M):yield frozenset(K.union(*L))

def arcs(B,Q):
    return [B[j:k+1] if k>j else B[j:]+B[:k+1] for j,k in zip(Q,Q[1:]+Q[:1])]

def two_inner(B,x,y):
    for k in range(2,len(B)+1):
       for I in it.combinations(range(len(B)),k):
          A=arcs(B,I);star={edge(x,B[j]) for j in I};normal=[]
          for W in A:
             normal.append(tuple(R|{edge(W[0],W[-1])} for R in polygon(W)))
          for d,W in enumerate(A):
             # The second interior vertex lies in one of the sectors
             # of the spokes from x to polygon boundary neighbours.
             other=[m for i,m in enumerate(normal) if i!=d]
             for P in it.product(*other):
                U=star.union(*P)
                # As a neighbour of x, y replaces the closing chord
                # of this one sector by the two incident link edges.
                for R in polygon(W+(y,)):
                   yield frozenset(U|R|{edge(x,y)})
                if k<3 or len(W)<3:continue
                # Otherwise close the sector with the ordinary chord,
                # and triangulate the remaining polygon with y inside.
                for R in one_inner(W,y):
                   yield frozenset(U|R|{edge(W[0],W[-1])})

def maximal_disks(k,b):
    P=tuple(range(b));inside=k-b
    if inside==0:R=polygon(P)
    elif inside==1:R=one_inner(P,b)
    elif inside==2:R=two_inner(P,b,b+1)
    else:raise ValueError(inside)
    m=3*k-3-b
    return tuple(sorted({tuple(sorted(X)) for X in R if len(X)==m}))

def bits(x):
    while x:
       b=x&-x;x^=b;yield b

@lru_cache(None)
def patch_core_orders(k,r0,r1):
    assert k in (6,7,8) and 0<=r0<=r1<=2
    V=tuple(range(k));E=tuple(it.combinations(V,2));q={e:1<<i for i,e in enumerate(E)}
    M=(1<<len(E))-1
    b0=k-r0;b1=k-r1
    m0=3*k-3-b0;m1=3*k-3-b1;slack=m0+m1-len(E)
    if slack<0:return ()
    L0=maximal_disks(k,b0);L1=maximal_disks(k,b1)
    red={sum(q[e] for e in R):R for R in L0}
    assert len(L0)==len(red)
    checks=tuple((M^key,R) for key,R in sorted(red.items()))
    out=[]
    for inside in it.combinations(V[:b0],r1):
       W=tuple(v for v in V if v not in inside)
       for H in it.permutations(W[1:]):
          if H[0]>H[-1]:continue
          B=(W[0],*H,*inside)
          values={e:q[edge(B[e[0]],B[e[1]])] for e in E}
          good=None
          for Y in L1:
             mask=sum(values[e] for e in Y);base=M^mask
             if slack==0:
                a=red.get(base)
             elif slack==1:
                a=next((z for b in bits(mask) if (z:=red.get(base|b)) is not None),None)
             elif slack==2:
                a=next((z for x,y in it.combinations(bits(mask),2) if (z:=red.get(base|x|y)) is not None),None)
             else:
                a=next((R for z,R in checks if z&mask==z),None)
             if a is not None:good=(a,mask);break
          if good is None:continue
          A=good[0];A1=tuple(e for e in E if e not in A)
          assert all(q[e]&good[1] for e in A1)
          for P in (B[:b1],B[:b1][::-1]):
             out.extend((P[i:]+P[:i],inside,A,A1) for i in range(len(P)))
    assert len({(p,i) for p,i,_,_ in out})==len(out)
    return tuple(out)
