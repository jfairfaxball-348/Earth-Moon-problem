"""Check the actual overlapping Hajós panels and both raised palette quotas."""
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
P,Q=pages(A),pages(D);E=Q[0]|Q[1]
assert 39==A['n'] and 40==D['n'] and [len(q)for q in Q]==[100,109]
assert all(p=={e for e in q if e[1]<39} for p,q in zip(P,Q))
C=[0,2,15,20,5];R=set(C)|{37,38}
F={tuple(sorted((i,j))) for i,j in zip(C,C[1:]+C[:1])}
assert len(F)==5
assert {e for e in E if set(e)<=R}==F|{(37,38)}|{(i,j)for i in C for j in (37,38)}
assert E-(P[0]|P[1])=={(i,39)for i in R}
assert list(map(set,D['rows']))==[set(A['first_row']),set(A['second_row']),R]
w=D['word9'];assert len(w)==40 and set(w)<=set(range(9)) and all(w[i]!=w[j]for i,j in E)
assert [sorted({w[i]for i in r})for r in D['rows']]==D['palettes']==[[0,1,2,3,4],[0,1,2,3,5],[0,1,2,5,6]]
print('Checked 40/209, inherited pages, three attainable five-hue rows and literal C5 join K2.')
