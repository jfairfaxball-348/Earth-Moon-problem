"""Check the frozen graphs have the hypotheses of the private-leaf cone reduction."""
import importlib.util,itertools as it,json
from pathlib import Path
import networkx as nx
def clique(V):return set(it.combinations(sorted(V),2))
def edge(x,y):return tuple(sorted((x,y)))
def verify(D,root,R,groups):
 z=max(root)
 assert len(D)==len(R)==len(groups)+1
 assert set(R[0])==set(sum(groups,[])) and len(R[0])==len(sum(groups,[])) 
 N=[]
 for d,rr in zip(D,R,strict=True):
  V={u for f in d for u in f};assert rr and set(rr)<=V and z not in V
  assert max(map(len,nx.find_cliques(nx.Graph(sorted(d)))))>=8
  N.append(V)
 assert sum(len(V)for V in N)==len(set.union(*N))
 E=set.union(*D)|{edge(z,u)for V,rr in zip(N,R,strict=True)for u in V-set(rr)}
 E|={edge(x,v)for rr,B in zip(groups,R[1:],strict=True)for x,v in it.product(rr,B)}
 assert E==root[z]
 return z+1,len(E)
def overlapping(path,base):
 name=base/'2026-12-07-trim-the-virtual-apex'/'audit.py'
 spec=importlib.util.spec_from_file_location('control',name);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 q=json.loads(path.read_text());t=q['target'];p=t['hinge'];g=t['common'];n=t['n'];E=set(map(tuple,t['edges']))
 E0=set();V=[]
 for F,R in zip(t['donors'],t['residuals'],strict=True):
  W=set(map(tuple,F));D=m.H11(W,p);assert p not in R and set(R)<=D
  V.append(D);E0|=W|{edge(g,u)for u in D-set(R)}
 assert all(X&Y=={p}for X,Y in it.combinations(V,2)) and g not in set.union(*V)
 assert set(t['central_pivots'])==set(t['residuals'][0])
 for x,R in zip(t['central_pivots'],t['residuals'][1:],strict=True):E0|={edge(x,u)for u in R}
 assert E0==E and set.union(*V)|{g}==set(range(n))
 m.color(t['colouring10'],10,n,E)
 M=q['quotient_map'];u=q['n'];P=[set(map(tuple,q[f'edges_part{j}']))for j in (1,2)]
 assert len(M)==u and set(M)==set(range(n)) and M.count(p)==M.count(g)==1
 assert {edge(M[v],M[w])for D in P for v,w in D}==E
 m.planarity(P,u);m.color(q['colouring9'],9,u,set.union(*P))
 assert all(set(map(tuple,W))<=P[j]for j,W in enumerate(t['central_pages']))
 for L,J in zip(t['leaf_modules'],q['first_page_placements'],strict=True):
  k={int(a):b for a,b in J['embedding'].items()};site=J['site']
  assert k[p]==p and k[g]==g and k[site]!=site and M[k[site]]==site
  assert set(J['alias'])=={site} and len(set(k.values()))==len(k)
  B=set(map(tuple,J['boundary_page_moves']))
  assert all(edge(k[a],k[b])in P[j] or edge(k[a],k[b])in B&P[1-j] for j in (0,1) for a,b in L[j^J['flip']])
 print(path.name,'verified exact image and literal shared hubs',n,len(E),u,list(map(len,P)))

if __name__=='__main__':
 base=Path(__file__).resolve().parents[1]
 W=base/'2026-12-07-balance-the-residual-lobes'
 for path in [W/'three-leaf-85-492.json',W/'five-leaf-127-736.json']:
  q=json.loads(path.read_text());u=set(map(tuple,q['donor']));D=[{(a+21*i,b+21*i)for a,b in u}for i in range(len(q['residuals']))]
  N=[[a+21*i for a in R]for i,R in enumerate(q['residuals'])]
  print(path.name,verify(D,{q['apex']:set(map(tuple,q['edges']))},N,q['groups']))
 W=base.parent/'shared'/'2026-12-07-sparse-donor-residual-transversals'
 if W.is_dir():
  for path in sorted(W.glob('residual-target-*.json')):
   q=json.loads(path.read_text())
   if not all('offset' in U and 'edges' in U for U in q['donors']):continue
   D=[{(a+U['offset'],b+U['offset'])for a,b in U['edges']}for U in q['donors']]
   N=[[x+U['offset']for x in U['residual']]for U in q['donors']]
   print(path.name,verify(D,{q['z']:set(map(tuple,q['edges']))},N,q['central_groups']))

 for path in sorted(Path(__file__).resolve().parent.glob("actual-*.json")):overlapping(path,base)
