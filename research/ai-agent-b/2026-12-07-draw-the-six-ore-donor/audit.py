"""Check the literal two-page nine donor and its 6-critical connected-complement factor."""
import itertools as it,json,sys
from pathlib import Path
import networkx as nx
def e(u,v):
 assert u!=v
 return tuple(sorted((u,v)))
def clique(V):return set(it.combinations(sorted(V),2))
def plane(n,P):
 assert not P[0]&P[1]
 for W in P:
  G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(W);b,R=nx.check_planarity(G);assert b;R.check_structure()
def color(c,k,n,E):
 assert len(c)==n and set(c)<=set(range(k))and all(c[u]!=c[v]for u,v in E)
z=json.loads(Path(sys.argv[1]).read_text());P=[set(map(tuple,z[f'edges_part{i}']))for i in (1,2)];E=set.union(*P);U=set(z['shared_anchors']);n=z['n']
assert n==14 and len(E)==65 and U=={2,3,4}
V=set(range(14))-U;old=V&set(range(9));new=V-old
A=set(z['left_arm']);B=set(z['right_arm'])
assert len(old)==6 and len(new)==5 and A and B and not A&B and A|B==new
F=clique(old)-{(0,1)}|clique(new)|{e(0,u)for u in A}|{e(1,u)for u in B}
assert len(F)==29 and E==F|clique(U)|{e(u,v)for u,v in it.product(U,V)}
plane(n,P);color(z['colouring9'],9,n,E)
G=nx.Graph(sorted(F));assert nx.is_connected(nx.complement(G))
D=json.loads(Path(sys.argv[2]).read_text());assert set(map(int,D))==V
for v,w in D.items():
 r={int(u):x for u,x in w.items()};assert set(r)==V-{int(v)} and set(r.values())<=set(range(5))
 assert all(r[x]!=r[y]for x,y in F if int(v) not in (x,y))
print('14/65, actual pages',list(map(len,P)),'join with connected-complement 6-critical 11/29')
for f in sys.argv[3:]:
 q=json.loads(Path(f).read_text());s=q['guard'];J=[set(map(tuple,q[f'edges_part{i}']))for i in (1,2)]
 B=set.union(*J);assert q['n']==15 and s==14 and {f for f in B if s not in f}==E
 plane(15,J);color(q['colouring9'],9,15,B)
 assert set(q['residual'])=={u for u in range(14)if e(u,s)not in B}
 if q['guard_isolated_sheet']is not None:
  j=q['guard_isolated_sheet'];a=q['oppositely_isolated_site'];assert a in q['residual'] and all(s not in f for f in J[j])and all(a not in f for f in J[1-j])
 print('actual guard',q['n'],len(B),list(map(len,J)),len(q['residual']),q['guard_isolated_sheet'])
