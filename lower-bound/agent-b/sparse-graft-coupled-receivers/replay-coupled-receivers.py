"""Replay the inherited pages, pair cut and six-class fibre; emit DIMACS."""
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
P,Q=pages(A),pages(D);n=D['n'];E=Q[0]|Q[1];k=9
assert n==61 and len(E)==309 and [len(p) for p in Q]==[158,151]
assert all(P[i]=={e for e in Q[i] if e[1]<59} for i in (0,1))
R=[set(r) for r in D['rows']];B=D['reference']
assert len(B)==59 and set(B)==set(range(9))
assert (59,60) in Q[1] and not R[0]&R[1]
assert E-(P[0]|P[1])=={(u,59+i) for i in (0,1) for u in R[i]}|{(59,60)}
def proper(w,S):
    assert set(w)<=set(range(k)) and all(w[i]!=w[j] for i,j in S)
proper(D['word9'],E)
F=E-{(59,60)}
proper(B+[D['missing']]*2,F)
assert all(len(r)==8 and {B[i] for i in r}==set(range(9))-{D['missing']} for r in R)
def v(i,c):return 1+i*k+c
L=set(D['pin_literals'])
assert L=={v(i,B[i]) for r in R for i in r}
assert set(map(int,D['pin_drop_words']))==L
for a,w in D['pin_drop_words'].items():
    proper(w,E)
    assert L-{int(a)}<={v(i,c) for i,c in enumerate(w)}
G=set(D['exact_classes'])
assert G=={0,1,2,3,6,8} and set(map(int,D['exact_class_drop_lifts']))==G
for a,w in D['exact_class_drop_lifts'].items():
    proper(w,E)
    for c in G-{int(a)}:assert {i for i in range(59) if w[i]==c}=={i for i in range(59) if B[i]==c}
C=[]
for i in range(n):
    C.append([v(i,c) for c in range(k)])
    C.extend([-v(i,c),-v(i,t)] for c,t in combinations(range(k),2))
for i,j in D['edges']:C.extend([-v(i,c),-v(j,c)] for c in range(k))
def a(c):return 1+n*k+c
for i,c in enumerate(B):
    for t in range(k):C.append([-a(t),v(i,t) if c==t else -v(i,t)])
C.extend([a(c)] for c in sorted(G))
Path(sys.argv[3]).write_text(f'p cnf {n*k+k} {len(C)}\n'+'\n'.join(' '.join(map(str,q))+' 0' for q in C)+'\n')
print('Verified native pair, all deletion lifts, and generated exact-class DIMACS.')
