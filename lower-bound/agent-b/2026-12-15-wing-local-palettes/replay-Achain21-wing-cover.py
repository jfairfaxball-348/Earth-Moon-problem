"""Replay the two exact mixed relations using local colour counts, not SAT."""
from pathlib import Path
from itertools import combinations
import json,networkx as nx
P=Path(__file__).resolve().parent
load=lambda f:json.loads((P/f).read_text())
def e(a,b):return tuple(sorted((a,b)))
def es(x):return set(map(tuple,x))
R=load('Achain21-source-proof.json')
F=es(R['base_edges']);N=set(combinations(range(11),2))-F;U={u for q in N for u in q}
assert len(N)==len(U)==5 and all(sum(u in q for q in N)==2 for u in U)
# F = K6 join C5, which needs nine colours. Each deleted wing therefore
# needs at least eight, and in any <=8-colouring its cut ends agree.
L,M=R['blocks'];f,g=map(tuple,R['deleted_edges']);bridge=tuple(R['bridge'])
assert len(L)==len(set(L))==len(M)==len(set(M))==11 and set(L)&set(M)=={2}
A={e(L[i],L[j])for i,j in F}; B={e(M[i],M[j])for i,j in F}
assert f==(2,5) and g==(2,13) and bridge==(5,13) and f in A and g in B
old=(A-{f})|(B-{g})|{bridge};assert len(old)==99 and old==es(R['edges'])
D=load('double-cover-Achain21-best.json');E=es(D['edges']);Q=[es(q)for q in D['pages']];T=D['guards']
assert D['n']==27 and len(E)==141 and list(map(len,Q))==[72,69]
assert {e for e in E if e[1]<21}==old and not any(u>=21 for u,v in E)
assert Q[0]|Q[1]==E and not Q[0]&Q[1] and max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))==7
for j,q in enumerate(Q):
 H=nx.PlanarEmbedding();H.set_data(dict(enumerate(D['rot'][j])));H.check_structure()
 assert {e(a,b)for a,b in H.edges}==q
 G=nx.Graph(sorted(q));G.add_nodes_from(range(27))
 assert nx.check_planarity(G)[0]
N={v:{u for u,a in E if a==v}for v in T}
for U in (T[:3],T[3:]):
 assert sorted(u for v in U for u in N[v])==list(range(21))
assert all(D['word9'][u]!=D['word9'][v]for u,v in E)
def words(i):
 if i==0:yield ''
 else:
  for w in words(i-1):
   for j in range(max(map(int,w),default=-1)+2):yield w+str(j)
S=[([21,23,24,26],{'0000','0011'}),([21,23,25,26],{'0011'})]
for (T,dead),entry in zip(S,load('Achain21-double-fourports.json'),strict=True):
 assert entry['ports']==T and set(entry['word9'])==set(words(4))-dead
 for p,w in entry['word9'].items():
  assert len(w)==27 and all(0<=x<9 for x in w)and all(w[u]!=w[v]for u,v in E)
  assert p==''.join(str(w[v])for v in T)
 hue0=set.union(*(N[v]for v in T[:2]));hue1=set.union(*(N[v]for v in T[2:]))
 assert set(L)<=hue0
 if '0000'in dead:assert hue0|hue1==set(range(21))
 if set(L)<=hue1:
  # The first wing has at most seven available colours, impossible.
  assert T[-2]==25
 else:
  # At most eight colours in the first wing, so root 2 equals site 5.
  # Site 5 avoids the second hue, hence root 2 avoids it too. This
  # excludes that hue from the whole second wing, including root 2.
  assert T[-2]==24 and 5 in hue1 and set(M)-{2}<=hue1
  # Both wings now equate their own endpoints to root 2, contradicting bridge.
 print(T,'exact',len(entry['word9']),'pattern atlas, local wing proof')
