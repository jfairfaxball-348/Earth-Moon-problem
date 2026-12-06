"""Verify the eight-corner exact-ten target and its literal planar split lift."""
import itertools,gzip,json,runpy
from pathlib import Path
import networkx as nx
p=Path(__file__).resolve().parent
def load(f):return json.loads(f.read_text())
def e(u,v):return tuple(sorted((u,v)))
def edges(z):return [set(map(tuple,z[f'edges_part{j}']))for j in (1,2)]
def plane(n,P):
 assert not P[0]&P[1]
 for W in P:
  G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(W);q,R=nx.check_planarity(G);assert q;R.check_structure()
# Independently replay the two mixed component proofs before using them.
for d in ('2026-12-06-isolated-horn-clause','2026-12-06-two-interface-signed-hosts'):
 runpy.run_path(str(p.parent/d/'check.py'))
h=load(p.parent/'2026-12-06-isolated-horn-clause'/'control.json')
m=next(x for x in json.loads(gzip.decompress((p.parent/'2026-12-06-two-interface-signed-hosts'/'constructions.json.gz').read_bytes()))['mirrored']if len(x['ports'])==3)
P=[set(map(tuple,W))for W in m['positive']['pages']];U=list(map(tuple,m['positive']['ports']))
assert P[0]|P[1]==set(itertools.combinations(range(10),2))-set(U)
N=[set(map(tuple,W))for W in h['negative_pages']];V=list(map(tuple,h['negative_ports']));J={u:u for u in range(13)}
for u,v in V:J[v]=u
assert {e(J[u],J[v])for u,v in N[0]|N[1]}==set(itertools.combinations(sorted(set(J.values())),2))and len(set(J.values()))==10
defs=[(10,P,U,(0,0,0)),(m['n'],edges(m),list(map(tuple,m['ports'])),tuple(m['forbidden'])),(h['n'],edges(h),list(map(tuple,h['ports'])),(0,1,1)),(13,N,V,(1,1,1))]
def target(t):
 n=t['n'];F=set(map(tuple,t['edges']));V=list(map(tuple,t['ports']));c=t['colouring10']
 assert len(c)==n and set(c)==set(range(10)) and all(c[u]!=c[v]for u,v in F)
 assert len(V)==3 and len(set(sum((list(W)for W in V),[])))==6
 T=set();classes=set();internals=set();ports=set().union(*map(set,V))
 for q in t['target_logic']:
  bad=tuple(q['forbidden']);axes=q['clause_axes'];h,P0,U,b=defs[sum(bad)]
  assert P0==[set(map(tuple,W))for W in q['source_pages']] and U==list(map(tuple,q['ports']))
  J={int(a):b for a,b in q['map'].items()}
  assert len(set(J.values()))==len(J)==h
  assert not internals&(set(J.values())-ports)
  internals|=set(J.values())-ports
  assert [e(J[u],J[v])for u,v in U]==[V[i]for i in axes]
  assert sorted(axes)==[0,1,2]
  assert tuple(bad[i]for i in axes)==b
  classes.add(bad);T|={e(J[u],J[v])for W in P0 for u,v in W}
 assert classes==set(itertools.product((0,1),repeat=3))and T==F and len(t['target_logic'])==8
 assert internals|ports==set(range(n))
 G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(F)
 assert max(map(len,nx.find_cliques(G)))<=8
 print('Exact-ten abstract target:',n,len(F),'edges with all eight flag phases forbidden.')
 return F
data=json.loads(gzip.decompress((p/'bundle.json.gz').read_bytes()))
target(data['seed']);z=data['lift'];F=target(z['target'])
P1=edges(z);n=z['n'];plane(n,P1);E=P1[0]|P1[1];M=z['quotient_map'];c=z['colouring9']
assert len(M)==n and len(c)==n and min(c)>=0 and max(c)<9 and all(c[u]!=c[v]for u,v in E)
assert {e(M[u],M[v])for u,v in E}==F
assert len({tuple(e)for U,b in z['clauses']for e in U})==z['distinct_physical_flags']
print('Actual lift:',n,len(E),'with proper nine-colouring and',z['distinct_physical_flags'],'remaining physical flag pairs.')
