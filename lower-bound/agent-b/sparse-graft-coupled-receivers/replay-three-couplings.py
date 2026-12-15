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
P,Q=pages(A),pages(D)
E=Q[0]|Q[1];assert A['n']==63 and D['n']==65 and D['status']=='CONTROL'
assert [len(p) for p in Q]==[172,171] and len(E)==343
assert all(p=={e for e in q if e[1]<63} for p,q in zip(P,Q))
rows=D['all_pair_rows'];assert len(rows)==3
graph0={(i,j) for i,j in E if j<59}
delta={(i,59+2*k+j) for k,rr in enumerate(rows) for j,row in enumerate(rr) for i in row}
assert all(len(set(row))==8 and max(row)<59 for rr in rows for row in rr)
assert E-graph0==delta|{(59,60),(61,62),(63,64)}
w=D['word9'];assert len(w)==65 and set(w)<=set(range(9)) and all(w[i]!=w[j] for i,j in E)
assert set(D['outcome_words'])=={f'{i:03b}' for i in range(8)}
for key,word in D['outcome_words'].items():
    assert len(word)==59 and set(word)<=set(range(9)) and all(word[i]!=word[j] for i,j in graph0)
    for rr,k in zip(rows,key):
        l,r=[set(range(9))-{word[i] for i in row} for row in rr]
        assert l and r and (len(l|r)==1)==(k=='1')
print('65/343 [172+171], no inherited edge transfers, all eight literal outcomes verified.')
