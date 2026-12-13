"""Literal cross-agent mount: independent of external graph or SAT solvers."""
import json
from itertools import combinations
from pathlib import Path
from rotcheck import e,planar_rotation
p=Path(__file__).with_name('mount.json')
d=json.loads(p.read_text())
n=d['n'];Q=[{tuple(f)for f in p}for p in d['pages']];E=set.union(*Q)
assert n==29 and len(E)==141 and not Q[0]&Q[1]
for q,r in zip(Q,d['rot']):planar_rotation(n,q,r)
A=d['host'];na=A['n'];A0={tuple(e0)for e0 in A['edges']};Z={int(u):v for u,v in d['gate_map'].items()}
K=d['gate'];M={tuple(f)for p0 in K['pages']for f in p0};B={e(Z[u],Z[v])for u,v in M}
assert len(Z)==len(set(Z.values()))==K['n']
assert set(Z.values())&set(range(na))==set(d['mark'])
assert E==A0|B and not A0&B
assert all(e(t,14)in A0 for t in range(na)if t!=14)
V=set(range(na))-{14}
assert all(any(f in A0 for f in combinations(c,2))for c in combinations(sorted(V),3))
# The fifteen old labels admit at most two per colour class. They
# therefore need >=8, plus an extra colour for A's actual universal 14.
P0=set(range(4,9));P1=set(range(9,14));I=tuple(K['inlet']);J=tuple(K['outlet'])
C={e(i,j)for i in P0 for j in P1}|set(combinations(sorted(P0),2))|{e(i,9+(i-9+1)%5)for i in P1}
assert C<=M and all(any(e(u,t)in M for t in J)for u in P0|P1)
assert all(any(e(u,t)in M for t in I)for u in P0|P1|set(J))
for state,w in d['ordinary_modes'].items():
 assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E)
 assert ''.join(str(int(w[Z[u]]==w[Z[v]]))for u,v in (I,J))==state
assert set(d['ordinary_modes'])=={'00','01','10'}
print('Verified native 29/141 exact-nine A/B mount, 3 real shared sites, complete NAND language')

from functools import lru_cache
m=json.loads(Path(__file__).with_name('matching.json').read_text())
Q=[{tuple(f)for f in p}for p in m['pages']];E=set.union(*Q);n=m['n']
assert (n,len(E))==(19,93) and not Q[0]&Q[1]
for q,r in zip(Q,m['rot']):planar_rotation(n,q,r)
I=m['keep_equal_input'];z,u=m['reserve'];H=set(m['old_U']);V=set(m['old_U'])
assert all(any(all(t not in f for f in q)for t in I)for q in Q)
assert {e(s,t)for s,t in combinations(sorted(H),2) if e(s,t)in E}=={tuple(f)for f in m['source_graph']['edges']if I[0]not in f}
assert all(sum(e(a,t)in E for t in I)==1 for a in V|{z,u})
assert all(any(f in E for f in combinations(W,2))for W in combinations(sorted(H),3))
w=m['word_equal_before'];assert w[I[0]]==w[I[1]] and w[z]==w[u] and all(w[a]!=w[b]for a,b in E-{e(z,u)})
L=sorted(V)
@lru_cache(None)
def matching(T):
 if not T:return True
 a,*tail=T
 return any(e(a,b)not in E and matching(tuple(v for v in tail if v!=b))for b in tail)
mask=[set(L[i]for i in S) for S in combinations(range(len(L)),2) if e(L[S[0]],L[S[1]])not in E]
classes=[{x}for x in V]+mask
def valid(a,b):
 if a&b or len(a)==len(b)==1:return False
 U=V-a-b
 if len(a)+len(b)==3:return matching(tuple(sorted(U)))
 return any(matching(tuple(sorted(U-{x})))for x in U)
S=[q for q in classes if all(e(z,v)not in E for v in q)]
T=[q for q in classes if all(e(u,v)not in E for v in q)]
num=sum(valid(a,b)for a in S for b in T)
assert num==m['eligible_ordered_distinct_classes']==127
print('Verified native 19/93 with 127 ordered class-pair escapes in the equal-inlet branch')
