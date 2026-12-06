"""Replay both planar pages, the common seam, and the added interpiece chords."""
import json
from pathlib import Path
import networkx as nx
D=Path(__file__).parent
def read(s):return json.loads((D/s).read_text())
def edge(u,v):return min(u,v),max(u,v)
def pages(z):
 P=[];n=z['n']
 for j in (1,2):
  W=list(map(tuple,z[f'edges_part{j}']))
  assert len(W)==len(set(W)) and all(0<=u<v<n for u,v in W)
  H=nx.Graph();H.add_nodes_from(range(n));H.add_edges_from(W);s,R=nx.check_planarity(H);assert s;R.check_structure()
  P.append(set(W))
 assert not P[0]&P[1]
 return P
def rot(t):
 t=tuple(t);return min(U[i:]+U[:i]for U in (t,tuple(reversed(t)))for i in range(len(U)))
def faceok(n,E,ports,original):
 S=set(ports)
 G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(sorted(original));yes,R0=nx.check_planarity(G);assert yes
 R=nx.PlanarEmbedding();R.set_data({u:[v for v in R0.neighbors_cw_order(u)if edge(u,v)in E]for u in range(n)});R.check_structure()
 scanned=set();F=[]
 for u,v in sorted(E):
  for w,k in ((u,v),(v,u)):
   if (w,k) not in scanned:F.append(R.traverse_face(w,k,scanned))
 for T in F:
  U=[u for u in T if u in S]
  if len(U)==len(S) and set(U)==S and rot(U)==rot(ports):return True
 return False
z=read('control.json');s=read('seam.json');a,b=read('left.json'),read('right.json')
P,Q=pages(a),pages(b)
L=s['left']['boundary'];W=s['right']['boundary'];M=s['right_to_glue']
assert len(set(L))==len(L)==len(set(W))==len(W)==8
assert len(M)==b['n'] and len(set(M))==b['n'] and set(range(a['n']))&set(M)==set(L)
assert [M[u]for u in W]==L
assert rot(s['left']['boundary2'])==rot(M[u]for u in s['right']['boundary2'])
for P0,z0 in ((P,s['left']),(Q,s['right'])):
 for j in (0,1):
  X=set(map(tuple,z0['removed'][j]));assert X<=P0[j];P0[j]-=X
for root,opened,delta in ((a,P,s['left']),(b,Q,s['right'])):
 for j,k in enumerate(('boundary','boundary2')):
  assert faceok(root['n'],opened[j],delta[k],set(map(tuple,root[f'edges_part{j+1}'])))
T=[P[j]|{edge(M[u],M[v])for u,v in Q[j]}for j in (0,1)];T[1]-=T[0];E0=T[0]|T[1]
F=pages(z);E=F[0]|F[1];n=z['n'];assert n==a['n']+b['n']-8==190
assert E0<=E and len(E)==1125 and len(E0)==1087
assert E-E0==set(map(tuple,z['added_edges']))
A=set(range(a['n']))-set(L);B=set(M)-set(L)
cross={e for e in E if (e[0]in A and e[1]in B)or(e[1]in A and e[0]in B)}
assert cross==set(map(tuple,z['actual_cross_side_edges'])) and len(cross)==4
assert min(sum(u in e for e in E)for u in range(n))>=9
c=z['colouring9'];assert len(c)==n and all(h in range(9)for h in c)and all(c[u]!=c[v]for u,v in E)
print('Verified 190 labels, 1125 edges, both pages, full nine-core and four new cross-side chords.')
