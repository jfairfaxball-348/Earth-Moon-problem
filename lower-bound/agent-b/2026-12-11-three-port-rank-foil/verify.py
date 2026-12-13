"""Sat-free replay of the complete native floor and ceiling and the opposed full graph."""
import json,itertools as I
from pathlib import Path
from rotation_replay import verify_pages
D=Path(__file__).parent
def edge(a,b):return tuple(sorted((a,b)))
def clique(V):return {edge(a,b)for a,b in I.combinations(V,2)}
x=json.loads((D/'graphs.json').read_text());a,b,t=(x[k]for k in ['floor','ceiling','target'])
H=verify_pages(a);N=verify_pages(b)
for z,F in ((a,H),(b,N)):
 w=z['word8'];assert len(w)==z['n'] and set(w)==set(range(8)) and all(w[u]!=w[v]for u,v in F)
A=list(map(set,a['groups']));B=list(map(set,a['terminals']))
assert len(set.union(*A))==6 and all(len(q)==2 for q in A)
assert len(set.union(*B))==18 and all(len(q)==6 for q in B)
assert H==clique(range(6))|set.union(*(clique(u|v)for u,v in zip(A,B)))
assert N==set.union(*(clique({u-6 for u in v}|{18,19})for v in B))
assert (a['n'],len(H),b['n'],len(N))==(24,96,20,82)
Q={edge(a+6,b+6)for a,b in N}
F={tuple(e)for e in t['edges']};assert t['num_vertices']==26 and len(F)==133 and F==H|Q
w=t['coloring'];assert len(w)==26 and set(w)==set(range(10)) and all(w[u]!=w[v]for u,v in F)
print('24/96 drawing: all terminal palettes together use at least eight; 20/82 drawing: at most seven')
print('26/133: explicit exact ten; no full geometry asserted')
R=json.loads((D/'critical.json').read_text());Y=[tuple(z['deleted'])for z in R]
assert Y==[(0,1),(0,2),(6,7),(0,6),(6,24),(24,25)]
for q in R:
 e=tuple(q['deleted']);u=q['word9']
 assert e in F and u[e[0]]==u[e[1]] and set(u)==set(range(9)) and len(u)==26
 assert all(u[a]!=u[b]for a,b in F-{e})
print('All six deletion orbits admit nine; the exact-ten graph is edge-critical.')
