"""Exact integer overlap ranges on weighted wheels via signed path constraints."""
import itertools as I,random

def limits(h,W,k=9):
 return [max(0,w+W[(i+1)%len(W)]-(k-h)) for i,w in enumerate(W)]

def range_for_start(h,W,H,t,k=9):
 n=len(W);B=limits(h,W,k)
 if len(H)!=n or not H[0][0]<=t<=H[0][1]:return None
 L={t:(t,t)}
 for i in range(1,n):
  N={}
  for x in range(H[i][0],H[i][1]+1):
   if i==n-1 and not B[-1]<=x+t<=h:continue
   Q=[r for y,r in L.items() if B[i-1]<=x+y<=h]
   if Q:N[x]=(x+min(l for l,u in Q),x+max(u for l,u in Q))
  if not N:return None
  L=N
 return min(l for l,u in L.values()),max(u for l,u in L.values())

def decide(h,W,H,k=9):
 n=len(W);B=limits(h,W,k)
 if any(l>u for l,u in H) or any(b>h for b in B):return False
 lo,hi=sum(W)-(n//2)*(k-h),(n//2)*h
 return any((a:=range_for_start(h,W,H,t,k)) is not None and
             (n%2==0 or max(a[0],lo)<=min(a[1],hi)) for t in range(H[0][0],H[0][1]+1))

def even_negative_fan(h,W,H,k=9):
 """Return the rim-edge indices of a negative-cycle fan if infeasible.

 The exceptional overfull-edge or empty-interval cases are already
 literal subgraphs and also have a negative cycle in the same encoding.
 """
 n=len(W);assert n%2==0;B=limits(h,W,k);A=[]
 def interval(x,y,l,u,label):A.extend(((y,x,u,label),(x,y,-l,label)))
 for i,(l,u) in enumerate(H):
  if i%2:l,u=-u,-l
  interval(i,n,l,u,None)
 for i,b in enumerate(B):
  j=(i+1)%n
  if i%2:interval(j,i,b,h,i)
  else:interval(i,j,b,h,i)
 d=[0]*(n+1);P=[None]*(n+1);z=None
 for _ in range(n+1):
  z=None
  for x,y,w,l in A:
   if d[x]+w<d[y]:d[y]=d[x]+w;P[y]=(x,w,l);z=y
  if z is None:return None
 for _ in range(n+1):z=P[z][0]
 v=z;path=[]
 while not path or v!=z:
  x,c,l=P[v];path.append((x,v,c,l));v=x
 assert sum(w for x,y,w,l in path)<0
 R={l for x,y,w,l in path if l is not None}
 assert len(R)<n or any(b>h for b in B)
 return tuple(sorted(R))

def oracle(h,W,H,t,k=9):
 n=len(W);B=limits(h,W,k);R={t:1<<t}
 for i in range(1,n):
  N={}
  for x in range(H[i][0],H[i][1]+1):
   if i==n-1 and not B[-1]<=x+t<=h:continue
   j=0
   for y,v in R.items():
    if B[i-1]<=x+y<=h:j|=v<<x
   if j:N[x]=j
  R=N
 A=0
 for v in R.values():A|=v
 return {i for i in range(n*h+1) if A>>i&1}

def controls():
 r=random.Random(202612060845);tested=extrema=fan=0
 for _ in range(8500):
  n=r.randint(4,55);h=r.randint(1,7)
  # Alternating staggered weights make valid long paths frequent.
  W=[r.randint(1,5) for i in range(n)];H=[]
  if r.random()<.6:W=[r.randint(1,4) for i in range(n)]
  for w in W:
   l,u=max(0,h+w-9),min(h,w)
   if r.random()<.63:l=r.randint(l,u);u=r.randint(l,u)
   H.append((l,u))
  wanted=False
  for t in range(H[0][0],H[0][1]+1):
   S=oracle(h,W,H,t);got=range_for_start(h,W,H,t);tested+=1
   assert (got is None)==(not S)
   if not S:continue
   lo,hi=got
   assert S==set(range(lo,hi+1));extrema+=1
   if n%2==0 or any(sum(W)-(n//2)*(9-h)<=v<=(n//2)*h for v in S):wanted=True
  assert decide(h,W,H)==wanted
  if n%2==0:
   C=even_negative_fan(h,W,H)
   assert (C is None)==wanted
   if C is not None:fan+=1
 print({'fixed_starts':tested,'nonempty_interval_checks':extrema,'negative_fan_controls':fan})
if __name__=='__main__':controls()
