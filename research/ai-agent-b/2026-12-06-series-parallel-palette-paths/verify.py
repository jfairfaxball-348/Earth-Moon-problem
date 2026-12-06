"""Integer interval formula, exact palette composition and nested controls."""
from itertools import combinations,product
import random

def domain(k,a,b):return set(range(max(0,a+b-k),min(a,b)+1))

def serial(k,a,b,c,I,J):
 if not I or not J:return set()
 p,q=min(I),max(I);r,s=min(J),max(J)
 l=max(0,a+b-k,p+r-c,a+b+c-k-q-s)
 u=min(a,b,a-p+s,b+q-r)
 return set(range(l,u+1))

def literal(k,a,b,c,I,J):
 C=(1<<c)-1
 A=[sum(x) for x in combinations((1<<j for j in range(k)),a) if (sum(x)&C).bit_count() in I]
 B=[sum(x) for x in combinations((1<<j for j in range(k)),b) if (sum(x)&C).bit_count() in J]
 return {(u&v).bit_count() for u,v in product(A,B)}

def intervals(A):
 x=sorted(A)
 return [set(x[i:j+1]) for i in range(len(x)) for j in range(i,len(x))]

def cases():
 N=0
 for k in range(1,6):
   for a,b,c in product(range(1,k+1),repeat=3):
    for I,J in product(intervals(domain(k,a,c)),intervals(domain(k,c,b))):
      assert serial(k,a,b,c,I,J)==literal(k,a,b,c,I,J)
      N+=1
 return N

def nested(r,k,a,b,depth):
 if depth==0 or r.random()<.27:
    I={0} if a+b<=k else set();return I,[I]
 if r.random()<.5:
    A,F=nested(r,k,a,b,depth-1);B,G=nested(r,k,a,b,depth-1)
    return A&B,F+G
 c=r.randint(1,k)
 A,F=nested(r,k,a,c,depth-1);B,G=nested(r,k,c,b,depth-1)
 I=serial(k,a,b,c,A,B);assert I==literal(k,a,b,c,A,B)
 return I,[serial(k,a,b,c,H,K) for H,K in product(F,G)]

if __name__=='__main__':
 print(cases(),'literal series-composition cases')
 r=random.Random(20261206)
 for i in range(500):
    k=r.randint(2,7)
    I,F=nested(r,k,r.randint(1,k),r.randint(1,k),5)
    assert I==set.intersection(*F)
 print('500 nested intersection controls')
