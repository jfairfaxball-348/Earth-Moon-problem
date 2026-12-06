"""Directly replay two triangle domains and every minimal coupling ablation."""
import itertools,json
from pathlib import Path
import networkx as nx
D=Path(__file__).parent

def ed(a,b):return (min(a,b),max(a,b))
def edges(n,z):
 Q=[]
 for j in (1,2):
  B=list(map(tuple,z[f'edges_part{j}']))
  assert len(B)==len(set(B))and all(0<=u<v<n for u,v in B)
  H=nx.Graph();H.add_nodes_from(range(n));H.add_edges_from(B)
  good,R=nx.check_planarity(H);assert good;R.check_structure()
  Q.append(set(B))
 assert not Q[0]&Q[1]
 return Q[0]|Q[1]

def proper(c,E,n):
 return len(c)==n and all(i in range(9)for i in c)and all(c[u]!=c[v]for u,v in E)

def norm(C):
 M={};return tuple(M.setdefault(x,len(M))for x in C)

def verify(z,base):
 n=z['n'];E=edges(n,z);E0=edges(n,base);C=z['colouring9']
 assert proper(C,E,n)and proper(base['colouring9'],E0,n)
 assert min(sum(v in e for e in E)for v in range(n))>=9
 A,B=map(list,z['triangles']);U=set(A+B)
 assert len(U)==6 and len(A)==len(B)==3
 assert set(itertools.combinations(sorted(A),2))|set(itertools.combinations(sorted(B),2))<=E
 cross={ed(u,v)for u,v in itertools.product(A,B)}&E
 ext={e for e in E if not set(e)&U}
 outs=set();essential=0;sig=set();newessential=0
 for t in z['colourings']:
  C=list(map(int,t['parent_colour']));assert proper(C,E0,n)and proper(C,ext,n)
  outs.add(norm(C[i] for i in range(n)if i not in U))
  L={u:set(range(9))-{C[v]for v in range(n)if v not in U and ed(u,v)in E}for u in U}
  sig.add(tuple(sorted(sum(1<<i for i,u in enumerate(A+B)if h not in L[u])for h in range(9))))
  D=[[w for w in itertools.product(*(sorted(L[v])for v in T))if len(set(w))==3]for T in (A,B)]
  assert all(D)and D==[list(map(tuple,K))for K in t['independent']]
  assert cross==set(map(tuple,t['cross_edges']))
  K=set(map(tuple,t['minimal_lock']));assert K<=cross and K
  for x,y in itertools.product(*D):
   M=dict(zip(A+B,x+y,strict=True))
   assert any(M[u]==M[v]for u,v in K)
  for x in t['each_removed']:
   c=C[:];j=tuple(x['edge']);assert j in K
   for v,h in zip(A+B,x['extension'],strict=True):c[v]=h
   assert all(c[u]==C[u]for u in range(n)if u not in U)
   assert proper(c,(E-cross)|(K-{j}),n)
  assert {tuple(x['edge'])for x in t['each_removed']}==K
  essential=max(essential,len(K));newessential+=bool(K-E0)
 assert len(outs)==len(z['colourings'])==43 and len(sig)==16 and newessential==29
 assert len(E)==542 and essential==3 and cross-E0=={(63,86)}
 print(f'Both pages and a proper nine-colouring pass; {len(outs)} genuinely coupled old exteriors, largest minimal link set {essential}.')
if __name__=='__main__':
 import sys
 filenames=sys.argv[1:] or [str(D/'control.json'),str(D/'parent.json')]
 verify(*[json.loads(Path(f).read_text())for f in filenames])
