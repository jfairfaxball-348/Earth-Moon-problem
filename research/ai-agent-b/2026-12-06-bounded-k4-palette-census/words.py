import functools
@functools.lru_cache(maxsize=8192)
def words(a,b,L,U):
 g=max(0,a+b-9);h=min(a,b);assert (L,U)!=(g,h)
 Q=[]
 if U<h:
    # 2r+1 edges: B=9r-U and B<=8r, hence r<=U.
    A=[(2*r,9*r-U) for r in range(min(U,h-1)+1)]
 else:
    # 2r edges: B=9r+L-a-b and L<=h-r.
    A=[(2*r-1,9*r+L-a-b) for r in range(1,h-L+1)]
 @functools.lru_cache(maxsize=None)
 def suffix(v,left,total):
    if not left:return ((),) if total==0 and v+b<=8 else ()
    if not left<=total<=7*left:return ()
    return tuple((w,*S) for w in range(1,min(9-v,total+1)) for S in suffix(w,left-1,total-w))
 for left,total in A:
    for P in suffix(a,left,total):
       W=(a,*P,b);n=sum(P)
       m=sum(x*y for x,y in zip(W,W[1:]))
       A0=sum(x*(x-1)//2 for x in P)
       Q.append((P,m-4*n,m+A0-6*n))
 return tuple(sorted(Q,key=lambda q:(q[1],q[2],len(q[0]),q[0])))

