import importlib.util,json,sys
from pathlib import Path
import networkx as nx
D=Path(__file__).resolve().parents[1];B=D/'2026-12-07-fork-the-virtual-apex-frame'/'audit.py'
P=importlib.util.spec_from_file_location('proof',B);A=importlib.util.module_from_spec(P);P.loader.exec_module(A)
def verify(q):
 p=q['parent_target'];E=A.verify(p);I=q['target_projection']
 T=list(range(p['n']))
 for u,v in q['identified_pairs']:
  assert u<v and A.e(u,v) not in E and T[u]==u and T[v]==v
  T[v]=u
 W=sorted(set(T));assert I==[W.index(x)for x in T]
 F={A.e(I[u],I[v])for u,v in E};assert F==set(map(tuple,q['edges']))
 A.color(q['colouring10'],10,q['n'],F);return F
def check(f):
 z=json.loads(Path(f).read_text());q=z['target']
 if 'peel_sequence'in q:
  p=q['parent_target'];E=verify(p);V=set(range(p['n']))
  for v in q['peel_sequence']:
   assert v in V and sum(v in a and set(a)<=V for a in E)<=8;V.remove(v)
  assert sorted(V)==q['original_labels'] and set(q['peel_sequence'])==set(range(28,33))
  M={u:i for i,u in enumerate(sorted(V))};F={A.e(M[u],M[v])for u,v in E if {u,v}<=V}
 else:F=verify(q)
 assert F==set(map(tuple,q['edges']))
 W=[set(map(tuple,z[f'edges_part{j}']))for j in (1,2)];M=z['quotient_map'];n=z['n']
 A.planarity(W,n);A.color(z['colouring9'],9,n,set.union(*W));A.color(q['colouring10'],10,q['n'],F)
 assert len(M)==n and set(M)==set(range(q['n'])) and {A.e(M[u],M[v])for P in W for u,v in P}==F
 return q['n'],len(F),n,list(map(len,W))
C=[check(v)for v in sys.argv[1:]];assert C==[(33,180,36,[93,87]),(28,149,31,[75,74]),(28,150,31,[76,74])]
R=json.loads(Path(sys.argv[2]).read_text())['target'];S=json.loads(Path(sys.argv[3]).read_text())['target']
assert set(map(tuple,R['edges']))<set(map(tuple,S['edges']))
U=json.loads((D/'2026-12-07-trim-the-virtual-apex'/'literal-31-150.json').read_text())['target']
assert not nx.is_isomorphic(nx.Graph(S['edges']),nx.Graph(U['edges']))
print(C)
