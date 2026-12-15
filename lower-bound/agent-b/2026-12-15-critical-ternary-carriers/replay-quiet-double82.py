"""Replay the alternate-quiet double cover and its incomparable exact atlas."""
from itertools import combinations
from importlib import import_module
C=import_module('replay-critical-packet')
D=C.load('double-cover82-quiet.json')
W=C.load('double82-quiet-profiles.json')
F=C.load('double82-quiet-compression.json')
J=import_module('check-quiet-hybrid82')
E,P=C.verify(D,23,116,9)
old=set(map(tuple,C.load('critical-donor-17.json')['edges']))
assert {e for e in E if e[1]<17}==old
T=D['guards'];assert T==list(range(17,23))
N={g:{u for u,v in E if v==g}for g in T}
for G in (T[:3],T[3:]):
 assert sorted(u for g in G for u in N[g])==list(range(17))
assert [[u for u in T if not any(u in e for e in p)]for p in P]==[[17],[20]]
def parts(n):
 if n==0:yield ()
 else:
  for S in parts(n-1):
   for x in range(max(S,default=-1)+2):yield S+(x,)
X=sorted({S for m in range(1,7)for S in combinations(T,m)if set.union(*(N[g]for g in S))==set(range(17))},key=len)
L=[list(Y)for i,Y in enumerate(X)if not any(set(A)<set(Y)for A in X[:i])]
assert sorted(L)==sorted(D['minimal_covers']) and len(L)==3
U={''.join(map(str,w))for w in parts(6)}
bad={z for z in U if any(len({z[g-17]for g in S})==1 for S in L)}
extra=['011022','011100','011122','011200','011233']
assert len(bad)==30 and set(W['cover_cut'])==bad and W['additional']==extra
adj=[[g-17 for g in T if u in N[g]]for u in range(17)]
for z in extra:
 ok,c=J.rec_words(old,adj,list(map(int,z)))
 assert not ok
 print('extra',z,c,'states')
assert set(W['words'])==U-bad-set(extra)
for z,w in W['words'].items():
 assert len(w)==23 and all(0<=c<9 for c in w)and all(w[u]!=w[v]for u,v in E)
 assert z==''.join(str(w[u])for u in T)
Q=C.load('double82-profiles.json')['words']
assert len(set(Q)-set(W['words']))==len(set(W['words'])-set(Q))==7
k=lambda z,e:z[e[0]-17]==z[e[1]-17]
O=bad|set(extra)
assert all(any(k(z,e)for e in F['edges'])for z in O)
assert all(not all(k(z,e)for z in O)for e in combinations(T,2))
for e,j,path in zip(F['edges'],F['pages'],F['paths'],strict=True):
 assert tuple(e)==(path[0],path[-1]) and not set(path[1:-1])&set(T)
 assert all(C.key(u,v)in P[j]for u,v in zip(path,path[1:]))
assert len(set(F['pages']))==2
def norm(z):
 names={}
 return ''.join(str(names.setdefault(c,len(names)))for c in z)
ports=[18,19,21,22]
assert {norm(z[g-17]for g in ports)for z in W['words']}=={''.join(map(str,z))for z in parts(4)}-{'0000','0011'}
print('alternate quiet [58+58]: exact 168-word atlas, incomparable (7 each), drawn 2-edge bypass')
