"""Compact equivalent necessary balanced-twin geometry master, with literal K5 and K3,3 cuts."""
from itertools import combinations as I,product
from collections import defaultdict
from pysat.card import CardEnc
n=17;p,q=15,16
F={f for f in I(range(15),2)if min((f[0]//3-f[1]//3)%5,(f[1]//3-f[0]//3)%5)<=1}
F|={(u,v)for u,v in product(range(15),(p,q))}
J={f:i for i,f in enumerate(sorted(F),1)};nv=len(F);C=[]
def atmost(L,k,g=None):
 global nv
 if k>=len(L):return
 if k<0:C.append([-g]if g is not None else []);return
 a=CardEnc.atmost(lits=L,bound=k,top_id=nv,encoding=1);nv=max(nv,a.nv)
 C.extend([-g,*p] if g is not None else p for p in a.clauses)
def equals(L,k,g=None):
 atmost(L,k,g);atmost([-x for x in L],len(L)-k,g)
atmost([-J[u,p]for u in range(15)],7)
for i in range(5):
 for u,w in ((3*i,3*i+1),(3*i+1,3*i+2)):
  A=(J[u,p],J[u,q]);B=(J[w,p],J[w,q])
  for x,y in product(range(4),repeat=2):
   if x>y:C.append([(-v if ((a>>(1-k))&1) else v)for a,M in [(x,A),(y,B)]for k,v in enumerate(M)])
for i in range(1,5):
 for k in range(1,4):C.append([-J[3*i+3-k,p],J[3-k,p]])
A=[set()for _ in range(n)]
for u,v in F:A[u].add(v);A[v].add(u)
for S in I(range(n),5):
 N=list(I(S,2))
 if all(f in F for f in N):C.extend([[h*J[f]for f in N]for h in(-1,1)])
for S in I(range(n),3):
 for U in I(sorted(set.intersection(*(A[u]for u in S))),3):
  if S>U:continue
  L=[J[tuple(sorted((u,v)))]for u,v in product(S,U)];C.extend([L,[-p for p in L]])
T=[r for r in I(range(n),3)if all(f in F for f in I(r,2))]
for h in (-1,1):
 atmost([h*j for j in J.values()],45)
 for u in range(n):atmost([-h*j for f,j in J.items()if u in f],len(A[u])-3)
 R=defaultdict(list)
 for U in T:
  nv+=1;t=nv
  for f in I(U,2):C.append([-t,h*J[f]]);R[f].append(t)
 for f,j in J.items():equals(R[f],2,h*j)

def dimacs():
 return f'p cnf {nv} {len(C)}\n'+''.join(' '.join(map(str,p))+' 0\n'for p in C)
