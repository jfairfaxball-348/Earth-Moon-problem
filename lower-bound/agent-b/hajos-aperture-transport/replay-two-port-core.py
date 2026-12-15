"""Literal compact paired-port rule and explicit drawing checks."""
import json,sys
from itertools import combinations,product
import networkx as nx
A,B=[json.load(open(x))for x in sys.argv[1:3]]
def chk(D):
 n=D['n'];E=set(map(tuple,D['edges']));P=[set(map(tuple,p))for p in D['pages']]
 assert E==P[0]|P[1] and not P[0]&P[1] and len(E)==len(D['edges']) and D['status']=='CONTROL'
 for R,p in zip(D['rot'],P):
  Q=nx.PlanarEmbedding();Q.set_data(dict(enumerate(R)));Q.check_structure();assert {tuple(sorted(e))for e in Q.edges}==p
 w=D['word9'];assert len(w)==n and max(w)<8 and all(w[u]!=w[v]for u,v in E)
 return E,P
E,P=chk(A);F,Q=chk(B)
assert list(map(len,P))==[21,22] and A['n']==10 and len(E)==43
g0,g1=map(tuple,A['ports']);assert g0==(0,1) and g1==(6,7)
assert set(combinations(range(10),2))-E=={g0,g1}
assert B['n']==11 and len(F)==50 and F-E=={(u,10)for u in B['taps']} and len(B['taps'])==7
assert B.get('rephase') is None or len(B['rephase'])==2
assert min(sum(10 in e for e in p)for p in Q)==2
# Every colour class can contain only one site or one complete port pair.
# Explicitly realize all states with the exact minimum number of hues.
for bits in product((0,1),repeat=2):
 w=list(range(10))
 for (u,v),b in zip(A['ports'],bits):
  if not b:w[v]=w[u]
 h=list(dict.fromkeys(w));w=[h.index(c)for c in w]
 assert len(set(w))==8+sum(bits) and all(w[u]!=w[v]for u,v in E)
 q=[c for c in range(8+sum(bits))if c not in {w[v]for v in B['taps']}]
 assert q
 w.append(q[0]);assert all(w[u]!=w[v]for u,v in F)
# Add either absent pair back: select eight other representatives plus
# one endpoint of the other absent pair, giving a literal K9.
for own,other in [(g0,g1),(g1,g0)]:
 U=set(range(10))-{other[0]}
 assert set(combinations(sorted(U),2))<=E|{own}
print('10/43 [21+22], 11/50 extension. Exact minimum 8 + number of unequal port pairs.')
