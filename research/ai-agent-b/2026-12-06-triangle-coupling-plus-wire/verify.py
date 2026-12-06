"""Verify two distinct actual mechanisms on one board, with full ablations."""
import json,itertools
from pathlib import Path
import networkx as nx
D=Path(__file__).parent
def ed(a,b):return (min(a,b),max(a,b))
def edges(z):
 n=z['n'];P=[]
 for j in (1,2):
  R=list(map(tuple,z[f'edges_part{j}']));assert len(set(R))==len(R)and all(0<=u<v<n for u,v in R)
  G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(R)
  good,A=nx.check_planarity(G);assert good;A.check_structure();P.append(set(R))
 assert not P[0]&P[1]
 return P[0]|P[1]
def valid(c,E,n):
 return len(c)==n and all(v in range(9)for v in c)and all(c[u]!=c[v]for u,v in E)
def lists(n,E,B,c):
 W=set(B)
 return [sorted(set(range(9))-{c[v]for v in range(n)if v not in W and ed(u,v)in E})for u in B]
def extensions(B,J,L):
 I={v:i for i,v in enumerate(B)}
 return [c for c in itertools.product(*L)if all(c[I[u]]!=c[I[v]]for u,v in J)]
def check(z,p):
 n=z['n'];E=edges(z);E0=edges(p);h=p['n'];assert h==95 and n==h+5
 assert valid(z['colouring9'],E,n) and valid(p['colouring9'],E0,h)
 n9=min(sum(v in e for e in E)for v in range(n))
 T=z['inherited_triangle_roles'];U=set(T);W=z['wire_bank'];WW=set(W)
 assert len(T)==6 and W==list(range(h,n))and not U&WW
 F={e for e in E if e[1]<h};J={e for e in F if set(e)<=U}
 c=z['inherited_coupled_context'];assert valid(c,{e for e in E0 if not U&set(e)},h)and valid(c,{e for e in F if not U&set(e)},h)
 assert not extensions(T,J,lists(h,F,T,c))
 L=z['inherited_full_ablation_colourings'];assert len(L)==3
 R={tuple(q['edge'])for q in L};assert len(R)==3 and R<=J
 for q in L:assert valid(q['colouring'],E-{tuple(q['edge'])},n)
 assert all(all(q['colouring'][u]==L[0]['colouring'][u]for u in range(n)if u not in U)for q in L)
 c2=z['blocked_host_colouring9'];assert valid(c2,E0,h)and valid(c2,F,h)
 J2={e for e in E if set(e)<=WW};assert J2=={tuple(q)for q in z['wire_edges']}
 d=lists(n,E,W,c2);assert d==z['expected_available']and not extensions(W,J2,d)
 assert all(extensions(W,J2-{e},d)for e in J2)
 print(z['wire_kind'],n,len(E),'minimum degree',n9,'two independently failing exteriors',d)
if __name__=='__main__':
 import sys
 files=sys.argv[1:] or [str(D/'control.json'),str(D.parent/'2026-12-06-coupled-triangle-three-link'/'control.json')]
 check(*[json.loads(Path(f).read_text())for f in files])
