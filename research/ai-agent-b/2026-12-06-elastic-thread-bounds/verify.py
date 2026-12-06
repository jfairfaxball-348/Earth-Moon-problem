import random

def rec(W,k):
 b=W[-1];L=U=b
 for a,c in reversed(tuple(zip(W,W[1:]))):
    assert a+c<=k
    L,U=max(0,a+b-k,a+c+b-k-U),min(a,b,b-L)
 return L,U

def direct(W,k):
 a,b=W[0],W[-1];r=(len(W)-1)//2;S=sum(W[1:-1]);g=max(0,a+b-k);h=min(a,b)
 if len(W)%2:return max(g,a+b+S-r*k),h
 return g,min(h,r*k-S)

if __name__=='__main__':
 R=random.Random(6060740);none=0;short=0
 for i in range(15000):
   w=[R.randrange(1,8)]
   for step in range(R.randrange(1,25)):w.append(R.randint(1,min(7,8-w[-1])))
   g=max(0,w[0]+w[-1]-9);h=min(w[0],w[-1])
   V=direct(w,9)
   assert V==rec(w,9),(w,V,rec(w,9))
   if (len(w)-1)//2>=h:assert V==(g,h);none+=1
   if V!=(g,h):
     a,b=w[0],w[-1]
     if len(w)%2:
        H=[a,V[0]+9-a-b,b]
     elif not V[1]:
        H=[a,b]
     else:
        s=9-V[1];p=max(1,s-(8-b));H=[a,p,s-p,b]
     assert all(x>=1 for x in H) and all(a+b<=8 for a,b in zip(H,H[1:]))
     assert rec(H,9)==V;short+=1
 print(15000,'exact interval checks,',none,'long loose threads,',short,'short palette reductions')
