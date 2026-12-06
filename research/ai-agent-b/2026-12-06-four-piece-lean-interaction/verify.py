"""Replay the four essential interaction groups and both actual planar pages."""
import itertools,json
from pathlib import Path
import networkx as nx
D=Path(__file__).parent
def e(u,v):return (min(u,v),max(u,v))
def pages(z):
 n=z['n'];P=[]
 for j in (1,2):
  W=list(map(tuple,z[f'edges_part{j}']));assert len(W)==len(set(W))and all(0<=u<v<n for u,v in W)
  G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(W)
  ok,R=nx.check_planarity(G);assert ok;R.check_structure()
  P.append(set(W))
 assert not P[0]&P[1];return P
def proper(c,E,n):
 return len(c)==n and all(h in range(9)for h in c)and all(c[u]!=c[v]for u,v in E)
def norm(C):
 X={};return tuple(X.setdefault(x,len(X))for x in C)
z=json.loads((D/'control.json').read_text());d=json.loads((D/'a-page-delta.json').read_text())
p=json.loads((D.parent/'2026-12-06-two-triangles-and-path-ternary'/'control.json').read_text());P=pages(p);E0=P[0]|P[1];Q=pages(z);E=Q[0]|Q[1];n=z['n']
B=z['blocks'];U=set(sum(B,[]));W=set(range(n))-U
I={u:i for i,Y in enumerate(B)for u in Y}
for j in (0,1):
 A=set(map(tuple,d['page_delete'][j]));assert A<=P[j]
 P[j]-=A;P[j]|={e(u,n-1)for u in d['new_neighbours'][j]}
E1=P[0]|P[1]
assert not P[0]&P[1] and len(E1)==567
for A in P:
 H=nx.Graph();H.add_nodes_from(range(n));H.add_edges_from(A);assert nx.check_planarity(H)[0]
removed=set(map(tuple,z['removed_interpiece_edges']));added=set(map(tuple,z['new_chords']))
assert removed==E1-E and added==E-E1 and len(removed)==8 and len(added)==26
assert all(set(a)<=U and I[a[0]]!=I[a[1]]for a in removed)and not any(set(a)<=U for a in added)
assert proper(z['colouring9'],E,n)and min(sum(u in a for a in E)for u in range(n))>=9
assert n==101 and len(E)==585
groups={tuple(sorted((I[u],I[v])))for u,v in E if u in U and v in U and I[u]!=I[v]}
assert groups=={(0,1),(0,3),(1,3),(2,3)}
outside={a for a in E if set(a)<=W};parts=[{v:i for i,v in enumerate(A)}for A in B]
T=set();fewest=None
for t in z['contexts']:
 c=list(map(int,t['exterior']));assert proper(c[:100],E0,100)and proper(c,outside,n)
 T.add(norm(c[u]for u in sorted(W)))
 D0=[]
 for S,M in zip(B,parts,strict=True):
  L=[sorted(set(range(9))-{c[w]for w in W if e(v,w)in E})for v in S]
  J=[(M[u],M[v])for u,v in E if u in M and v in M]
  D0.append([x for x in itertools.product(*L)if all(x[u]!=x[v]for u,v in J)])
 assert all(D0)
 F={e0 for e0 in E if set(e0)<=U and I[e0[0]]!=I[e0[1]]}
 for x in itertools.product(*D0):
  H=dict(zip(sum(B,[]),sum(x,()),strict=True))
  assert any(H[u]==H[v]for u,v in F)
 assert {tuple(v['pair'])for v in t['link_group_removed']}==groups
 for row in t['link_group_removed']:
  Z={a for a in F if {I[a[0]],I[a[1]]}==set(row['pair'])}
  w=list(map(int,row['colouring']))
  assert Z and proper(w,E-Z,n)and all(w[u]==c[u]for u in W)
 assert {tuple(c['removed'])for c in t['piece_removed']}==set(map(tuple,B))
 for row in t['piece_removed']:
  w=list(map(int,row['colouring']));F0={a for a in E if not set(a)&set(row['removed'])}
  assert proper(w,F0,n)and all(w[u]==c[u]for u in W)
assert len(T)==len(z['contexts'])==26
print('Verified 26 fixed exterior words, 104 full link-group ablations, and 104 three-piece completions.')
