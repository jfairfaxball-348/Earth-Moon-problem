"""Two-arm OR followed by a second gate; verify three realised projected modes."""
from functools import lru_cache
from itertools import combinations, product
import json
from pathlib import Path
import sys
from replay import rotations, clique8, check_chain

A,G=(json.loads(Path(p).read_text())for p in sys.argv[1:])
B=A['linked'];n=51; b=41
E,F=(set(map(tuple,g['edges']))for g in (B,G))
P,R=([set(map(tuple,p))for p in g['pages']]for g in (B,G))
assert F==E|{(3,49)} and len(E)==272 and len(F)==len(G['edges'])==273
assert R==[P[0],P[1]|{(3,49)}] and not R[0]&R[1] and R[0]|R[1]==F
assert G['n']==n and list(map(len,R))==[136,137] and G['status']=='CONTROL'
assert all(0<=u<v<n for u,v in F) and not clique8(F,n)
for p,r in zip(R,G['rot']):rotations(p,r,n)
w=G['word9']; assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in F)
check_chain({'blocks':A['donor_blocks']},{z for z in F if z[1]<b},b)
C=range(44,51); T=range(41,44)
N={v:{u for u in range(44)if(u,v)in F} for v in C}
assert list(N.values())==[{2,3,11,28},{2,3,15},{11,15,16,21,24,43},{2,3,16,28},{16,21,28},{3,5,16,20},{2,5,9,28}]
assert {(2,3),(11,16)}<=F
assert {z for z in F if z[0]>=41}==set(combinations(T,2))|set(combinations(C,2))|{(43,46)}
ds=sorted(map(len,N.values()),reverse=True)
assert all(ds[r-1]<10-r for r in range(1,7))
def whues(w,S):return {w[v]for v in S}
def count(E,w):
 assert len(w)==b and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E if v<b)
 L={v:set(range(9))-whues(w,{u for u in range(b)if(u,v)in E})for v in range(b,n)}
 tt=[t for t in product(*(L[v]for v in T))if len(set(t))==3]
 @lru_cache(None)
 def f(v,used,last):
  if v==n:return 1
  return sum(f(v+1,used|(1<<c),last)for c in L[v]if not(used>>c&1) and not(v==46 and c==last))
 return sum(f(44,0,t[2])for t in tt),{t[2]for t in tt}
def classify(w):
 val,U=count(F,w)
 if not U:return 'triangle'
 S=whues(w,N[48]); c=whues(w,N[46]-{43})
 if len(S)!=3 or not all(S<=whues(w,N[v])for v in (44,45,50)):return 'accept'
 if not all(S<=c|{p}for p in U):return 'accept'
 h,=S-whues(w,{16,28})
 arm=2 if w[2]==h else (3 if w[3]==h else 0)
 gap=S-whues(w,{5,16,20})
 if arm and not gap:return (arm,'old49')
 if arm and gap=={w[3]}:
  assert arm==3
  return (arm,'new49')
 return 'accept'
W=[A['mode_two']['blocked'][:b], A['mode_three']['blocked'][:b], G['blocked']]
assert [classify(w)for w in W]==[(2,'old49'),(3,'old49'),(3,'new49')]
assert all(count(F,w)[0]==0 for w in W)
assert classify(G['word9'][:b])=='accept'
s=G['before'];assert len(s)==n and s[:b]==W[-1] and all(s[u]!=s[v]for u,v in E)
assert count(E,W[-1])[0]>0
record=[[count(H,w)[0]for H in (E,F,F-{(2,47)},F-{(3,47)},F-{(3,49)})]for w in W]
assert record==[[0,0,1152,0,0],[0,0,0,7968,0],[13248,0,0,11250,13248]]
print('51/273, pages 136+137, three realised disjoint Hall modes:',record)
