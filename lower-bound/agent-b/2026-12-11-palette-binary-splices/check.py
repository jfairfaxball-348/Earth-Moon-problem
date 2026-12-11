"""Check the four explicit exact-ten constructions, separately from their geometry."""
import itertools as I,json
from pathlib import Path
from rotation_replay import edge,verify_pages
import verify  # independently replays actual sparse 16-site gate and its exact modes
D=Path(__file__).parent
z=json.loads((D/'binary-source.json').read_text());P=verify_pages(z);H={f for f in set.union(*P)if 11 not in f}
L=sorted({u for f in H for u in f});M=dict(zip(L,range(12)))
v=z['root'];S=set(z['old_edge']);B=set(z['body'])
K={u for u in B if sum(edge(u,w)in H for w in B if w!=u)==10};Y=B-K
assert len(K)==6 and len(Y)==5
assert all(sum(edge(u,w)in H for w in Y if w!=u)==2 for u in Y)
assert all(edge(u,w)in H for u in K for w in B if w!=u)
assert all(edge(u,v)in H for u in B-S) and all(edge(u,v)not in H for u in S)
F={edge(M[u],M[v])for u,v in H}
G0=next(x for x in json.loads((D/'drawings.json').read_text())if x['claim']=='inside')
P=verify_pages(G0);G=set.union(*P)
assert G0['modes']==[0,1,2,4,8,16,17,18,20,24]
def nine_clique(n,E,k=9):
 A=[{u for u in range(n)if u!=v and edge(u,v)in E}for v in range(n)]
 def visit(S,k):
  if not k:return True
  while len(S)>=k:
   v=min(S);S.remove(v)
   if visit(S&A[v],k-1):return True
  return False
 return visit(set(range(n)),k)
for path in sorted(D.glob('palette-binary-splice-*.json')):
 d=json.loads(path.read_text());R=[{int(u):v for u,v in r.items()}for r in d['replica_maps']]
 assert len(R)==2 and all(len(r)==12 and len(set(r.values()))==12 for r in R)
 assert {r[M[v]]for r in R}=={0,13}
 assert all({r[M[u]]for u in S}=={2,3} for r in R)
 assert set.intersection(*(set(r.values())for r in R))=={2,3}
 E=G|set().union(*({edge(r[u],r[v])for u,v in F}for r in R))
 assert d['num_vertices']==34 and len(E)==189 and E==set(map(tuple,d['edges']))
 C=d['coloring'];assert len(C)==34 and set(C)==set(range(10))and all(C[u]!=C[v]for u,v in E)
 assert not nine_clique(34,E)
 # The source body K6 join C5 uses all nine hues. Each pivot
 # must use a palette hue. The independently verified gate
 # excludes both readers occupying that palette in any nine-word.
 print(path.stem,'34/189, exact ten, no literal K9; no full split claimed')
