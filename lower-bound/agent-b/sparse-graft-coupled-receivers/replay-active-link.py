"""Replay the native link, two active attachments and exact-class fibre; emit DIMACS."""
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
assert D['n']==66 and A['n']==65 and [len(p) for p in Q]==[177,175]
assert all(p=={e for e in q if e[1]<65} for p,q in zip(P,Q))
for i,f in enumerate(D['link_rows']):assert Q[i]-P[i]=={(u,65) for u in f}
E=Q[0]|Q[1];E0=P[0]|P[1];W=D['reference'];n=66
def proper(w,N,F):
    assert len(w)==N and set(w)<=set(range(9)) and all(w[u]!=w[v] for u,v in F)
proper(W,65,E0)
proper(D['word9'],66,E)
T=set(D['old_taps']);assert T=={2,8,15,16,20,35,46}
assert {W[i] for i in T}==set(range(2,9))
assert D['ends']==[59,62]
for j,(u,L) in enumerate(zip(D['ends'],D['cap_rows'])):
    assert set(L)=={i for i,v0 in E0 if v0==u and i<59}
    assert {W[i] for i in L}==set(range(9))-{j} and W[u]==j
    proper(D['attachment_drop'][str(u)],66,E-{(u,65)})
G=set(D['exact_classes']);assert G=={0,1,2,3,4,6,8}
assert G==set(map(int,D['exact_class_drop_lifts']))
for c,w in D['exact_class_drop_lifts'].items():
    proper(w,66,E)
    for t in G-{int(c)}: assert {i for i in range(59) if w[i]==t}=={i for i in range(59) if W[i]==t}
v=lambda i,c:1+i*9+c
a=lambda c:1+66*9+c
C=[]
for i in range(n):
    C.append([v(i,c) for c in range(9)])
    C.extend([-v(i,c),-v(i,b)] for c,b in combinations(range(9),2))
for i,j in sorted(E):C.extend([-v(i,c),-v(j,c)] for c in range(9))
for i,c in enumerate(W[:59]):
    for t in range(9):C.append([-a(t),v(i,t) if c==t else -v(i,t)])
C.extend([a(c)] for c in sorted(G))
Path(sys.argv[3]).write_text(f'p cnf {n*9+9} {len(C)}\n'+'\n'.join(' '.join(map(str,q))+' 0' for q in C)+'\n')
print('66/352 [177+175] verified; both attachment-deletion words and seven class-deletion words checked.')
