"""Replay the direct two-wing certificates and the redesigned exact colour target."""
import base64,gzip,itertools as it,json,sys
from pathlib import Path
import networkx as nx

BASE=Path(__file__).resolve().parents[1]
def read(folder,filename):
 p=BASE/folder/filename
 return json.loads(gzip.decompress(base64.b64decode(p.read_text())))if p.name.endswith('.b64')else json.loads(p.read_text())
def e(u,v):
 assert u!=v
 return tuple(sorted((u,v)))
def verify(q,w):
 E=set(map(tuple,q['edges']));a,b,C,D=w;U={a,b}
 assert len(C)==7 and len(D)==8 and len(set(C)|set(D)|U)==17
 assert e(a,b)not in E
 assert all(e(u,v)in E for R in (C,D)for u,v in it.combinations(R,2))
 assert all(e(u,v)in E for u,v in it.product(U,C))
 assert all(e(a,v)in E or e(b,v)in E for v in D)
def cli(G,k):
 return sorted({tuple(S)for C in nx.find_cliques(G)if len(C)>=k for S in it.combinations(sorted(C),k)})
def obstruction(G):
 N={u:set(G[u])for u in G};C=cli(G,7);D=cli(G,8)
 for u,v in it.combinations(sorted(G),2):
  if v in N[u]:continue
  A=N[u]&N[v];B=N[u]|N[v]
  if len(A)<7 or len(B)<15:continue
  for X in C:
   if set(X)<=A and any(set(Y)<=B and not set(X)&set(Y)for Y in D):return True
 return False
def check(f):
 certs=json.loads(Path(f).read_text())
 for row in certs:
  z=read(row[0],row[1]);q=z['target'];x,y,C,D=row[2];verify(q,(x,y,C,D))
  print('two-wing obstruction',q['n'],len(q['edges']),x,y)
 for e0 in (149,150):
  q=read('2026-12-07-peel-the-terminal-rims',f'literal-31-{e0}.json')['target'];E=set(map(tuple,q['edges']))
  for u,v in it.product((1,4,5,6,7,8),range(21,28)):
   V=[u if w==v else w for w in range(28)];M={u:i for i,u in enumerate(sorted(set(V)))}
   G=nx.Graph(e(M[V[a]],M[V[b]])for a,b in E);assert obstruction(G)
 q=json.loads(Path(sys.argv[2]).read_text());p=q['parent_target'];E=set(map(tuple,p['edges']));M=q['target_projection'];F=set(map(tuple,q['edges']))
 assert 'parent_artifact'in p and p['n']==28 and len(E)==149 and q['n']==26 and len(F)==142
 P=read('2026-12-07-peel-the-terminal-rims','literal-31-149.json')['target'];assert P==p
 assert q['cross_overlap_groups']==[[1,13,21]] and all(M[u]==M[1]for u in (13,21))
 assert {e(M[a],M[b])for a,b in E}==F and set(M)==set(range(26))
 c=q['colouring10'];assert len(c)==26 and set(c)<=set(range(10)) and all(c[u]!=c[v]for u,v in F)
 G=nx.Graph(sorted(F));assert max(map(len,nx.find_cliques(G)))==8 and not obstruction(G)
 print('26/142 has the exact colour pullback; no literal disjoint-wing certificate.')
if __name__=='__main__':check(sys.argv[1])
