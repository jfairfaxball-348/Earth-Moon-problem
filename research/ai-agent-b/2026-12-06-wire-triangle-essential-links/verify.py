"""Replay independently colourable modules, a joint failure, and link ablations."""
import itertools,json
from pathlib import Path
import networkx as nx
D=Path(__file__).parent
def ed(u,v):return (min(u,v),max(u,v))
def verify_layers(z):
 n=z['n'];E=set()
 for j in (1,2):
  L=list(map(tuple,z[f'edges_part{j}']))
  assert len(set(L))==len(L)and all(0<=u<v<n for u,v in L)and not E&set(L)
  G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(L)
  ok,R=nx.check_planarity(G);assert ok;R.check_structure();E|=set(L)
 return E
def proper(c,E,n):
 return len(c)==n and all(x in range(9)for x in c)and all(c[u]!=c[v]for u,v in E)
def norm(c):
 f={};return tuple(f.setdefault(u,len(f))for u in c)
def audit(z,p):
 n=z['n'];E=verify_layers(z);E0=verify_layers(p)
 assert proper(z['colouring9'],E,n)and proper(p['colouring9'],E0,n)
 assert min(sum(u in e for e in E)for u in range(n))>=9
 Z=z['triangles'];W=sum(Z,[]);U=set(W)
 us=[{ed(u,v)for u,v in itertools.combinations(B,2)if ed(u,v)in E}for B in Z]
 assert [len(B)for B in Z]==[3,5]and len(U)==8
 assert us[0]=={ed(u,v)for u,v in itertools.combinations(Z[0],2)}
 assert us[1]=={tuple(q)for q in p['wire_edges']}
 cross={ed(u,v)for u,v in itertools.product(*Z)}&E
 ext={e for e in E if not set(e)&U};g=set();s=set();mx=0
 for r in z['colourings']:
  c=list(map(int,r['parent_colour']));assert proper(c,E0,n)and proper(c,ext,n)
  g.add(norm(c[u]for u in range(n)if u not in U))
  L={u:sorted(set(range(9))-{c[v]for v in range(n)if v not in U and ed(u,v)in E})for u in U}
  s.add(tuple(sorted(sum(1<<i for i,v in enumerate(W)if h not in L[v])for h in range(9))))
  H=[]
  for B,J in zip(Z,us,strict=True):
   t={u:i for i,u in enumerate(B)}
   H.append({x for x in itertools.product(*(L[u]for u in B))if all(x[t[u]]!=x[t[v]]for u,v in J)})
  assert all(H)and H==[set(map(tuple,x))for x in r['independent']]
  K=set(map(tuple,r['minimal_lock']));assert K<=cross and K-E0
  assert cross==set(map(tuple,r['cross_edges']))
  def mock(x):return dict(zip(W,x,strict=True))
  assert all(any(y[u]==y[v]for u,v in K)for y in (mock(a+b)for a,b in itertools.product(*H)))
  # On the final actual board, keeping the outside labels, the original 
  # cross-links alone do permit completion; failure is a new routed effect.
  assert any(all(y[u]!=y[v]for u,v in cross&E0)for y in (mock(a+b)for a,b in itertools.product(*H)))
  assert {tuple(x['edge'])for x in r['each_removed']}==K
  for a in r['each_removed']:
   C=c[:]
   if len(a['extension'])==n:
    C=a['extension'];assert all(C[v]==c[v]for v in range(n)if v not in U)
   else:
    for v,h in zip(W,a['extension'],strict=True):C[v]=h
   assert proper(C,(E-cross)|(K-{tuple(a['edge'])}),n)
  mx=max(mx,len(K))
 assert len(g)==len(z['colourings'])
 print('Verified edges, original exteriors, distinct list interfaces, largest essential link set:',len(E),len(g),len(s),mx)
if __name__=='__main__':
 import sys
 paths=sys.argv[1:] or [str(D/'control.json'),str(D.parent/'2026-12-06-triangle-coupling-plus-wire'/'control.json')]
 audit(*[json.loads(Path(s).read_text())for s in paths])
