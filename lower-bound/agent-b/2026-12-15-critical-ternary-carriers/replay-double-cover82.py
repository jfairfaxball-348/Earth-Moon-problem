"""Verify the literal double cover, all live port words and the exact omitted words."""
import json
from itertools import combinations
from pathlib import Path
from importlib import import_module
C=import_module('replay-critical-packet')
H=import_module('check-hybrid82')
D=C.load('double-cover82-best.json')
Z=C.load('double82-profiles.json');A=C.load('double82-compression.json')
E,P=C.verify(D,23,116,9);B=C.load('critical-donor-17.json');T=D['guards']
old=set(map(tuple,B['edges']))
assert T==list(range(17,23)) and {e for e in E if e[1]<17}==old
assert not any(set(e)<=set(T)for e in E)
N={i:{u for u,v in E if v==i}for i in T}
for G in (T[:3],T[3:]):
 assert sorted(u for i in G for u in N[i])==list(range(17))
covers=[frozenset(S)for k in range(1,7)for S in combinations(T,k)
        if set.union(*(N[i]for i in S))==set(range(17))]
minimal=[S for i,S in enumerate(covers)if not any(X<S for X in covers[:i])]
assert set(minimal)==set(map(frozenset,D['minimal_covers'])) and len(minimal)==5
def partitions(n):
 if n==0:yield ()
 else:
  for z in partitions(n-1):
   for k in range(max(z,default=-1)+2):yield z+(k,)
I={u:i for i,u in enumerate(T)}
U={''.join(map(str,z))for z in partitions(6)}
bad={z for z in U if any(len({z[I[u]]for u in S})==1 for S in minimal)}
assert len(U)==203 and len(bad)==34 and set(Z['cover_cut'])==bad
assert Z['additional']==['001101'] and not bad&{'001101'}
for s,w in Z['words'].items():
 assert len(w)==23 and all(0<=x<9 for x in w) and all(w[u]!=w[v]for u,v in E)
 assert s==''.join(str(w[u])for u in T)
assert set(Z['words'])==U-bad-{'001101'} and len(Z['words'])==168
F=set(map(tuple,A['edges']));paths=A['paths'];J=A['pages'];used=[set(),set()]
for e,p,j in zip(A['edges'],paths,J,strict=True):
 assert tuple(e)==(p[0],p[-1]) and not (set(p[1:-1])&set(T)) and j in (0,1)
 assert all(C.key(u,v)in P[j]for u,v in zip(p,p[1:]))
 assert not used[j]&set(p[1:-1]);used[j]|=set(p[1:-1])
def hits(F):return all(any(z[I[a]]==z[I[b]]for a,b in F)for z in bad|{'001101'})
assert len(F)==3 and hits(F)
assert all(not hits(Q)for Q in combinations(combinations(T,2),2))
print('23/116, exact nine: two native covers, 168 words and 35 exclusions; 3-edge bypass minimal and drawn')
