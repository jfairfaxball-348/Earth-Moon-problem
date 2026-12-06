"""Deterministic controls for the odd-rim local-balance theorem."""
import random

def reach(H,B,h,start,closed):
 n=len(H)
 R={x:1<<x for x in range(H[start][0],H[start][1]+1)}
 # For each end value, the bitset records all possible first values.
 for j in range(1,n):
  i=(start+j)%n;Z={}
  for x in range(H[i][0],H[i][1]+1):
   f=0
   for y,s in R.items():
    if B[(i-1)%n]<=x+y<=h:f|=s
   if f:Z[x]=f
  R=Z
 return any(not closed or any(s>>y&1 and B[(start-1)%n]<=x+y<=h
                              for y in range(H[start][0],H[start][1]+1))
            for x,s in R.items())

def run():
 r=random.Random(606085733);C={'tested':0,'all_proper_fans':0,'margin_and_fans':0,'short_rim_nonvacuous':0}
 H=[(0,0)]+[(0,4)]*4
 assert all(reach(H,[3]*5,4,i,False) for i in range(5))
 assert not reach(H,[3]*5,4,0,True)
 for _ in range(8200):
  n=r.choice((5,7,9,11,13,15,17));h=r.randint(1,7);W=[]
  for i in range(n):
   b=min(7,8-W[-1]) if i else 7
   if i==n-1:b=min(b,8-W[0])
   W.append(r.randint(1,b))
  if r.random()<.45:
   W=[r.randint(2,4) for i in range(n)]
  B=[max(0,W[i]+W[(i+1)%n]-(9-h)) for i in range(n)];M=[h-b for b in B];H=[]
  for w in W:
   l,u=max(0,h+w-9),min(h,w)
   if r.random()<.45:l=r.randint(l,u);u=r.randint(l,u)
   H.append((l,u))
  C['tested']+=1
  if not all(reach(H,B,h,i,False) for i in range(n)):continue
  C['all_proper_fans']+=1
  if min(sum(M[(i+2*j)%n] for j in range(n//2)) for i in range(n))<h:continue
  C['margin_and_fans']+=1
  C['short_rim_nonvacuous']+=n<2*h+1
  assert reach(H,B,h,0,True),(h,W,H)
 print(C)
if __name__=='__main__':run()
