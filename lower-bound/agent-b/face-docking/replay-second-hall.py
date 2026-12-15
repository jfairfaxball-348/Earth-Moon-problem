"""Verify two distinct Hall rejections at the same physical clique site."""
import itertools as it
from functools import lru_cache
import json
from pathlib import Path
import sys
from replay import rotations, clique8, check_chain

a,d=(json.loads(Path(p).read_text())for p in sys.argv[1:])
g=a['both']; n=51;b=41
assert g['n']==d['n']==n and d['status']=='CONTROL'
F,E=(set(map(tuple,x['edges']))for x in (g,d))
p,q=([set(map(tuple,p))for p in x['pages']]for x in (g,d))
assert E==F|{(3,47)} and len(F)==271 and len(E)==len(d['edges'])==272
assert p[0]|p[1]==F and not p[0]&p[1] and q==[p[0],p[1]|{(3,47)}]
assert list(map(len,q))==[136,136]
assert all(0<=u<v<n for u,v in E)
for G,T in ((g,p),(d,q)):
 assert len(G['rot'])==2
 for x,r in zip(T,G['rot']):rotations(x,r,n)
 w=G['word9'];assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in T[0]|T[1])
assert not clique8(E,n)
H={z for z in E if z[1]<b};check_chain({'blocks':a['donor_blocks']},H,b)
assert {z for z in E if z[0]>=b}==set(it.combinations(range(41,44),2))|set(it.combinations(range(44,51),2))|{(43,46)}
s=d['before']; assert len(s)==n and s[:41]==d['blocked'] and all(s[u]!=s[v]for u,v in F)
W=[g['blocked'][:b],d['blocked']]
X=[(2,47),(3,44),(3,45),(3,47)]
def counts(G,w):
 assert len(w)==b and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in H)
 L={v:{c for c in range(9) if c not in {w[u]for u in range(b)if(u,v)in G}}for v in range(b,n)}
 @lru_cache(None)
 def f(v,used,last):
  if v==n:return 1
  return sum(f(v+1,used|(1<<c),last)for c in L[v]if not(used>>c&1) and not(v==46 and c==last))
 return sum(f(44,0,t[2])for t in it.product(*(L[v]for v in range(41,44))) if len(set(t))==3)
assert [[counts(F,w),counts(E,w),*[counts(E-{z},w)for z in X]] for w in W]==[
 [0,0,1152,1440,1152,0],[7296,0,0,9120,7296,7296]]
assert all({0,1,2}<={d['blocked'][u]for u in range(b)if(u,v)in E}for v in range(44,51))
print('51/272, 136+136, exact nine; two incomparable Hall modes on one planar split')
