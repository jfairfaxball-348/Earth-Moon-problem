"""Reconstruct the exact class clauses for the native 19/96 frame."""
from pathlib import Path
from itertools import product,permutations,combinations
from time import monotonic
from random import Random
from collections import Counter
import json,sys,networkx as nx
from pysat.solvers import Cadical195
from pysat.card import CardEnc
P=Path(__file__).resolve().parent
d=json.loads((P/'frame.json').read_text());F=d['source'];n=21;new=(19,20);hold=new
Q=[set(map(tuple,p))for p in d['pages']];E=set.union(*Q);S=E|{hold};O=set(range(19));D=set(range(11));K=set(d['marks'])
A,B=map(set,F['supports'])
def normalize(w):
 Z={};return tuple(Z.setdefault(x,len(Z))for x in w)
def words():
 H=sorted({normalize(w)for w in product(range(3),repeat=5)if len(set(w))==3 and all(w[i]!=w[(i+1)%5]for i in range(5))})
 for a in H:
  w=tuple(6+x for x in a)+tuple(range(6));Z={i:{j for j,x in enumerate(w)if x==i}for i in range(9)}
  p=[i for i in Z if not Z[i]&A];q=[i for i in Z if not Z[i]&B]
  for a,b in product(permutations(p,2),permutations(q,2)):
   T=[v for v in range(9)if v not in set(a+b)]
   for t in permutations(T,4):yield w+a+b+t
def coverage():
 C={(u,v):j+1 for j,(u,v)in enumerate(product(sorted(O),new))};z=len(C)
 Pairs=set();T={}
 for w in words():
  X=tuple(tuple(i for i,v in enumerate(w)if v==j)for j in range(9))
  for a,b in combinations(range(9),2):
   Pairs.add((X[a],X[b]));Pairs.add((X[b],X[a]))
  T[X]=w
 L=[sorted({C[u,19]for u in A}|{C[u,20]for u in B})for A,B in sorted(Pairs)]
 def cap(S,k):
  nonlocal z
  X=CardEnc.atmost(S,k,encoding=1,top_id=z);z=max(X.nv,z);L.extend(X.clauses)
 cap(list(C.values()),17)
 for v in new:cap([-C[u,v]for u in sorted(O)],11)
 L.append([C[u,v]for u,v in sorted(C)if u in D])
 # Exclude the old nonbiplanar full direct comparison graph as a subgraph.
 L.append([-C[u,v]for u,v in sorted(C)if u in K])
 G=nx.Graph(E);L0=list(nx.find_cliques(G))
 for A in L0:
  for r in (7,8):
   for H in combinations(sorted(A),r):
    if r==8:L.extend([-C[u,v]for u in H]for v in new)
    else:L.append([-C[u,v]for u in H for v in new])
 print('exact class language',len(T),'old words',len(Pairs),'distinct ordered class-pair requirements',flush=True)
 return C,L,z,T
