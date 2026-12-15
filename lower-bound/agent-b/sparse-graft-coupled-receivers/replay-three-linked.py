"""Replay the chained active links and exact-class fibre; emit DIMACS."""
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
P,Q=pages(A),pages(D);E=Q[0]|Q[1];E0=P[0]|P[1]
assert A['n']==66 and D['n']==67 and [len(p) for p in Q]==[180,181]
i,t=D['transfer'];t=tuple(t);assert (i,t)==(0,(23,35)) and t in P[0]
assert [{e for e in p if e[1]<66} for p in Q]==[P[0]-{t},P[1]|{t}]
R={i:{u for u,j in E if j==i and u<59} for i in range(59,67)}
W=D['reference'];assert D['kind']=='propagated-end'
assert D['link_ends']==[63,59] and set(D['link_row'])==R[66]
assert E-E0=={(i,66) for i in R[66]|{59,63}}
def proper(w,N,F):
    assert len(w)==N and set(w)<=set(range(9)) and all(w[u]!=w[v] for u,v in F)
proper(W,66,E0);proper(D['word9'],67,E)
L={j:set(range(9))-{W[i] for i in r} for j,r in R.items()}
assert [L[u] for u in (62,65,59,63,66)]==[{3},{2,3},{0,2},{1},{0,1}]
drop={(59,65),(62,65),(59,66),(63,66)}
assert drop<=E
assert set(D['drop_lifts'])=={f'{a},{b}' for a,b in drop}
for e in drop:
    w=D['drop_lifts'][f'{e[0]},{e[1]}']
    proper(w,67,E-{e});assert w[:59]==W[:59]
G=set(D['exact_classes']);assert G==set(range(8))
assert G==set(map(int,D['exact_class_drop_lifts']))
for c,w in D['exact_class_drop_lifts'].items():
    proper(w,67,E)
    for t in G-{int(c)}: assert {i for i in range(59) if w[i]==t}=={i for i in range(59) if W[i]==t}
v=lambda i,c:1+i*9+c
a=lambda c:1+67*9+c
C=[]
for i in range(67):
    C.append([v(i,c) for c in range(9)])
    C.extend([-v(i,c),-v(i,b)] for c,b in combinations(range(9),2))
for i,j in D['edges']:C.extend([-v(i,c),-v(j,c)] for c in range(9))
for i,c in enumerate(W[:59]):
    for t in range(9):C.append([-a(t),v(i,t) if c==t else -v(i,t)])
C.extend([a(c)] for c in sorted(G))
Path(sys.argv[3]).write_text(f'p cnf {67*9+9} {len(C)}\n'+'\n'.join(' '.join(map(str,q))+' 0' for q in C)+'\n')
print('67/361 [180+181], one old transfer, forced two-link palette chain and all four attachment-deletion lifts verified.')
