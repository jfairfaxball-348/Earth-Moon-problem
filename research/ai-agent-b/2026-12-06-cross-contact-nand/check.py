"""Two new cross contacts yield precisely a NAND on two of four flags."""
import itertools,json
from pathlib import Path
import networkx as nx
p=Path(__file__).resolve().parent
def load(x):return json.loads((p/x).read_text())
def edge(u,v):return tuple(sorted((u,v)))
def get(z):
 n=z['n'];P=[set(map(tuple,z[f'edges_part{i}']))for i in (1,2)]
 assert not P[0]&P[1]
 for W in P:
  G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(W);q,R=nx.check_planarity(G);assert q;R.check_structure()
 return n,P,P[0]|P[1]
z=load('control.json');old=load('source.json');n,P,E=get(z);n0,Q,F=get(old)
U=list(map(tuple,z['ports']));assert U==list(map(tuple,old['ports']))and n==n0==14 and len(F)==45 and E-F=={(0,13),(7,9)} and F<E
assert not set(U)&E and len(E)==47
# Replay the old, full four-flag negative clause.
C={u:u for u in range(n)}
for u,v in U:C[v]=u
assert {edge(C[u],C[v])for u,v in F}==set(itertools.combinations(sorted(set(C.values())),2))and len(set(C.values()))==10
def words(r,S):
 X={}
 for b,c in r['phase_projection']:
  assert len(c)==n and max(c)<9 and min(c)>=0 and all(c[u]!=c[v]for u,v in S)
  assert tuple(int(c[u]==c[v])for u,v in U)==tuple(b);X[tuple(b)]=c
 return set(X)
rows=set(itertools.product((0,1),repeat=4))
assert words(old,F)==rows-{(1,1,1,1)}
X=words(z,E);K={b for b in rows if b[0] and b[2]};assert X==rows-K
for b in K:
 # Identifying true pairs and drawing false-pair edges merely
 # records the imposed colour equalities and inequalities.
 D={u:u for u in range(n)}
 for (u,v),k in zip(U,b):
  if k:D[v]=u
 W={edge(D[u],D[v])for u,v in E|{e for e,k in zip(U,b)if not k}}
 G=nx.Graph(list(W));assert max(map(len,nx.find_cliques(G)))==10
print('Physical cross-contact NAND:',n,len(E),'edges;',len(X),'literal flag words and four conditional K10 obstructions.')
