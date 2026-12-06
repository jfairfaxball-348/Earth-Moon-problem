"""Verify exact folds, two page deltas, and inherited whole-colouring ablations."""
import itertools,json
from pathlib import Path
import networkx as nx
D=Path(__file__).parent
def ed(u,v):return (min(u,v),max(u,v))
def colours(c,E,n):
 return len(c)==n and all(k in range(9)for k in c)and all(c[u]!=c[v]for u,v in E)
def sides(z):
 n=z['n'];P=[]
 for j in (1,2):
  L=list(map(tuple,z[f'edges_part{j}']))
  assert len(set(L))==len(L) and all(0<=u<v<n for u,v in L)
  G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(L)
  ok,A=nx.check_planarity(G);assert ok;A.check_structure();P.append(set(L))
 assert not P[0]&P[1]
 return P
def audit(z,p):
 m=z['n'];n=p['n'];P=sides(p);Q=sides(z);E=Q[0]|Q[1];E0=P[0]|P[1]
 L=z['parent_to_fold'];F=list(map(tuple,z['folds']))
 assert len(L)==n and set(L)==set(range(m)) and len(F)==n-m
 M=[{v for v,k in enumerate(L)if k==u} for u in range(m)]
 assert sorted(tuple(sorted(C))for C in M if len(C)>1)==sorted(F)
 assert all(e not in E0 for e in F)
 for j in (0,1):
  old={ed(L[u],L[v])for u,v in P[j]if L[u]!=L[v]}
  del0=set(map(tuple,z['projected_page_removed'][j]));add0=set(map(tuple,z['projected_page_added'][j]))
  assert del0<=old and (old-del0)|add0==Q[j]
 assert colours(z['colouring9'],E,m)and colours(p['colouring9'],E0,n)
 assert min(sum(u in e for e in E)for u in range(m))>=9
 W=set(p['inherited_triangle_roles']);X={L[u]for u in W}
 assert len(X)==6 and all(len(M[u])==1 for u in X)
 ext=p['inherited_full_ablation_colourings'][0]['colouring'];assert all(ext[u]==p['inherited_coupled_context'][u]for u in range(len(p['inherited_coupled_context']))if u not in W)
 Y=[None]*m
 for u,k in enumerate(L):
  if u in W:continue
  if Y[k]is None:Y[k]=ext[u]
  else:assert Y[k]==ext[u]
 assert all(Y[u]!=Y[v]for u,v in E if u not in X and v not in X)
 I=sorted(X);work=[{k for k in range(9)if all(Y[v]!=k for v in range(m)if v not in X and ed(u,v)in E)}for u in I]
 J=[(I.index(u),I.index(v))for u,v in E if u in X and v in X]
 assert all(any(T[u]==T[v]for u,v in J)for T in itertools.product(*work))
 A=z['full_retained_ablations']
 assert len(A)==3 and len({tuple(q['edge'])for q in A})==3
 for q,w in zip(A,p['inherited_full_ablation_colourings'],strict=True):
  e=tuple(q['edge']);assert e==ed(*(L[u]for u in w['edge']))and e in E
  C=q['colouring'];assert colours(C,E-{e},m)
  assert all(w['colouring'][u]==C[k]for u,k in enumerate(L))
  assert all(C[k]==Y[k]for k in range(m)if k not in X)
 assert p['blocked_host_colouring9'][31]!=p['blocked_host_colouring9'][70] and (31,70) in F
 for w in z['discarded_parent_palettes']:
  c=list(map(int,w))
  assert colours(c,E0,n)and any(c[u]!=c[v]for u,v in F)
 print('Verified graph, edges, fold count, and listed previously valid colourings ruled out:',m,len(E),len(F),len(z['discarded_parent_palettes']))
if __name__=='__main__':
 import sys
 files=sys.argv[1:] or [str(D/'control.json'),str(D.parent/'2026-12-06-triangle-coupling-plus-wire'/'control.json')]
 audit(*[json.loads(Path(p).read_text())for p in files])
