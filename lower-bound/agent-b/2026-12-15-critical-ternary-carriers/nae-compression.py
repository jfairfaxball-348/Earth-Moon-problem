"""Build the boundary reduction or a one-module quotient on the actual input pages.
Input: n, pages, board, modules (each: guards, private). The semantic
exact-NAE hypothesis is separate, not certified by this structural tool.
"""
from collections import deque
from pathlib import Path
import json,sys

def edge(u,v):return tuple(sorted((u,v)))
def reduce_packet(D):
 n=D['n'];board=set(D['board']);P=[set(map(tuple,p))for p in D['pages']]
 assert len(P)==2 and not P[0]&P[1]
 assert all(0<=u<v<n for p in P for u,v in p)
 if 'edges' in D:
  assert P[0]|P[1]==set(map(tuple,D['edges']))
 private=set();marks={};Q=[{e for e in p if set(e)<=board}for p in P]
 for i,M in enumerate(D['modules']):
  S=set(M['guards']);I=set(M['private'])
  assert len(S)>=2 and S<=board and not I&(board|private)
  private |= I
  marks.update({u:i for u in I})
 assert private|board==set(range(n))
 for u,v in set.union(*P):
  if u in marks and v in marks:assert marks[u]==marks[v]
  if (u in marks) != (v in marks):
   a,b=(u,v)if u in marks else(v,u)
   assert b in D['modules'][marks[a]]['guards']
 paths=[]
 for i,M in enumerate(D['modules']):
  S=set(M['guards']);T=S|set(M['private'])
  R=[{e for e in p if set(e)<=T}for p in P]
  hit=None
  for j,p in enumerate(R):
   adj={u:[]for u in T}
   for u,v in sorted(p):adj[u].append(v);adj[v].append(u)
   for start in sorted(S):
    F=deque([start]);seen={start:None}
    while F:
     u=F.popleft()
     if u!=start and u in S:
      path=[u]
      while path[-1]!=start:path.append(seen[path[-1]])
      hit=(j,list(reversed(path)));break
     for v in adj[u]:
      if v not in seen:seen[v]=u;F.append(v)
    if hit:break
   if hit:break
  if hit:
   j,path=hit; e=edge(path[0],path[-1])
   if e not in Q[1-j]:Q[j].add(e)
   paths.append([j,path]);continue
  g=min(S);f=lambda u:g if u in S else u
  U=[{edge(f(u),f(v))for u,v in p}for p in R];U[1]-=U[0]
  assert all(u<v for p in U for u,v in p)
  return dict(kind='quotient',module=i,vertices=sorted((T-S)|{g}),pages=list(map(sorted,U)))
 return dict(kind='board',vertices=sorted(board),pages=list(map(sorted,Q)),paths=paths)

def replay():
 N=json.loads(Path(__file__).with_name('quiet-nand-20.json').read_text())
 D=dict(n=N['n'],pages=N['pages'],board=N['guards'],
        modules=[dict(guards=N['guards'],private=list(range(17)))])
 out=reduce_packet(D);assert out['kind']=='board' and len(out['paths'])==1
 j,path=out['paths'][0]
 assert len(path)>=3 and {path[0],path[-1]}<=set(D['board'])
 assert not set(path[1:-1])&set(D['board'])
 assert all(edge(a,b)in set(map(tuple,D['pages'][j]))for a,b in zip(path,path[1:]))
 print('quiet ternary gate reduces by page',j,'path',path)
 # Structural quotient example (not a claim of exact NAE or of rank).
 E=dict(n=6,board=[0,1,2],pages=[[[0,3],[1,4]],[[1,3],[2,5]]],
        modules=[dict(guards=[0,1,2],private=[3,4,5])])
 z=reduce_packet(E)
 assert z==dict(kind='quotient',module=0,vertices=[0,3,4,5],
                pages=[[(0,3),(0,4)],[(0,5)]])
 print('distinct-component quotient and cross-page deduplication replayed')
if __name__=='__main__':
 if len(sys.argv)==1:replay()
 else:print(json.dumps(reduce_packet(json.loads(Path(sys.argv[1]).read_text()))))
