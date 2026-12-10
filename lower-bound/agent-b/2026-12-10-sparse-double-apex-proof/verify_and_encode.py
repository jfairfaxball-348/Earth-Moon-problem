"""Small exact necessary completion encoding for a single edge of Euler slack."""
import json
from itertools import combinations,product
from pathlib import Path
from pysat.card import CardEnc,EncType
from pysat.formula import CNF
from pysat.solvers import Solver
import networkx as nx
root=Path(__file__).resolve().parent
D=json.loads((root/'target-29161.json').read_text());n=D['n'];E={tuple(f)for f in D['edges']};assert 6*n-12-len(E)==1
V=list(range(n));pairs=list(combinations(V,2));C=[];top=0
def var():
 global top
 top+=1;return top
A={(g,f):var()for g,f in product((0,1),pairs)}
def atmost(U,k,et=EncType.cardnetwrk):
 global top
 r=CardEnc.atmost(U,k,top_id=top,encoding=et)
 top=max(top,r.nv);C.extend(r.clauses)
extras=[]
for f in pairs:
 a,b=A[0,f],A[1,f]
 if f not in E:
  extras.extend((a,b))
 else:
  d=var();extras.append(d);C.extend(([a,b],[-a,-b,d],[-d,a],[-d,b]))
C.append(extras);atmost(extras,1,EncType.seqcounter)
def e(a,b):return tuple(sorted((a,b)))
for g in (0,1):
 atmost([A[g,f]for f in pairs],3*n-6,EncType.totalizer)
 # Exactly one extra incidence across both books means both capacity
 # inequalities are exact. A completion triangle can consume at most
 # one non-input edge; enumerate only those potentially useful triples.
 cand={f:[]for f in pairs}
 for a,b,c in combinations(V,3):
  Q=[(a,b),(a,c),(b,c)]
  if sum(f not in E for f in Q)>1:continue
  y=var();C.extend([-y,A[g,f]] for f in Q)
  for f in Q:cand[f].append(y)
 for f,L in cand.items():
  x=A[g,f]
  if len(L)<2:C.append([-x]);continue
  # Clause form "there must be at least two candidate triangles if edge f is drawn".
  C.extend([-x,*[z for z in L if z!=y]]for y in L)
 # A maximal planar graph has minimum degree >=3.
 for a in V:
  L=[-A[g,e(a,b)]for b in V if b!=a]
  atmost(L,n-4,EncType.totalizer)
C.append([A[0,min(E)]])
F=CNF(from_clauses=C);F.to_file('double-apex-compact.cnf')
print('compact formulation',F.nv,len(F.clauses),flush=True)

H={tuple(f)for f in D['core']};P=[{tuple(f)for f in z}for z in D['core_pages']]
assert H==P[0]|P[1] and not P[0]&P[1]
assert all(nx.check_planarity(nx.Graph(z))[0]for z in P)
a,b=D['apex'];U=list(range(n-2));assert a==n-2 and b==n-1
assert E==H|{(u,v)for u in U for v in (a,b)}|{(a,b)}
W=D['word10'];assert len(W)==n and max(W)==9 and all(W[u]!=W[v]for u,v in E)
K=max(nx.find_cliques(nx.Graph(sorted(H))),key=len)
q=lambda u,c:7*u+c+1
F=[[q(u,c)for c in range(7)]for u in U]+[[-q(u,c),-q(v,c)]for u,v in H for c in range(7)]+[[q(u,c)]for c,u in enumerate(K)]
with Solver(name='cadical195',bootstrap_with=F)as s:assert not s.solve()
print('Private 27/106 body verified native exact eight; target verified exact ten.')
