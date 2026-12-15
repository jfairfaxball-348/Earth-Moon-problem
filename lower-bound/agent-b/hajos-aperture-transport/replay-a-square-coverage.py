from pathlib import Path
import json,base64,gzip,sys
import networkx as nx
H=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent
A=json.loads(Path(sys.argv[2] if len(sys.argv)>2 else H.parent/'audit1450'/'graft-59.json').read_text())
S=json.loads(Path(sys.argv[3] if len(sys.argv)>3 else H.parent/'audit1459'/'a326.json').read_text())
D=json.loads((H/'final.json').read_text())
def geom(d):
 P=[{tuple(e) for e in p}for p in d['pages']];E=set(map(tuple,d['edges']))
 assert not P[0]&P[1] and P[0]|P[1]==E
 for p,r in zip(P,d['rot']):
  t=nx.PlanarEmbedding();t.set_data(dict(enumerate(r)));t.check_structure()
  assert set(tuple(sorted(e))for e in t.edges)==p
 return P,E
def proper(w,E,n):assert len(w)==n and set(w)<=set(range(9)) and all(w[i]!=w[j]for i,j in E)
P,A0=geom(A);F,E=geom(S);G,U=geom(D)
W=[tuple(map(int,w))for w in json.loads(gzip.decompress(base64.b64decode((H/'panel.b64').read_text())))]
C=[tuple(dict.fromkeys(w).keys()) for w in W]
Z={tuple(list(c).index(i)for i in w) for w,c in zip(W,C)};assert len(Z)==len(W)==1212
for w in W:proper(w,A0,59)
assert {e for e in E if e[0]>=59}=={(59,60),(60,61),(61,62),(59,62)}
def profile(w,N):
 L=[set(range(9))-{w[i]for i in row}for row in N]
 for c in L[0]:
  T={c}
  for r in L[1:]:T={a for a in r if any(a!=b for b in T)}
  if T-{c}:return False
 return True
counts=[]
for st in [None]+D['stages']:
 if st:
  if st.get('move') is not None:
   u,v,j=st['move'];F[j].remove((u,v));F[1-j].add((u,v))
  e=tuple(st['edge']);F[st['page']].add(e);E.add(e)
  proper(st['word9'],E,63)
 else:proper(S['word9'],E,63)
 assert all(nx.check_planarity(nx.Graph(f))[0] for f in F)
 N=[[i for i,j in E if i<59 and j==k]for k in range(59,63)]
 counts.append(sum(profile(w,N)for w in W))
assert F==G and E==U
proper(D['word9'],U,63)
assert counts==[2,12,39,44,46,59]
print('1212 distinct modulo shade renaming, all phase stages planar:',counts)
