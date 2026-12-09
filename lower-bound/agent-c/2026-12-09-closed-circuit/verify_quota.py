"""Solver-free quota-arm obstruction. Python 3.10+, no dependencies."""
from itertools import combinations, product

# Private K8 = six body vertices 0..5 and partner vertices 6,7.
# Pivot vertices 8,9; no pivot--partner edges.
K8 = set(combinations(range(8), 2))

def partitions(n):
    def rec(i, P):
        if i == n:
            yield tuple(tuple(A) for A in P)
            return
        for A in P:
            A.append(i)
            yield from rec(i+1, P)
            A.pop()
        P.append([i])
        yield from rec(i+1, P)
        P.pop()
    yield from rec(0, [])

def orbit(P):
    return tuple(sorted((sum(v < 6 for v in A),
                         sum(1 << (v-6) for v in A if v >= 6)) for A in P))

def cap(n):
    return 0 if n == 1 else 1 if n == 2 else 3*n-6

def k33_free(E):
    A = [0]*10
    for u,v in E:
        A[u] |= 1<<v
        A[v] |= 1<<u
    return all((A[a]&A[b]&A[c]).bit_count() < 3
               for a,b,c in combinations(range(10),3))

def profiles():
    # At least one private K8 page is connected: the complement of any
    # disconnected graph is connected. Swap pages to make it page 1.
    reps = {orbit(P): P for P in partitions(8)}
    assert len(reps) == 105
    Q, separated = set(), set()
    for P in reps.values():
        ix = {v:i for i,A in enumerate(P) for v in A}
        cross = {(a,b) for a,b in K8 if ix[a] != ix[b]}
        if len(cross)>18 or not k33_free(cross):
            continue
        max0 = sum(cap(len(A)) for A in P)
        if max0 < 10:
            continue
        touch = [sum(1 << (j-6) for j in (6,7) if ix[v]==ix[j]) for v in range(6)]
        reaches = []
        for s in range(64):
            z = 0
            for v in range(6):
                if s>>v&1:
                    z |= touch[v]
            reaches.append(z)
        for s,t in product(range(64), repeat=2):
            f0 = reaches[s] | reaches[t]<<2
            f1 = (3 if s != 63 else 0) | (12 if t != 63 else 0)
            # Such a root sees BOTH partner sites on BOTH pages. Any
            # neighbouring complete join then completes a K9.
            if any((f0>>i&3)==3 and (f1>>i&3)==3 for i in (0,2)):
                continue
            E0 = {(v,x) for x,m in ((8,s),(9,t)) for v in range(6) if m>>v&1}
            E1 = {(v,x) for x,m in ((8,s),(9,t)) for v in range(6) if not m>>v&1}
            for pe in (0,1): # page of literal pivot edge
                c0 = 0
                for A in P:
                    X = {x for v,x in E0 if v in A}
                    c0 += min(cap(len(A)), cap(len(A)+len(X))
                              - sum(v in A for v,x in E0)
                              - int(len(X)==2 and pe==0))
                X1 = {x for v,x in E1}
                c1 = min(18, cap(8+len(X1))-len(E1)-int(len(X1)==2 and pe==1))
                lo = max(28-c1, 28-(24-len(E1)-pe))
                hi = min(c0, max0, 24-len(E0)-(1-pe), 28-len(cross))
                if lo > hi:
                    continue
                forced = cross | E1 | ({(8,9)} if pe else set())
                if not k33_free(forced):
                    continue
                Q.add((f0,f1))
                # Inactive page = page 0, with partner sites disconnected.
                # All such cases must have connected private page 1.
                if (f0,f1)==(0,15) and ix[6]!=ix[7]:
                    separated.add((P,s,t,pe,lo,hi))
    Q |= {(b,a) for a,b in Q}
    assert len(Q)==32
    assert len(separated)==225
    assert all(P==((0,1,2,3,4,5),(6,),(7,)) and s.bit_count()==t.bit_count()==4
               and (pe,lo,hi)==(1,10,10) for P,s,t,pe,lo,hi in separated)
    return Q

def matching(m):
    return all((m>>i&3)!=3 for i in (0,2)) and m&5!=5 and m&10!=10

def compatible(A,B):
    for X in range(16):
        L=R=0
        for a,b in product(range(2),repeat=2):
            p=X>>(2*a+b)&1
            for x in range(2):
                if A[p]>>(2*x+a)&1: R |= 1<<(2*x+b)
                if B[p]>>(2*x+b)&1: L |= 1<<(2*x+a)
        if matching(L) and matching(R):
            yield X

def verify():
    Q=profiles()
    triples={(A,B,X) for A,B in product(Q,repeat=2) for X in compatible(A,B)}
    assert triples=={((0,15),(0,15),0),((15,0),(15,0),15)}
    # In the 225 remaining disconnected cases, active private page =
    # adjacent universal partner pair + a 6-vertex path. Two adjacent
    # pivot vertices, each with two body neighbours, must share one
    # triangular face, hence have the same adjacent body neighbours.
    # Inactive page must then contain K3,3 in each of the five cases.
    path={(i,i+1) for i in range(5)}
    for a,b in path:
        E=(set(combinations(range(6),2))-path)|{(v,x) for v in range(6)
             if v not in (a,b) for x in (8,9)}
        assert not k33_free(E)
    # Exact A ring: each partner receives at least one pivot hue in
    # nine colours; the five-cycle would need a 2-colouring.
    # Also independently check the supplied proper ten-word.
    W=[0,1,0,2,1,3,0,2,1,3,4,5,3,4,5,6,7,8,2,4,5,6,7,8,3,4,5,6,7,8,2,4,5,6,7,8,2,3,6,7,8,9]
    E={(0,1)}
    for i in range(5):
        Y=(2+2*i,3+2*i); B=range(12+6*i,18+6*i)
        E |= set(combinations(B,2))|{Y}|{tuple(sorted((v,w))) for v in B for w in (0,1,*Y)}
        Z=(2+2*((i+1)%5),3+2*((i+1)%5))
        E |= {tuple(sorted((v,w))) for v in Y for w in Z}
    assert len(E)==221 and len(W)==42 and len(set(W))==10
    assert all(W[u]!=W[v] for u,v in E)
    print('32 necessary profiles; 2 compatible pair triples; 225 separated cases all excluded.')
    print('42/221 exact ten word checked; all quota-arm cycles excluded.')

if __name__=='__main__':
    verify()
