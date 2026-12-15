from itertools import combinations,product
from pysat.solvers import Cadical195, Glucose4
from pysat.card import CardEnc
import json,sys
def build(n):
 D=[(i,j,p)for i,j in combinations(range(n),2)for p in range(3)]
 X={e:k+1 for k,e in enumerate(D)};top=len(X)
 C=[]
 for z in product(range(3),repeat=n):
  C.append([X[i,j,z[i]]for i,j in combinations(range(n),2)if z[i]==z[j]])
 for r in range(4,n+1):
  for U in combinations(range(n),r):
   A=CardEnc.atmost([X[i,j,p]for i,j in combinations(U,2)for p in range(3)],3*r+3,top_id=top)
   top=max(top,A.nv);C+=A.clauses
 # Every nonisolated copy in a minimal contradiction needs at least one edge in all three lanes.
 # Do not impose this here: retain isolated copies and all obstructions.
 return X,C

n=int(sys.argv[1]);X,C=build(n)
top=max(abs(x) for a in C for x in a)
cap=3*n+3
if len(sys.argv)>2:
 A=CardEnc.atmost(list(X.values()),cap-1,top_id=top);C+=A.clauses;top=A.nv
else:
 for j in range(3):
  T={}
  for U in combinations(range(n),3):
   top+=1;T[U]=top;A=[X[u,v,j]for u,v in combinations(U,2)]
   C.extend([[-top,k]for k in A]);C.append([top]+[-k for k in A])
  B={}
  for a,b in combinations(range(n),2):
   top+=1;B[a,b]=top;t=[x for U,x in T.items()if {a,b}<=set(U)]
   C.append([-top,X[a,b,j]])
   C.extend([[-top,-x]for x in t])
   C.append([top,-X[a,b,j]]+t)
  for u in range(n):
   C.extend([[-a,-b,-c]for a,b,c in combinations([q for e,q in B.items()if u in e],3)])
print('SAT model',n,len(C),top,flush=True)
solver=Glucose4 if len(sys.argv)>2 else Cadical195
with solver(bootstrap_with=C,with_proof=True)as s:
 if not s.solve():
  print('unsat',flush=True)
  tag='deficit' if len(sys.argv)>2 else 'face'
  open(f'soft-{n}-{tag}.cnf','w').write(f'p cnf {top} {len(C)}\n'+''.join(' '.join(map(str,c))+' 0\n'for c in C))
  open(f'soft-{n}-{tag}.drat','w').write('\n'.join(s.get_proof())+'\n')
 else:
  M=set(s.get_model());W=[a for a,x in X.items()if x in M]
  print('ABSTRACT',n,len(W),W,flush=True)
  json.dump(dict(copies=n,bridges=W),open(f'soft-face-obstruction-{n}.json','w'),separators=(',',':'))
