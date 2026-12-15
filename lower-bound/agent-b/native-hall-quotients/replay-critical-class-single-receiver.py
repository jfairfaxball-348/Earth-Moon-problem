"""Replay donor, native single receiver, and its induced-list eight-critical core."""
from pathlib import Path
from itertools import combinations
import json,sys,networkx as nx
D,G,H=(json.loads(Path(p).read_text())for p in sys.argv[1:])
def edge(g):return {tuple(e)for e in g['edges']}
def pages(g):
 E=edge(g);P=[set(map(tuple,p))for p in g['pages']]
 assert not P[0]&P[1] and E==P[0]|P[1]
 assert all(nx.check_planarity(nx.Graph(sorted(p)))[0]for p in P)
 return P
def word(w,n,k,E):
 assert len(w)==n and set(w)==set(range(k)) and all(w[u]!=w[v]for u,v in E)
assert (D['n'],G['n'],H['n'])==(37,38,17)
E=edge(G);B=edge(D);P=pages(G)
assert list(map(len,P))==[99,102] and len(E)==201
assert max(map(len,nx.find_cliques(nx.Graph(E))))==7
word(G['word9'],38,9,E)
S,T=map(set,G['classes']);assert S=={2,13,21,32} and T=={10}
R=set(G['taps']);assert len(R)==9 and E==B|{(u,37)for u in R}
assert R&S and R&T
W={int(u):w for u,w in G['deletion_words'].items()}
assert set(W)==R
for u,w in W.items():
 word(w,38,9,E-{(u,37)})
 assert {v for v in range(37)if w[v]==7}==S
 assert {v for v in range(37)if w[v]==8}==T
old=H['old_labels'];A=edge(H);assert len(A)==67 and len(set(old))==17
assert set(old)<set(range(38))-(S|T) and 37 in old
Q=pages(H)
assert [{(old[u],old[v])for u,v in p}<=q for p,q in zip(Q,P)]==[True,True]
assert list(map(len,Q))==[30,37]
word(H['word8'],17,8,A)
assert {tuple(t)for t,w in H['deletion_words']}==A and len(H['deletion_words'])==67
for e,w in H['deletion_words']:word(w,17,7,A-{tuple(e)})
# Any hypothetical seven-word can name the K7 colours in this order.
J=H['clique'];assert len(set(J))==7 and set(combinations(sorted(J),2))<=A
adj=[set()for u in range(17)]
for u,v in A:adj[u].add(v);adj[v].add(u)
L={u:127^sum(1<<i for i,v in enumerate(J)if v in adj[u])for u in set(range(17))-set(J)}
nodes=0
def exists(L):
 global nodes
 nodes+=1
 if not L:return True
 u=min(L,key=lambda v:(L[v].bit_count(),-len(adj[v]),v))
 mask=L[u]
 while mask:
  bit=mask&-mask;mask^=bit
  tail={v:(m&~bit if v in adj[u] else m)for v,m in L.items()if v!=u}
  if all(tail.values()) and exists(tail):return True
 return False
assert not exists(L)
print('17/67 [30+37] eight-critical core; exhausted seven-word search in',nodes,'nodes.')
print('38/201 [99+102] exact-nine receiver rejects the two old classes; all nine tap deletions restore lifts.')
