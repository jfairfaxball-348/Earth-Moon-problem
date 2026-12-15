"""Cross-replay the 51/274 simultaneous three-link Hall obstruction."""
import itertools as it
import json
from functools import lru_cache
from pathlib import Path
import sys
from replay import rotations, clique8, check_chain

a,B,D=(json.loads(Path(f).read_text())for f in sys.argv[1:])
A=a['extension'];Ax=(8,45);Bx=(3,49);z=(43,46)
U,V,E=(set(map(tuple,g['edges']))for g in (A,B,D))
P,Q,R=([set(map(tuple,p))for p in g['pages']]for g in (A,B,D))
assert U-V=={Ax} and V-U=={Bx} and E==U|V
assert R==[P[h]|Q[h]for h in (0,1)] and not R[0]&R[1] and R[0]|R[1]==E
assert len(E)==len(D['edges'])==274 and D['n']==51 and D['status']=='CONTROL'
assert len(D['rot'])==2 and list(map(len,R))==[136,138]
for p,r in zip(R,D['rot']):rotations(p,r,51)
s=D['word9'];assert len(s)==51 and set(s)==set(range(9)) and all(s[u]!=s[v]for u,v in E)
assert not clique8(E,51)
H={e for e in E if e[1]<41};check_chain({'blocks':a['donor_blocks']},H,41)
T=range(41,44); K=range(44,51)
assert {e for e in E if e[0]>=41}==set(it.combinations(T,2))|set(it.combinations(K,2))|{z}
S={v:{u for u in range(44)if(u,v)in E}for v in K}
ds=sorted(map(len,S.values()),reverse=True)
assert ds==[6,4,4,4,4,4,3]
assert all(ds[r-1]<10-r for r in range(1,6))
assert S[44]=={2,3,11,28} and S[47]=={2,3,16,28} and (11,16)in H
assert S[48]=={16,21,28}
def check(w,F):
 assert len(w)==41 and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in H)
 L={v:set(range(9))-{w[u]for u in range(41)if(u,v)in F}for v in range(41,51)}
 TT=[s for s in it.product(*(L[v]for v in T))if len(set(s))==3]
 @lru_cache(None)
 def go(v,mask,h):
  if v==51:return 1
  return sum(go(v+1,mask|1<<c,h)for c in L[v]if not(mask>>c&1) and not(v==46 and z in F and c==h))
 ct=sum(go(44,0,g[2])for g in TT)
 if F==E:
  P={w[u]for u in S[48]}
  test=(len(P)==3 and all(P<=set(range(9))-L[v]for v in K if v!=46)
      and all(P<=(set(range(9))-L[46])|{g[2]}for g in TT))
  assert bool(ct)==bool(TT and not test)
 return ct
[d]=D['both_required'];w=d['word'];assert d['forced']==0
assert all(len(t)==51 and t[:41]==w and all(t[u]!=t[v]for u,v in F)for t,F in [(d['A_only'],U),(d['B_only'],V)])
counts=[check(w,E-{e for e,flag in zip((Ax,Bx,z),bits)if not flag})for bits in it.product((0,1),repeat=3)]
assert counts==[2896,1348,1128,432,1960,412,696,0]
assert check(A['blocked'],E)==check(B['blocked'],E)==0 and check(s[:41],E)>0
print('51/274 exact nine; all three edges jointly indispensable:',counts)
