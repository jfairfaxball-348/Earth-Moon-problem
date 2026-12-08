"""Build the necessary SAT face-incidence model for the exact 26/143 quota graph.

If two planar sheets exist, designate sheet 0 as the triangulation and
sheet 1 as the one-quadrilateral sheet. The genuine within-bank twins
may be permuted to put quadrilateral members first, then sort the
two probe-incidence bits within each membership block. The script does
not restrict the relative position or rotation of any two old banks.

Requires python-sat. Writes a plain DIMACS CNF for an independent SAT
solver and proof checker.
"""
import argparse
import itertools as it
import json
from collections import defaultdict
from pathlib import Path
from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool

p=argparse.ArgumentParser()
p.add_argument('--out',type=Path,default=Path('quota-26-143-face.cnf'))
a=p.parse_args()
q=json.loads(Path(__file__).with_name('target-26-143.json').read_text())
n=q['n'];V=range(n)
def e(u,v):return tuple(sorted((u,v)))
def E(L):return {e(*z)for z in L}
U=E(q['edges']);assert n==26 and len(U)==6*n-13
B=[];u=0
for z in q['weights']:B.append(tuple(range(u,u+z)));u+=z
assert u==24
N=[set()for _ in V]
for x,y in U:N[x].add(y);N[y].add(x)
for X0 in B:assert all(N[u]-set(X0)==N[X0[0]]-set(X0)for u in X0)
F=[];tri=[]
for u,v in sorted(U):
 for w in sorted(N[u]&N[v]):
  if w>v:tri.append((u,v,w))
quad=[]
for u in V:
 for a0,b0 in it.combinations(sorted(z for z in N[u]if z>u),2):
  for v in sorted(N[a0]&N[b0]):
   if v<=u:continue
   Z=(u,a0,v,b0);S=set(Z)
   # Since this face is unique, relabel each bank so its members on
   # the quadrilateral precede all other members of the same bank.
   if any(set(X0[:sum(z in S for z in X0)])!=S&set(X0)for X0 in B):continue
   quad.append(Z)
I=IDPool();X={f:I.id(('edge',*f))for f in sorted(U)}
faces=[{},{}];inc=[defaultdict(list),defaultdict(list)];at=[defaultdict(list),defaultdict(list)];long=[]
def card(L,b,kind='exact'):
 if len(L)<b:
  if kind!='max':F.append([])
  return
 if not L:return
 f=CardEnc.equals if kind=='exact'else CardEnc.atmost if kind=='max'else CardEnc.atleast
 F.extend(f(L,b,vpool=I,encoding=EncType.seqcounter).clauses)
for j,G in enumerate((tri,tri+quad)):
 for w in G:
  z=I.id(('face',j,*w));faces[j][w]=z
  if len(w)>3:long.append(z)
  for i,u in enumerate(w):
   v=w[(i+1)%len(w)];a0=w[i-1];g=e(u,v)
   F.append([-z,(1-2*j)*X[g]])
   inc[j][g].append(z);at[j][u].append((z,a0,v))
card(long,1)
for f,v in X.items():card(inc[0][f]+inc[1][f],2)
card(list(X.values()),3*n-6)
for u in V:
 card([X[e(u,v)]for v in sorted(N[u])],3,'min')
 card([-X[e(u,v)]for v in sorted(N[u])],2,'min')
Q={u:I.id(('quadrilateral_vertex',u))for u in V}
for u in V:
 B0=[faces[1][f]for f in quad if u in f]
 F.append([-Q[u]]+B0);F.extend([-z,Q[u]]for z in B0)
# For twin vertices with the same quadruple-face membership, sort their
# edge-page pattern to the two fixed, distinguished probe labels.
def bits_clause(A,bits):
 return [(-v if t else v)for v,t in zip(A,bits)]
for B0 in B:
 for u,v in zip(B0,B0[1:]):
  assert (24 in N[u])==(24 in N[v])and(25 in N[u])==(25 in N[v])
  S=[p for p in (24,25)if p in N[u]]
  x=[X[e(u,p)]for p in S];y=[X[e(v,p)]for p in S]
  for a0,b0 in it.product(it.product((0,1),repeat=len(S)),repeat=2):
   if a0<=b0:continue
   for t in (0,1):F.append(bits_clause([Q[u],Q[v]]+x+y,[t,t]+list(a0)+list(b0)))
CNF(from_clauses=F).to_file(str(a.out))
print(f'{len(tri)} triangles; {len(quad)} canonical quadrilateral cycles; {len(F)} clauses')
