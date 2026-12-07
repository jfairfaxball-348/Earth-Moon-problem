"""Replay the structural inputs and literal weak-row charts; see README for the proof."""
import base64,gzip,itertools as it,json,sys
from pathlib import Path
import networkx as nx
def e(u,v):
 assert u!=v
 return tuple(sorted((u,v)))
def h11(E):
 H=nx.Graph(sorted(E));K={v for v,d in H.degree if d==10};C=H.subgraph(set(H)-K)
 assert len(H)==11 and len(E)==50 and len(K)==6 and len(C)==5 and nx.is_connected(C) and all(d==2 for v,d in C.degree)
 return set(H),K
def c(n):return 0 if n==1 else 1 if n==2 else 3*n-6
def plane(W,n):
 P=nx.Graph();P.add_nodes_from(range(n));P.add_edges_from(W);ok,Z=nx.check_planarity(P);assert ok;Z.check_structure()
 return P
z=json.loads(gzip.decompress(base64.b64decode(Path(sys.argv[1]).read_text())));q=z['target'];g=q['guard'];X=set(q['left_residuals']);Y=set(q['right_residuals'])
D=[set(map(tuple,q[k]))for k in ('left_center_edges','right_center_edges')]
A,B=[h11(R)[0]for R in D];assert not A&B and g not in A|B and len(X)==5 and len(Y)==2 and X<=A and Y<=B
used=A|B|{g};L=D[0]|{e(g,u)for u in A-X};R=D[1]|{e(g,u)for u in B-Y};assert (len(L),len(R))==(56,59)
Full=L|R;Pairs=set()
for a in q['cells']:
 x,y=a['row'],a['column'];K=set(map(tuple,a['leaf_donor']));V,_=h11(K);U=set(a['left']);W=set(a['right'])
 assert x in X and y in Y and (x,y)not in Pairs and not used&V and U and W and not U&W and U|W<=V
 used|=V;Pairs.add((x,y));E=K|{e(x,u)for u in U}|{e(y,u)for u in W}|{e(g,u)for u in V-U-W}
 assert not E&Full and len(E)==61
 Full|=E
assert Pairs==set(it.product(X,Y))and used==set(range(q['n'])) and len(Full)==725 and Full==set(map(tuple,q['edges']))
assert max(c(k)+c(12-k)for k in range(1,12))==27
assert c(2)+c(10)==25 and max(c(k)+c(12-k)for k in range(2,10))==25
assert max(c(k+1)+c(12-k)for k in range(2,12))==30
charts=json.loads(Path(sys.argv[2]).read_text())
assert len(charts)==6
seen=set()
for s in charts:
 D=set(map(tuple,s['donor']));V,C=h11(D);j=s['guard_isolated_sheet'];U=set(s['row']);R=set(s['residual']);P=[set(map(tuple,W))for W in s['pages']]
 assert U<R<=V and len(U)==1
 E=D|{e(0,u)for u in V-R}|{e(12,u)for u in U}|{e(13,u)for u in R-U}
 assert not P[0]&P[1] and len(E)==61 and set.union(*P)==E
 z=tuple(map(frozenset,P));assert z not in seen;seen.add(z)
 F=[plane(H,14)for H in P]
 assert nx.node_connected_component(F[j],12)==U|{12}
 assert F[j][0] and F[j][13]
print('Confirmed 133/725 incidence, component capacities and six literal separated row inlets.')
