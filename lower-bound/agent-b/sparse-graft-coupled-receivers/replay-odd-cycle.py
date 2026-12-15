"""Replay the native parity closure, seven independent deletion lifts and fibre."""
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
assert A['n']==67 and D['n']==68 and len(E)==370 and [len(q) for q in Q]==[185,185]
m,t=D['transfer'];t=tuple(t);assert (m,t)==(1,(13,49)) and t in P[1]
assert [{e for e in q if e[1]<67} for q in Q]==[P[0]|{t},P[1]-{t}]
T=D['cycle'];assert T==[62,65,59,66,63,64,67] and len(set(T))==7
C0={tuple(sorted((u,v))) for u,v in zip(T,T[1:]+T[:1])};assert C0<=E
assert set(D['newrow'])=={5,13,16,32,46,49,56}
assert E-E0=={(i,67) for i in set(D['newrow'])|{62,64}}
X={e for e in E if e[0]>=59};assert X-C0=={(59,60),(61,62)}
def proper(w,n,F):
    assert len(w)==n and set(w)<=set(range(9)) and all(w[u]!=w[v] for u,v in F)
W=D['reference'];proper(W,67,E0)
proper(D['word9'],68,E)
for u in T:assert {W[i] for i,j in E if j==u and i<59}==set(range(2,9))
assert set(D['cycle_drop_words'])=={f'{u},{v}' for u,v in C0}
for e in C0:
    z=D['cycle_drop_words'][f'{e[0]},{e[1]}'];proper(z,68,E-{e});assert z[:59]==W[:59]
G=set(D['exact_classes']);assert G==set(range(2,9))==set(map(int,D['exact_class_drop_lifts']))
for c,w in D['exact_class_drop_lifts'].items():
    proper(w,68,E)
    for t in G-{int(c)}:assert {i for i in range(59) if w[i]==t}=={i for i in range(59) if W[i]==t}
v=lambda i,c:1+i*9+c
a=lambda c:1+68*9+c
C=[]
for i in range(68):
    C.append([v(i,c) for c in range(9)])
    C.extend([-v(i,c),-v(i,b)] for c,b in combinations(range(9),2))
for i,j in D['edges']:C.extend([-v(i,c),-v(j,c)] for c in range(9))
for i,c in enumerate(W[:59]):
    for t in range(9):C.append([-a(t),v(i,t) if c==t else -v(i,t)])
C.extend([a(c)] for c in sorted(G))
Path(sys.argv[3]).write_text(f'p cnf {68*9+9} {len(C)}\n'+'\n'.join(' '.join(map(str,q))+' 0' for q in C)+'\n')
print('68/370 [185+185], exterior odd cycle, seven identical two-lists, and 14 deletion lifts verified.')
