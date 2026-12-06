"""Exact cycle palette recurrence and the complete candidate order table."""
import collections,itertools as it,random

def rotate(X,i):return X[i:]+X[:i]
def canon(X):return min(rotate(Y,i) for Y in (X,X[::-1]) for i in range(len(X)))

def weighted(W):
    n=len(W);r=n//2
    K=max(max(W[i]+W[(i+1)%n] for i in range(n)),(sum(W)+r-1)//r)
    def colour(V,k):
        assert sum(V)<=r*k and all(V[i]+V[(i+1)%n]<=k for i in range(n))
        if 0 in V:
            a=V.index(0);C=[set() for _ in V]
            for j in range(a+1,a+n):
                i=j%n;C[i]=set(sorted(set(range(k))-C[(i-1)%n])[:V[i]])
            return C
        e=next(i for i in range(n) if V[i]+V[(i+1)%n]<k)
        T={(e+2+2*j)%n for j in range(r)}
        assert len(T)==r and not any((i+1)%n in T for i in T)
        C=colour([a-(i in T) for i,a in enumerate(V)],k-1)
        for i in T:C[i].add(k-1)
        return C
    P=colour(list(W),K)
    assert list(map(len,P))==list(W) and all(not P[i]&P[(i+1)%n] for i in range(n))
    return K

def main():
    C=set()
    for w in it.product(range(1,8),repeat=5):
        if sum(w)<19 or max(w[i]+w[(i+1)%5] for i in range(5))>8:continue
        C.add(canon(w))
    assert C=={(3,3,5,3,5),(3,4,4,3,5),(3,4,4,4,4),(4,4,4,4,4)}
    for w in [*sorted(C),(4,)*7]:
        N=sum(w);m=len(w);e=sum(w[i]*w[(i+1)%m] for i in range(m))
        assert weighted(w)==10 and e>4*N-8
        print(w,N,e,4*N-8)
    q=random.Random(20261206);T=collections.Counter()
    for r in range(2,8):
        for _ in range(100):
            W=[q.randrange(0,9) for j in range(2*r+1)]
            weighted(W);T[r]+=1
    print(sum(T.values()),'literal multicolour controls')
if __name__=='__main__':main()
