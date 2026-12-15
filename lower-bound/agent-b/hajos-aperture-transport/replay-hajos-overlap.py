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
A,B,D=[json.load(open(f,encoding='utf-8')) for f in sys.argv[1:4]]
P,Q,R=pages(A),pages(B),pages(D); E=R[0]|R[1]; E0=P[0]|P[1]
assert [A['n'],B['n'],D['n']]==[37,38,39] and len(E)==202
assert [len(q) for q in Q]==[95,99] and [len(q) for q in R]==[97,105]
t=(15,17);assert t in P[1] and B['transfer']==[1,list(t)]
assert [{e for e in q if e[1]<37}for q in Q]==[P[0]|{t},P[1]-{t}]
assert all(q=={e for e in r if e[1]<38} for q,r in zip(Q,R))
F,G=map(set,(D['first_row'],D['second_row']));I=F&G
assert F=={0,2,3,5,8,11,13,15,20} and G=={0,2,3,5,11,15,20,37} and I==set(D['common'])
def hajo(left,right,x,y,h):
    # two cliques of the same size minus one edge through their
    # common hinge, with a bridge between the deleted ends
    def pair(a,b):return tuple(sorted((a,b)))
    A={pair(a,b)for a,b in combinations(left+[h],2)}-{pair(h,x)}
    B={pair(a,b)for a,b in combinations(right+[h],2)}-{pair(h,y)}
    return A|B|{pair(x,y)}
assert {e for e in E if set(e)<=F}==hajo([0,2,3,8],[11,13,15,20],2,15,5)
assert {e for e in E if set(e)<=I}==hajo([0,2,3],[11,15,20],2,15,5)
assert {e for e in E if set(e)<=G}=={e for e in E if set(e)<=I}|{(u,37)for u in I}
assert E-E0=={(u,37)for u in F}|{(u,38)for u in G}
for w in (D['word9'],D['simultaneous_minimum_word']):
    assert len(w)==39 and set(w)<=set(range(9)) and all(w[i]!=w[j] for i,j in E)
w=D['simultaneous_minimum_word']
assert {w[i]for i in F}==set(range(5)) and {w[i]for i in G}=={0,1,2,3,5}
assert w[37]==5
print('38/194 and 39/202 planar and the exact nonclique quota / four-hue overlap certificates replay.')
