"""Page 9 test with integer arithmetic. Each entry of a face table holds
the two vertices opposite the directed edge in its two facial triangles.
For these examples every triangle of each separate layer is a face.
"""
from moves import simple_faces

def bounds(G,rows,x):
    d=len(G[x])
    s=sum(map(len,rows[x]))
    assert len(rows[x])==2 and set.union(*map(set,rows[x]))==G[x]
    j=s-d
    k=c=0
    for row in rows[x]:
        for y,(a,b) in row.items():
            c+=int(b in G[a])
            k+=int(b in G[a] or len(G[y])>=13)
    for m in range(d-10):
        t=2*(d-m-11)
        B=t+j if t else 0
        R=m+t+j
        L=max(-2*B,s-3*R-k-2*B,(2*(s-3*R-c)+2)//3-2*B)
        yield (m,m+t,L)

def score_test(G,rows,p):
    strict=set()
    weak=set()
    for x in range(len(G)):
        for y in G[x]:
            assert p.get((x,y),0)==-p.get((y,x),0)
        amounts=sorted([p.get((x,y),0) for y in G[x]],reverse=True)
        for m,n,bound in bounds(G,rows,x):
            worst=bound+sum(amounts)-sum(max(0,z) for z in amounts[:n])
            if worst<0 or m and worst==0:
                weak.add(x)
            if m==0 and worst>0:
                strict.add(x)
    return strict,weak

def flipped(P,Q):
    x,y,a,b=12,47,46,147
    assert y in P[x] and P[x]&P[y]=={a,b} and b not in P[a] and b in Q[a]
    assert all(not (q&p) for p,q in zip(P,Q))
    P=[set(t) for t in P]
    P[x].remove(y);P[y].remove(x)
    P[a].add(b);P[b].add(a)
    rows=list(zip(simple_faces(P),simple_faces(Q)))
    G=[p|q for p,q in zip(P,Q)]
    assert min(map(len,G))==11
    p={}
    for z in (a,b):
        low=sorted(t for t in G[z] if len(G[t])==11)
        assert len(low)>=4 and next(bounds(G,rows,z))[2]==-2
        for t in low[:4]:
            p[z,t]=1
            p[t,z]=-1
    strict,weak=score_test(G,rows,p)
    assert strict and not weak
    print("One shared edge. Transfers verified, strict at",len(strict),"sites.")

def obstruction(P,Q):
    from fractions import Fraction
    G=[p|q for p,q in zip(P,Q)]
    rows=list(zip(simple_faces(P),simple_faces(Q)))
    sums={d:sum(next(bounds(G,rows,x))[2] for x in range(len(G)) if len(G[x])==d)
          for d in [11,12,13]}
    assert sums=={11:1515,12:74,13:-1172}
    z=sum(Fraction(sums[d]*d,22-d) for d in sums)
    assert z==Fraction(-4009,45)
    print("642-vertex obstruction to the page 9 test. Degree subtotals",sums,"weighted sum",z)
