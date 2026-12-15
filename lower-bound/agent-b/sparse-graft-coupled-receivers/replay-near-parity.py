"""Replay the native near-parity leaf and all essential edge lifts."""
import json,sys
from itertools import combinations
from pathlib import Path
def pages(d):
 P=[{tuple(e) for e in p} for p in d['pages']]
 assert not(P[0]&P[1]) and P[0]|P[1]=={tuple(e) for e in d['edges']}
 for p,r in zip(P,d['rot']):
  assert len(r)==d['n']
  assert all(len(s)==len(set(s)) for s in r)
  W={(i,j) for i,s in enumerate(r) for j in s}
  assert W=={e for i,j in p for e in ((i,j),(j,i))}
  F=[]
  while W:
   u,v=b=min(W);f=[]
   while (u,v) in W:
    W.remove((u,v));f.append(u);u,v=v,r[v][r[v].index(u)-1]
   assert (u,v)==b
   F.append(f)
  todo=set(range(len(r)))
  while todo:
   q=[todo.pop()]
   for i in q:
    for j in r[i]:
     if j in todo:todo.remove(j);q.append(j)
   if len(q)>1:assert len(q)-sum(len(r[i]) for i in q)//2+sum(f[0] in q for f in F)==2
 return P
A,D=[json.load(open(f,encoding='utf-8')) for f in sys.argv[1:3]]
P,Q=pages(A),pages(D); E=Q[0]|Q[1]; E0=P[0]|P[1]
assert A['n']==68 and D['n']==69 and [len(q) for q in Q]==[188,191]
assert all(p=={e for e in q if e[1]<68} for p,q in zip(P,Q))
assert D['transfer'] is None and D['slip']==62
assert set(D['newrow'])=={5,14,21,23,24,35,37,40}
assert E-E0=={(u,68) for u in set(D['newrow'])|{62}}
def proper(w,n,E):
    assert len(w)==n and set(w)<=set(range(9)) and all(w[i]!=w[j] for i,j in E)
W=D['reference'];proper(W,68,E0);proper(D['word9'],69,E)
cycle=A['cycle'];assert len(cycle)==len(set(cycle))==7
edges={tuple(sorted((i,j))) for i,j in zip(cycle,cycle[1:]+cycle[:1])}|{(62,68)}
assert edges<=E
R={j:set(range(9))-{W[i] for i,u in E if i<59 and u==j} for j in range(59,69)}
assert all(R[u]==({0,1,2} if u==62 else {0,1}) for u in cycle) and R[68]=={2}
assert set(D['essential_edge_drops'])=={f'{a},{b}' for a,b in edges}
for a,b in edges:
    w=D['essential_edge_drops'][f'{a},{b}'];proper(w,69,E-{(a,b)});assert w[:59]==W[:59]
print('69/379 [188+191], all eight edge lifts certified; no page transfer.')
