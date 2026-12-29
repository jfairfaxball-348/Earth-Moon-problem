import itertools as I
from collections import Counter
def dec(s):
 n=ord(s[0])-63; b=[0]*n
 bits=[(ord(c)-63)>>i&1 for c in s[1:] for i in range(5,-1,-1)]
 for (k,(j,i)) in enumerate((j,i) for i in range(n) for j in range(i)):
  if bits[k]:b[j]|=1<<i;b[i]|=1<<j
 return tuple(b)
def cliques(a,k):
 return [sum(1<<x for x in c) for c in I.combinations(range(len(a)),k) if all(a[x]>>y&1 for x,y in I.combinations(c,2))]
graphs=set()
for s in open('/tmp/o23j14class.all.unique'):
 a=dec(s.strip());graphs.add(a)
 if sum(x.bit_count() for x in a)==92:
  for u,v in I.combinations(range(14),2):
   if not a[u]>>v&1 and a[u].bit_count()<8 and a[v].bit_count()<8:
    b=list(a);b[u]|=1<<v;b[v]|=1<<u
    if not cliques(b,7):graphs.add(tuple(b))
print('graphs',len(graphs),Counter(sum(x.bit_count() for x in a)//2 for a in graphs),flush=True)
tally=Counter()
for a in sorted(graphs):
 n=len(a);N=1<<n;full=N-1
 ind=[True]*N;chi=[0]*N
 for m in range(1,N):
  b=m&-m;v=b.bit_length()-1;r=m^b
  ind[m]=ind[r] and not(a[v]&r)
  if ind[m]:chi[m]=1;continue
  # only enumerate independent sets containing least vertex
  rem=r&~a[v];best=n
  s=rem
  while True:
   if ind[s]:best=min(best,1+chi[r^s])
   if not s:break
   s=(s-1)&rem
  chi[m]=best
 C=cliques(a,6);V=[i for i in range(n) if a[i].bit_count()<8]
 assert chi[-1]==7
 for k in [7,8]:
  for S in I.combinations(V,k):
   m=sum(1<<x for x in S)
   if any(m&c==c for c in C):continue
   tally[k]+=1
   rem=full^m;s=rem
   while s:
    if ind[s] and chi[full^s]<=6:break
    s=(s-1)&rem
   if not s:
    print('FAIL',a,S,flush=True);tally['FAIL']+=1
print(tally,flush=True)
