"""Check labelled obstructions and regenerate necessary triangulation constraints."""
import argparse,collections as co,itertools as it,json,hashlib
from pathlib import Path
import networkx as nx
from pysat.card import CardEnc,EncType
from pysat.formula import CNF,IDPool
def e(u,v):return tuple(sorted((u,v)))
def es(U):return {e(*f)for f in U}
p=argparse.ArgumentParser();p.add_argument('cnf',type=Path);a=p.parse_args()
z=json.loads(Path(__file__).with_name('geometry.json').read_text())
n=z['n'];E=es(z['edges']);V=range(n);assert n==26 and len(E)==6*n-12
D={u:set()for u in V}
for u,v in E:D[u].add(v);D[v].add(u)
Tri=sorted((u,v,w)for u,v in E for w in D[u]&D[v]if v<w);assert len(Tri)==367 and Tri==list(map(tuple,z['triangles']))
I=IDPool();X={f:I.id((0,f))for f in sorted(E)};S=[{t:I.id((1+j,t))for t in Tri}for j in (0,1)]
Q=[];C=co.defaultdict(list)
for t in Tri:
 for f in it.combinations(t,2):C[f].append(t)
assert all(len(C[f])>=2 for f in E)
for j in range(2):
 a0=1-2*j
 for f,T in C.items():
  x=a0*X[f];w=[S[j][t]for t in T];Q.extend([-b,x]for b in w)
  if len(w)>2:Q+=CardEnc.atmost(w,2,vpool=I,encoding=EncType.seqcounter).clauses
  Q.extend(q+[-x]for q in CardEnc.atleast(w,2,vpool=I,encoding=EncType.seqcounter).clauses)
 for u in V:
  w=[a0*X[e(u,v)]for v in D[u]]
  assert len(w)>=3
  Q+=CardEnc.atleast(w,3,vpool=I,encoding=EncType.seqcounter).clauses
Q+=CardEnc.equals(list(X.values()),3*n-6,vpool=I,encoding=EncType.cardnetwrk).clauses
Q.append([X[min(E)]])
C0=co.Counter()
for kind,j,*data in z['obstructions']:
 assert j in (0,1)
 a0=1-2*j
 if kind=='obstruction':
  F=es(data[0]);assert F<=E and not nx.check_planarity(nx.Graph(sorted(F)))[0]
  Q.append([-a0*X[f]for f in sorted(F)])
 elif kind=='closed_link':
  u,v,Y=data;Y=list(map(tuple,Y));assert e(u,v)in E
  R=nx.Graph()
  for t in Y:
   assert t in S[j] and u in t and v not in t
   R.add_edge(*sorted(set(t)-{u}))
  assert len(R)>=3 and nx.is_connected(R)and all(d==2 for _,d in R.degree)
  Q.append([-S[j][t]for t in sorted(Y)]+[-a0*X[e(u,v)]])
 else:raise AssertionError(kind)
 C0[kind]+=1
CNF(from_clauses=Q).to_file(str(a.cnf))
print(f'verified {C0["obstruction"]} nonplanar subgraphs and {C0["closed_link"]} closed link cycles; {len(Q)} clauses')
print(hashlib.sha256(a.cnf.read_bytes()).hexdigest())
