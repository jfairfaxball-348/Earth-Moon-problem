import itertools,json
from pathlib import Path
import networkx as nx
z=json.loads(Path(__file__).with_name('control.json').read_text())
def edge(u,v):return tuple(sorted((u,v)))
def pages(key):return [set(map(tuple,W))for W in z[key]]
def planar(n,W):
 G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(W);q,R=nx.check_planarity(G);assert q;R.check_structure()
P,Q=pages('positive_pages'),pages('negative_pages')
U,V=[list(map(tuple,z[k]))for k in ('positive_ports','negative_ports')]
assert P[0]|P[1]==set(itertools.combinations(range(10),2))-set(U)
D={i:i for i in range(13)}
for u,v in V:D[v]=u
assert {edge(D[u],D[v])for u,v in Q[0]|Q[1]}==set(itertools.combinations(sorted(set(D.values())),2)) and len(set(D.values()))==10
a,b=z['split_seam'];s=tuple(z['positive_seam']);m={int(u):v for u,v in z['source_to_glue'].items()}
assert all(b not in e for e in Q[0]) and all(a not in e for e in Q[1]) and edge(a,b)==V[0]
assert len(set(m.values()))==13 and set(m.values())&set(range(10))==set(s)=={m[a],m[b]}
T=[P[j]|{edge(m[u],m[v])for u,v in Q[j]}for j in (0,1)]
n=z['n'];assert n==21 and not T[0]&T[1]
for j in (0,1):
 assert T[j]==set(map(tuple,z[f'edges_part{j+1}']))
 planar(21,T[j])
 W=Q[j];planar(13,W);planar(10,P[j])
R=[e for e in U if e!=s]+[edge(m[u],m[v])for u,v in V[1:]]
assert R==list(map(tuple,z['ports']))
F={}
for bits,word in z['phase_projection']:
 assert len(word)==21 and all(0<=c<9 for c in word) and all(word[u]!=word[v]for u,v in T[0]|T[1])
 assert tuple(bits)==tuple(int(word[u]==word[v])for u,v in R)
 F[tuple(bits)]=word
# (x OR y) and (not y OR not z OR not w) imply x OR not z OR not w.
assert set(F)==set(itertools.product((0,1),repeat=3))-{(0,1,1)}
print('Isolated-seam signed clause:',n,len(T[0]|T[1]),'with precisely seven outer flag values.')
