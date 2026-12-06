"""Literal colourings for every single-deletion orbit in the edge-critical case."""
import itertools as it

def color(r,q,kind):
    m=2*r+1;t=q*r+1
    G=[list(range(i*t,(i+1)*t)) for i in range(m)]
    E={tuple(sorted((u,v))) for i in range(m) for A in (G[i],) for u,v in it.combinations(A,2)}
    E.update(tuple(sorted((u,v))) for i in range(m) for u in G[i] for v in G[(i+1)%m])
    P=[A.copy() for A in G];R=[[] for _ in range(q*m+2)]
    if kind=="internal":
        assert t>=2;z=P[0].pop();gone=(P[0][-1],z)
    else:
        gone=(P[0][-1],P[1][-1])
    for j in range(q*m):
        for k in range(r):R[j].append(P[(j+2*k)%m].pop(0))
    if kind=="internal":
        row=next(A for A in R[:-2] if gone[0] in A);row.append(z)
        R[-2].extend(P[i].pop() for i in range(1,m,2))
    else:
        R[-2].extend(P[i].pop() for i in [0,1,*range(3,m,2)])
    R[-1].extend(P[i].pop() for i in range(2,m,2))
    assert not any(P) and set(it.chain.from_iterable(R))==set(range(m*t)) and sum(map(len,R))==m*t
    assert gone in E and all(tuple(sorted(e)) not in E-{gone} for A in R for e in it.combinations(A,2))
    return gone,R

if __name__=='__main__':
    for r in range(2,11):
        for q in range(3):
            color(r,q,'external')
            if q:color(r,q,'internal')
    print('45 literal orbit colourings verified')
    for k in ('internal','external'):
        e,C=color(3,1,k);print(k,e);print(C)
