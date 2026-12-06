"""Replay the constructions by planarity, finite edge identities, and literal colours."""
import itertools,json
from pathlib import Path
import networkx as nx
p=Path(__file__).resolve().parent
def gplan(n,W):
 G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(W)
 ok,R=nx.check_planarity(G);assert ok;R.check_structure()
def edge(u,v):return tuple(sorted((u,v)))
def graph(z):
 n=z['n'];P=[set(map(tuple,z[f'edges_part{j}']))for j in (1,2)]
 assert not P[0]&P[1]
 for W in P:gplan(n,W)
 return n,P
def proper(n,E,c):
 assert len(c)==n and all(0<=x<9 for x in c)
 assert all(c[u]!=c[v]for u,v in E)
def profile(z,ports,excluded):
 n,P=graph(z);E=P[0]|P[1]
 R={}
 for b,c in z['phase_projection']:
  proper(n,E,c);assert tuple(int(c[u]==c[v])for u,v in ports)==tuple(b)
  R[tuple(b)]=c
 assert set(R)==set(itertools.product((0,1),repeat=len(ports)))-{excluded}
 return n,P
def quotient(n,E,flags):
 M=list(range(n))
 for x,y in flags:M[y]=x
 q={edge(M[u],M[v])for u,v in E}
 assert all(u!=v for u,v in q) and len(set(M))==10
 assert q==set(itertools.combinations(sorted(set(M)),2))

z=json.loads((p/'negative.json').read_text())
ports=z['ports'];n,P=profile(z,ports,(1,1,1));assert n==13
quotient(n,P[0]|P[1],ports)
print('13-label negative three-clause: all seven admissible flags realised.')
f=p/'composed.json'
if f.exists():
 z=json.loads(f.read_text());n,P=profile(z,z['ports'],(0,0,1,1));assert n==21
 P0,P1=[[set(map(tuple,W))for W in z[k]]for k in ('positive_pages','negative_pages')]
 U,V=z['positive_ports'],z['negative_ports']
 assert P0[0]|P0[1]==set(itertools.combinations(range(10),2))-{tuple(e)for e in U}
 quotient(13,P1[0]|P1[1],V)
 m={int(x):y for x,y in z['right_map'].items()};i,j=z['seam_indices']
 assert len(set(m.values()))==13 and set(m.values())&set(range(10))==set(U[i])=={m[v]for v in V[j]}
 meet=[P0[k]|{edge(m[u],m[v])for u,v in P1[k]}for k in (0,1)];meet[1]-=meet[0]
 assert P==meet
 outer=[tuple(e)for t,e in enumerate(U)if t!=i]+[edge(m[e[0]],m[e[1]])for t,e in enumerate(V)if t!=j]
 assert outer==list(map(tuple,z['ports']))
 print('21-label composed signed clause: all fifteen admissible outer flags realised.')
