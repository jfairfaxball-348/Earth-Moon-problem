"""Necessary Gallai–Edmonds profiles for deletion-minimal spokeless switches."""
from functools import lru_cache

def lower_alpha(n):
    # Ramsey R(3,2)=3, R(3,3)=6, R(3,4)=9, R(3,5)=14.
    return 1+sum(n>=j for j in (3,6,9,14))

def nonbip_bound(n):
    # An induced shortest odd cycle of length l. Every exterior vertex
    # meets at most (l-1)/2 vertices of the cycle; Mantel bounds the rest.
    return max(l+(n-l)*(l-1)//2+(n-l)**2//4 for l in range(5,n+1,2))

@lru_cache(None)
def parts(total,k,limit):
    if k==0:return [()]if total==0 else []
    if total<k:return []
    return [(h,*t)for h in [1,*range(5,min(limit,total-k+1)+1,2)] if h<=limit for t in parts(total-h,k-1,h)]

def profiles(n):
    N=n-1;req=N*(N-1)//2-5*n+9;out=[]
    for s in range(3):
        d=19-n+s; cap=8 if s==0 else 7
        for P in parts(N-s,d,N):
            A=[lower_alpha(v)for v in P];a=sum(A)
            if a>cap:continue
            ub=7*s
            for v,w in zip(P,A):
                if v>1:
                    ub+=min(nonbip_bound(v), v*min(v-1,cap-a+w)//2)
            if s==0 and len([t for t in P if t>1])==1 and P.count(1)<2:
                # At least one anchor is internal. A maximum-degree neighbourhood
                # of the core plus all isolated sites gives eight independent
                # sites and must include that anchor.
                k=n-10;ub=min(ub,k*k-1)
            if ub>=req:out.append([s,P,req,ub])
    return out

if __name__=='__main__':
    for n in range(12,20):
        print(n,profiles(n))
