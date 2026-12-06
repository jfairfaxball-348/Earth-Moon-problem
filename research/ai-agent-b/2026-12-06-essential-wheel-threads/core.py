import itertools as I
from palette_core import path_int

def witnesses(k,a,W,H):
 if not all(H):return None
 n=len(W);r=n//2
 B=[max(0,W[i]+W[(i+1)%n]-(k-a)) for i in range(n)]
 lo,hi=sum(W)-r*(k-a),r*a
 if n%2==0:lo=-k*n;hi=k*n
 mn=[sum(q[0] for q in H[i:]) for i in range(n+1)]
 mx=[sum(q[1] for q in H[i:]) for i in range(n+1)]
 def go(i,u,V):
    if u+mn[i]>hi or u+mx[i]<lo:return None
    if i==n:
       return V if B[-1]<=V[0]+V[-1]<=a else None
    l,h=H[i]
    if i:l,h=max(l,B[i-1]-V[-1]),min(h,a-V[-1])
    for x in range(l,h+1):
       z=go(i+1,u+x,V+[x])
       if z is not None:return z
 return go(0,0,[])

def literal(a,W,P):
 n=len(W);S=[a,*W];Q=[(i,1+(i%n)) for i in range(1,n+1)]
 for i,H in enumerate(P,1):
    Z=[0]
    for w in H:Z.append(len(S));S.append(w)
    Z.append(i);Q.extend(zip(Z,Z[1:]))
 B=[range(t,t+w) for t,w in zip(I.accumulate([0]+S[:-1]),S)]
 E={e for v in B for e in I.combinations(v,2)}
 E.update(tuple(sorted((p,q))) for u,v in Q for p,q in I.product(B[u],B[v]))
 return sum(S),E,S,Q

