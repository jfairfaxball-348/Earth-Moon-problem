"""Check the actual graph and the three-way local colour compatibility relations."""
import itertools,json
from pathlib import Path
import networkx as nx
D=Path(__file__).parent
def edge(u,v):return min(u,v),max(u,v)
def pages(z):
 n=z['n'];E=set()
 for j in (1,2):
  S=list(map(tuple,z[f'edges_part{j}']))
  assert len(set(S))==len(S)and all(0<=u<v<n for u,v in S)and not E&set(S)
  H=nx.Graph();H.add_nodes_from(range(n));H.add_edges_from(S)
  yes,R=nx.check_planarity(H);assert yes;R.check_structure();E.update(S)
 return E
def proper(c,E,n):
 return len(c)==n and all(i in range(9)for i in c)and all(c[u]!=c[v]for u,v in E)
def norm(C):
 a={};return tuple(a.setdefault(x,len(a))for x in C)
p=json.loads((D.parent/'2026-12-06-wire-triangle-essential-links'/'control.json').read_text())
z=json.loads((D/'control.json').read_text())
n=z['n'];E=pages(z);P=pages(p);assert proper(z['colouring9'],E,n)and proper(p['colouring9'],P,n)
assert n==100 and min(sum(v in e for e in E)for v in range(n))>=9
B=z['bank_sets'];U=set(sum(B,[]));I={u:i for i,M in enumerate(B)for u in M};V=set(range(n))-U
assert list(map(len,B))==[3,3,5]and len(U)==11
assert set(map(tuple,z['new_cross_bank_edges']))<=E-P
Q={e for e in E if set(e)<=V}
F={edge(u,v)for u,v in E if u in U and v in U and I[u]!=I[v]}
def check(c,W):
 L={u:sorted(set(range(9))-{c[v]for v in V if edge(u,v)in E})for u in U}
 W0=[{u:i for i,u in enumerate(X)}for X in B]
 H=[]
 for X,Y in zip(B,W0):
  J=[(Y[u],Y[v])for u,v in E if u in Y and v in Y]
  H.append([x for x in itertools.product(*(L[u]for u in X))if all(x[u]!=x[v]for u,v in J)])
 def ok(A,pairs):
  W1=dict(zip(sum((B[i]for i in A),[]),sum(pairs,()),strict=True))
  return all(W1[u]!=W1[v]for u,v in W if u in W1 and v in W1)
 assert all(H)
 for pair in itertools.combinations(range(3),2):
  assert any(ok(pair,x)for x in itertools.product(*(H[i]for i in pair)))
 assert not any(ok((0,1,2),x)for x in itertools.product(*H))
 print('Standalone domain sizes:',list(map(len,H)))
S=set()
for q in z['ternary_contexts']:
 c=q['exterior'];assert proper(c,P,n)and proper(c,Q,n)
 S.add(norm(c[u]for u in sorted(V)))
 check(c,F)
 for pair,A in zip(itertools.combinations(range(3),2),q['pair_examples'],strict=True):
  W=V|set(sum((B[i]for i in pair),[]))
  assert proper(A,{e for e in E if set(e)<=W},n)and all(A[v]==c[v]for v in V)
 n_yes=0
 for row in q['pair_block_ablations']:
  if row['status']!='SAT':continue
  pair=set(row['pair']);W=E-{e for e in F if {I[e[0]],I[e[1]]}==pair}
  A=row['colouring'];assert proper(A,W,n)and all(A[v]==c[v]for v in V);n_yes+=1
 assert n_yes==3
assert len(S)==len(z['ternary_contexts'])
print('Verified actual ternary drawing and whole-parent exteriors:',n,len(E),len(S))
