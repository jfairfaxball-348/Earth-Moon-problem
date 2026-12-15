"""Replay the native rank-seven aperture and its full palette-size ladder."""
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
A,D,F=[json.load(open(f,encoding='utf-8')) for f in sys.argv[1:4]]
P,Q=pages(A),pages(D);E=Q[0]|Q[1]
assert A['n']==40 and D['n']==41 and [len(q)for q in Q]==[105,112]
moving=[{tuple(e)for e in q}for q in D['transfers']]
assert moving==[{(8,37)},{(0,2)}]
assert [{e for e in q if e[1]<40}for q in Q]==[(P[i]-moving[i])|moving[1-i]for i in (0,1)]
C=D['rank7_body'][:5];K=D['rank7_body'][5:]
assert C==[0,2,15,20,5] and K==[37,38,39,40]
row=set(C+K[:-1])
assert E-(P[0]|P[1])=={(i,40) for i in row}
R={tuple(sorted((i,j)))for i,j in zip(C,C[1:]+C[:1])}
R|=set(combinations(K,2))|{(i,j)for i in C for j in K}
assert {e for e in E if set(e)<=set(C+K)}==R
def proper(w):
    assert len(w)==41 and set(w)<=set(range(9)) and all(w[i]!=w[j]for i,j in E)
proper(D['word9'])
assert set(D['pentagon_modes'])=={'3','4','5'}
for key,w in D['pentagon_modes'].items():
    proper(w)
    assert len({w[i]for i in C})==int(key) and len({w[i]for i in C+K})==4+int(key)
print('41/217, 105+112, actual K4 join C5 and all three native palette-size witnesses.')

S=pages(F);T=S[0]|S[1]
assert F['n']==42 and [len(p)for p in S]==[111,115]
V=[{tuple(e)for e in q}for q in F['transfers']]
assert V==[{(0,4)},{(4,7),(15,20)}]
assert [{e for e in s if e[1]<41}for s in S]==[(Q[i]-V[i])|V[1-i] for i in (0,1)]
assert T-E=={(i,41)for i in C+K}
w=F['word9'];assert len(w)==42 and set(w)<=set(range(9)) and all(w[i]!=w[j]for i,j in T)
for key,z in D['pentagon_modes'].items():
    l=set(range(9))-{z[i]for i in C+K}
    assert bool(l)==(key!='5')
    if l:
        w=z+[min(l)]
        assert all(w[i]!=w[j]for i,j in T)
print('42/226, 111+115: all size-five modes are vetoed; both size-three and size-four witnesses lift.')
