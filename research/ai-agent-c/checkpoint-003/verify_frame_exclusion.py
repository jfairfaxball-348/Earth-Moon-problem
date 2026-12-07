"""Independent exact frame exclusion for Agent A's remasked 61/345 graph.
NetworkX only. Run python verify_frame_exclusion.py.
The only external graph-theoretic result needed is K9 nonbiplanarity.
"""
import json,itertools,functools,base64,gzip,hashlib
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
raw=gzip.decompress(base64.b64decode((P.parent/'packet.b64').read_text()))
assert hashlib.sha256(raw).hexdigest()=='f55fa88ceb4a36e1f19ab56a7fe16f3910d0fe9f148d23a3d673337a6c185c92'
D=json.loads(raw);cert=json.loads((P.parent/'certificate.json').read_text())
E={tuple(e) for page in D['pages'] for e in page}|{tuple(e) for e in cert['missing']}
assert D['n']==61 and len(E)==345
assert hashlib.sha256(json.dumps(sorted(E),separators=(',',':')).encode()).hexdigest()=='62274701825ddfa40a24c410b9df4eebefde211ce9fe864291a1de21ab8785d3'
F=set(range(10));edges=sorted(e for e in E if set(e)<=F);assert len(edges)==42
assert set(itertools.combinations(sorted(F),2))-set(edges)=={(0,8),(1,2),(3,9)}
G=nx.Graph();G.add_nodes_from(range(61));G.add_edges_from(E)
demands=[(0,8,6,(6,54,55,56,57,58,59,60)),(1,2,9,(9,20,21,22,23,24,25,26)),(3,9,7,(7,37,38,39,40,41,42,43))]
for a,b,h,Q in demands:
 assert a not in Q and b not in Q and len(set(Q))==8 and set(Q)&F=={h}
 assert all(G.has_edge(u,v) for u,v in itertools.combinations(Q,2))
 assert all(G.has_edge(a,u) or G.has_edge(b,u) for u in Q)
 print('verified covered clique',a,b,h,Q)
ALL=(1<<len(edges))-1
@functools.lru_cache(None)
def planar(mask):
 if mask.bit_count()>24:return False
 H=nx.Graph();H.add_nodes_from(F);H.add_edges_from(e for i,e in enumerate(edges) if mask>>i&1)
 return nx.check_planarity(H)[0]
scopes=[]
for a,b,h,Q in demands:
 masks=set();rest=sorted(F-{a,b,h})
 for flags in itertools.product([0,1],repeat=len(rest)):
  side={a}|{v for v,flag in zip(rest,flags) if flag};other=F-{h}-side
  mask=sum(1<<i for i,(u,v) in enumerate(edges) if (u in side and v in other) or (v in side and u in other))
  if planar(mask):masks.add(mask)
 scopes.append(sorted(masks));print('planar crossing masks',len(masks))
valid=set();orientations=0
for A,B,C in itertools.product(*scopes):
 for p,q in itertools.product([0,1],repeat=2):
  x=A|(B if p==0 else 0)|(C if q==0 else 0);y=(B if p==1 else 0)|(C if q==1 else 0)
  if x&y or not planar(x) or not planar(y):continue
  orientations+=1;valid.add((x,y))
print('valid oriented cut triples',orientations,'distinct forced scopes',len(valid))
@functools.lru_cache(None)
def complete(x,y):
 if not planar(x) or not planar(y):return False
 rest=ALL&~(x|y)
 if not rest:return True
 bit=rest&-rest
 return complete(x|bit,y) or complete(x,y|bit)
for x,y in sorted(valid):assert not complete(x,y),'Unexpected planar frame completion'
print('completion states',complete.cache_info(),'planarity states',planar.cache_info())
assert len(valid)==16 and orientations==32
print('PASS: all full frame partitions violating no necessary separation are excluded.')
