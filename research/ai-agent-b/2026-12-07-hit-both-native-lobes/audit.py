"""Check the reconstructed partial-cone obstruction and the new one-hinge layout."""
import base64,gzip,itertools as it,json,sys
from pathlib import Path
import networkx as nx
def e(a,b):
 assert a!=b
 return tuple(sorted((a,b)))
def clique(U):return {e(u,v)for u,v in it.combinations(sorted(U),2)}
CUBE={0,1,2,5,6,7,8,10}

def source():
 p=Path(__file__).resolve().parents[1]/'2026-12-07-hajos-hinge-per-layer'/'literal-hajos-fan-21.json'
 q=json.loads(p.read_text());D=set(map(tuple,q['edges_part1']+q['edges_part2']));assert len(D)==99
 return D

def old(path=None):
 D=source();R={1,2,3,4,13,14,15,19};assert clique(CUBE)<=D and CUBE&R=={1,2}
 H=nx.Graph(sorted(D));K=[set(W)for W in nx.find_cliques(H)if len(W)>=8]
 pairs=[J for J in it.combinations(sorted(R),2)if all(set(J)&W for W in K)]
 assert pairs==[(2,15)]
 if path:
  q=json.loads(Path(path).read_text())
  assert q['single']==[115] and q['root']['residuals']==sorted(R)
  assert {tuple(f)for W in q['root']['pages']for f in W if 21 not in f}==D
  for i,x in enumerate((1,2)):
   W=q['leaves'][i];assert x in W['group']
   F=set(map(tuple,sum(W['donor']['pages'],[])));V=set(W['donor']['residuals'])
   assert {f for f in F if 21 not in f}==D
   assert {u for u in range(21)if e(u,21)in F}==set(range(21))-V
  print('replayed the named A input: private leaves 1 and 2 recover both missing clique spokes')
 return pairs[0]

def new(f):
 w=json.loads(gzip.decompress(base64.b64decode(Path(f).read_text())));q=w['target'];D=source();K=q['target_projection'];R=q['root_residual'];z=q['root_apex'];h=q['central_hinge']
 G=D|{e(z,u)for u in range(21)if u not in R}
 assert set(q['hitting_root_pair'])==set(old()) and q['groups'][-1]==list(old())
 assert q['overlap_old_label']==21*7+10 and K[q['overlap_old_label']]==h
 for i,(r,L,B) in enumerate(zip(q['groups'],q['leaf_donors'],q['leaf_residuals'],strict=True),1):
  E={e(K[21*i+u],K[21*i+v])for u,v in D};assert E==set(map(tuple,L))
  V={u for f in E for u in f};assert (V&set(range(21)))==({h}if i==7 else set())
  G|=E|{e(z,u)for u in V-set(B)}|{e(u,v)for u,v in it.product(r,B)}
 assert G==set(map(tuple,q['edges'])) and len(G)==959 and q['n']==168
 c=q['colouring10'];assert len(c)==168 and set(c)<=set(range(10)) and all(c[u]!=c[v]for u,v in G)
 P=[set(map(tuple,w[f'edges_part{i}']))for i in (1,2)];M=w['quotient_map'];n=w['n'];assert n==184 and M.count(h)==M.count(z)==1
 assert not P[0]&P[1]and {e(M[u],M[v])for A in P for u,v in A}==G
 c=w['colouring9'];assert len(c)==n and set(c)<=set(range(9)) and all(c[u]!=c[v]for A in P for u,v in A)
 for W in P:
  H=nx.Graph();H.add_nodes_from(range(n));H.add_edges_from(sorted(W));ok,R=nx.check_planarity(H);assert ok;R.check_structure()
 print('exact',q['n'],len(G),'literal',n,list(map(len,P)))
if __name__=='__main__':
 old(sys.argv[2]if len(sys.argv)>2 else None);new(sys.argv[1])
