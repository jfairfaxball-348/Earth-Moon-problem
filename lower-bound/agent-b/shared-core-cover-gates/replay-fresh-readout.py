"""Solver-free rotation, coface-obstruction and conditional list replay."""
import json,sys
from itertools import combinations,permutations
from collections import defaultdict
A,D,C=[json.load(open(f,encoding='utf-8')) for f in sys.argv[1:]]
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
P=pages(A);Q=pages(D);assert [len(x) for x in Q]==[73,78]
for p,q in zip(P,Q):assert {e for e in q if e[1]<28}==p
E=Q[0]|Q[1];row={i for i,j in E if j==28};assert row=={1,3,7,16,19,22,23}
expected={(p,x) for p in (0,1) for x in combinations(range(25,28),2)}
seen=set()
for c in C:
 p,e=c['page'],tuple(c['comparison']);seen.add((p,e))
 X=c['paths'];ends={x for path in X for x in (path[0],path[-1])}
 interior=[x for path in X for x in path[1:-1]]
 assert len(interior)==len(set(interior)) and not ends.intersection(interior)
 assert all(len(path)==len(set(path)) for path in X)
 used={tuple(sorted((i,j))) for path in X for i,j in zip(path,path[1:])}
 assert used<=P[p]|{e} and e in used
 edges={tuple(sorted((path[0],path[-1]))) for path in X}
 assert len(edges)==len(X)==9 and c['kind']=='K33'
 assert any({tuple(sorted((i,j))) for i in S for j in ends-set(S)}==edges for S in combinations(ends,3)) and len(ends)==6
assert seen==expected
def proper(w,k):
 return len(w)==29 and set(w)<=set(range(k)) and all(w[i]!=w[j] for i,j in E)
for k in (8,9):assert proper(D[f'word{k}'],k)
L=set(range(1,8));R=set(range(8,15))
assert all(set(combinations(sorted(q),2))<=E for q in (L,R))
assert {(0,i) for i in L-{7}}<=E
guard={g for g in range(15,25)};coreE={(i,j) for i,j in E if j<15}
Afor=[{j for i,j in E if i==u and j in guard} for u in range(15)]
taps=[{i for i,j in E if j==r} for r in range(25,28)]
out0={'0012212345':{5,7,8},'0010111212':set(range(3,9)),'0011101212':set(range(3,9))}
assert len(D['reader_outputs'])==6
for key,W in D['reader_outputs'].items():
 G=dict(zip(range(15,25),map(int,key)))
 hit=[{G[j] for j in q} for q in Afor]
 H=set.intersection(*hit);assert len(H)==2
 P0=set(range(9));C0=P0-H
 def allowed(Q):
  q=sorted(Q)
  for w in permutations(C0):
   if all(c not in hit[i] for i,c in zip(q,w)):yield dict(zip(q,w))
 right=list(allowed(R));out=set();hinges=set()
 if key!='0012212345':
  assert all({G[i] for i in t if i in G}==H for t in taps)
  assert all(t& R==R-{u} for t,u in zip(taps,(11,8,9)))
  right=[r for r in right if (r[11],r[8],r[9])==(3,4,5)]
 for l in allowed(L):
  y=l[7]
  if y in hit[0] or (key=='0012212345' and y!=6):continue
  for r in right:
   w={0:y}|l|r|G
   if any(w[i]==w[j] for i,j in coreE):continue
   if key!='0012212345':
    if not all(c not in {w[i] for i in t} for t,c in zip(taps,(3,4,5))):continue
   elif not all(P0-{w[i] for i in t} for t in taps):continue
   out|=P0-{w[i] for i in row}
   hinges.add(y==r[11])
 assert out==out0.get(key,{0,4,5,6,7,8}) and set(map(int,W))==out
 if key not in out0:assert hinges=={True}
 for a,w in W.items():
  assert proper(w,9) and ''.join(map(str,w[15:25]))==key and int(a)==w[28]
  assert (w[7]==6 if key=='0012212345' else tuple(w[25:28])==(3,4,5))
 print(key,sorted(out),'hinge possibilities',sorted(hinges))
