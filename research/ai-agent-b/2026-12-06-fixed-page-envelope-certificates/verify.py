"""Independent replay of ordinary planar-envelope menu and checkable clauses."""
import argparse,gzip,itertools as it,json,subprocess,tempfile
from pathlib import Path
import networkx as nx
from pysat.solvers import Solver

def graph(n,E):
 G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(E);return G
def replay(data,output=None):
 n=data['n'];P=[set(map(tuple,L)) for L in data['base']];E=P[0]|P[1];K=set(data['core'])
 assert len(K)==8 and set(it.combinations(sorted(K),2))<=E
 assert all(0<=u<v<n for u,v in E)
 assert not P[0]&P[1] and all(nx.check_planarity(graph(n,L))[0] for L in P)
 T=[];same=[]
 for e in it.combinations(range(n),2):
  if e in E:continue
  opt=[]
  for j in range(2):
   if nx.check_planarity(graph(n,P[j]|{e}))[0]:
    T.append((j,e));opt.append(len(T))
  if len(opt)==2:same.append([-u for u in opt])
 assert T==[(j,tuple(e)) for j,e in data['options']]
 I={w:j for j,w in enumerate(T,1)}
 clauses=same[:]
 for k in data['clauses']:
  kind=k['kind']
  if kind=='nine':
   c=k['colouring'];assert len(c)==n and all(type(x) is int and 0<=x<9 for x in c)
   assert all(c[u]!=c[v] for u,v in E)
   clauses.append([i for (j,(u,v)),i in I.items() if c[u]==c[v]])
  elif kind=='static_pair':
   j=k['page'];L=set(map(tuple,k['edges']))
   assert len(L)==2 and not L&E and not nx.check_planarity(graph(n,P[j]|L))[0]
   clauses.append(sorted(-I[j,e] for e in L))
  elif kind=='literal_K9':
   V=k['vertices'];assert len(V)==len(set(V))==9 and all(0<=u<n for u in V)
   Q=set(it.combinations(sorted(V),2))-E
   M={(j,tuple(e)) for j,e in k['placements']}
   assert Q and len(M)==len(Q) and {e for j,e in M}==Q
   clauses.append(sorted(-I[j,e] for j,e in M))
  elif kind=='nonplanar':
   j=k['page'];L=set(map(tuple,k['edges']))
   assert not nx.check_planarity(graph(n,L))[0]
   q=sorted(-I[j,e] for e in L-P[j]);assert q
   clauses.append(q)
  else:
   assert kind=='K9'
   covered=set();q=[]
   for j,W in enumerate(k['edges']):
    L=set(map(tuple,W));U=set(it.chain.from_iterable(L))-K
    assert not any(set(e)<=K for e in L)
    if U:
     G=nx.Graph();G.add_nodes_from(U);G.add_edges_from(e for e in L if set(e)<=U)
     assert nx.is_connected(G)
    covered.update(set(it.chain.from_iterable(L))&K)
    q.extend(-I[j,e] for e in L-P[j])
   assert covered==K and q
   clauses.append(sorted(q))
 if output:
  with open(output,'w') as f:
   f.write(f'p cnf {len(T)} {len(clauses)}\n')
   for C in clauses:f.write(' '.join(map(str,C))+' 0\n')
 with Solver(name='cadical195',bootstrap_with=clauses) as S:
  z=S.solve()
 if data.get('state')=='master_UNSAT':assert not z
 return dict(optional_locations=len(T),clauses=len(clauses),master='SAT' if z else 'UNSAT')


def main():
 p=argparse.ArgumentParser()
 p.add_argument('--checker',help='Path to an external drat-trim binary.')
 p.add_argument('--select',nargs='*',default=[])
 a=p.parse_args()
 here=Path(__file__).resolve().parent
 rows=json.loads(gzip.decompress((here/'certificates.json.gz').read_bytes()))
 assert len(rows)==28
 signatures={(r['scope']['n'],*(tuple(map(tuple,L)) for L in r['scope']['base'])) for r in rows}
 assert len(signatures)==28
 with tempfile.TemporaryDirectory() as d:
  D=Path(d); seen=set()
  for row in rows:
   data=row['scope'];f=data['source']
   if a.select and f not in a.select:continue
   assert f not in seen
   seen.add(f)
   assert data['state']=='master_UNSAT'
   formula=D/'placement.cnf'
   t=replay(data,formula)
   assert t['master']=='UNSAT'
   P=[set(map(tuple,X)) for X in data['base']]
   E=P[0]|P[1]|{tuple(e) for _,e in data['options']}
   K=row['relaxed_clique']
   assert len(K)==len(set(K)) and len(K)>=9
   assert set(it.combinations(sorted(K),2))<=E
   if a.checker:
    proof=D/'placement.drat';proof.write_text(row['drat'])
    R=subprocess.run([a.checker,str(formula),str(proof)],capture_output=True,text=True,timeout=120)
    assert 's VERIFIED' in R.stdout
   print(f,t, 'external DRAT verified' if a.checker else '',flush=True)
  assert seen and (not a.select or seen==set(a.select))
if __name__=='__main__':main()
