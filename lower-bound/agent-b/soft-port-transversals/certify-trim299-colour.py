import json
from itertools import combinations
from pysat.solvers import Glucose4
D=json.load(open('trim-soft-52.json'));n=D['n'];E=set(map(tuple,D['edges']));assert len(E)==299 and D['drops']==[[5,26]]
X=lambda u,c:9*u+c+1
A=[[X(u,c)for c in range(9)]for u in range(n)]+[[-X(u,a),-X(u,b)]for u in range(n)for a,b in combinations(range(9),2)]
assert {(0,1),(1,2),(0,2)}<=E
A += [[X(u,u)]for u in range(3)]
B=A+[[-X(u,c),-X(v,c)]for u,v in sorted(E)for c in range(9)]
with Glucose4(bootstrap_with=B,with_proof=True)as s:
 assert not s.solve();p=s.get_proof()
open('trim299-colour.cnf','w').write(f'p cnf {9*n} {len(B)}\n'+''.join(' '.join(map(str,c))+' 0\n'for c in B))
open('trim299-colour.drat','w').write('\n'.join(p)+'\n')
print('colour UNSAT full')
# Explicit single-edge witness table (symmetry normalized only where triangle survives).
L={e:i+9*n+1 for i,e in enumerate(sorted(E))}
Base=A[:-3]+[[-L[u,v],-X(u,c),-X(v,c)]for u,v in sorted(E)for c in range(9)]
W=[]
with Glucose4(bootstrap_with=Base) as s:
 for f in sorted(E):
  z=[-L[e]if e==f else L[e]for e in sorted(E)]
  if f not in {(0,1),(1,2),(0,2)}:z+=[X(i,i)for i in range(3)]
  assert s.solve(assumptions=z)
  m=set(s.get_model());w=[next(c for c in range(9)if X(v,c)in m)for v in range(n)]
  assert all(w[a]!=w[b]for a,b in E-{f});W.append(w)
json.dump(W,open('trim299-single-edge-words.json','w'),separators=(',',':'))
print('299 explicit edge deletion lifts')
