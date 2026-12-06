"""Compare terminal-overlap interval propagation with literal paths."""
import itertools as it

def calc(w,k):
    b=w[-1]
    if max(w)>k or max(a+c for a,c in zip(w,w[1:]))>k:return set()
    L=U=b
    for i in range(len(w)-2,-1,-1):
        a,c=w[i:i+2]
        L,U=max(0,a+b-k,a+c+b-k-U),min(a,b,b-L)
        if L>U:return set()
    return set(range(L,U+1))

def direct(w,k):
    b=w[-1]
    if max(w)>k:return set()
    Y=(1<<b)-1;P={Y}
    for a in reversed(w[:-1]):
        P={sum(R) for R in it.combinations([1<<i for i in range(k)],a)
           if any(not (sum(R)&A) for A in P)}
        if not P:return set()
    return {(A&Y).bit_count() for A in P}

if __name__=='__main__':
    N=0
    for k in range(2,6):
        for h in range(2,6):
            for w in it.product(range(1,k+1),repeat=h):
                assert calc(w,k)==direct(w,k),(w,k)
                N+=1
    print(N,'literal path palette checks')
