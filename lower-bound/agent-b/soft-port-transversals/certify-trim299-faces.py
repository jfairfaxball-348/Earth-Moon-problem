import json,sys
from itertools import combinations
from pysat.solvers import Cadical195
from pysat.card import CardEnc
import networkx as nx
D=json.load(open('trim-soft-52.json'));U=None
q=False;n=D['n'];E=set(map(tuple,D['edges']));Z={a:i+1 for i,a in enumerate(sorted(E))};top=len(Z);C=[]
def card(L,d,sgn):
 global top
 A=(CardEnc.atmost if sgn==0 else CardEnc.atleast)(L,d,top_id=top);C.extend(A.clauses);top=max(top,A.nv)
def e(u,v):return tuple(sorted((u,v)))
T=[(a,tuple(combinations(a,2)))for a in combinations(range(n),3)if set(combinations(a,2))<=E]
byv=[[]for _ in range(n)]
for i,(a,p)in enumerate(T):
 for x in a:byv[x].append((i,next(t for t in p if x not in t)))
Y={};byface=[[]for _ in (0,1)]
tri=[t for t in combinations(range(n),3)if set(combinations(t,2))<=E]
quads=[]
for a,b,c,d in combinations(range(n),4):
 for w in [(a,b,c,d),(a,b,d,c),(a,c,b,d)]:
  if all(e(u,v)in E for u,v in zip(w,w[1:]+w[:1])):quads.append(w)
for j in (0,1):
 sg=1-2*j
 card([x*sg for x in Z.values()],3*n-6-j,0)
 for v in range(n):card([x*sg for a,x in Z.items()if v in a],3,1)
 A={f:[]for f in E};qq=[];V=[[]for _ in range(n)]
 for k,t in enumerate(tri+(quads if j else [])):
  f=[e(a,b)for a,b in zip(t,t[1:]+t[:1])]
  top+=1;y=top
  if len(t)==4:qq.append(y)
  for h in f:C.append([-y,Z[h]*sg]);A[h].append(y)
  for i,v in enumerate(t):V[v].append((y,e(t[i-1],t[(i+1)%len(t)])))
 if qq:card(qq,1,0);C.append(qq)
 for f,L in A.items():
  card(L,2,0)
  if len(L)<2:C.append([-Z[f]*sg])
  else:
   for a in L:C.append([-Z[f]*sg]+[x for x in L if x!=a])
 byface[j]=V
 if q:
  def lab(v):return v if v<3 else 3+7*((v-3)//3)+(v-3)%3
  C += [[Z[e(lab(a),lab(b))]*sg] for a,b in U['pages'][j]]

print('model pinned',q,'clauses',len(C),'triangles',len(tri),'quads',len(quads),'variables',top,flush=True)
import ctypes
from pathlib import Path
out=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
out.mkdir(parents=True,exist_ok=True)
with Cadical195(bootstrap_with=C,with_proof=True) as sat:
    assert sat.solve() is False, 'face model not refuted'
    ctypes.CDLL(None).fflush(None)
    (out/'trim299.cnf').write_text(f'p cnf {top} {len(C)}\n'+''.join(' '.join(map(str,c))+' 0\n'for c in C))
    with (out/'trim299.drat').open('w') as f:
     for line in sat.get_proof():f.write(line+'\n')
print('UNSAT; wrote necessary face CNF and DRAT trace')
