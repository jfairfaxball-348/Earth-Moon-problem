"""Exact list propagation for a connected unicyclic exterior."""
from pathlib import Path
import json,sys
from collections import deque,Counter
def profile(graph,board,word):
 E={tuple(e) for e in graph['edges']}
 X={u:set() for u in range(board,graph['n'])}
 L={u:set(range(9)) for u in X}
 assert len(word)>=board and all(word[i]!=word[j] for i,j in E if j<board)
 for i,j in E:
  if i>=board:X[i].add(j);X[j].add(i)
  elif j>=board:L[j].discard(word[i])
 return X,L
def solve(X,L):
 X={i:set(s) for i,s in X.items()};L={i:set(s) for i,s in L.items()}
 assert X and sum(map(len,X.values()))==2*len(X)
 order=[];Q=deque(i for i,s in X.items() if len(s)==1)
 while Q:
  i=Q.popleft()
  if i not in X or len(X[i])!=1:continue
  j,=X.pop(i);col=L.pop(i)
  if not col:return None
  if len(col)==1:L[j]-=col
  X[j].remove(i);order.append((i,j,col))
  if len(X[j])==1:Q.append(j)
 assert all(len(s)==2 for s in X.values())
 i=min(X); ring=[i,min(X[i])]
 while i not in X[ring[-1]]-set(ring[-2:-1]):
  nxt,=X[ring[-1]]-set(ring[-2:-1]);ring.append(nxt)
 assert len(ring)==len(X)==len(set(ring))
 for c in sorted(L[i]):
  Q={c:[c]}
  for u in ring[1:]:
   Q={d:q+[d] for z,q in Q.items() for d in L[u] if z!=d}
  row=next((p for d,p in Q.items() if d!=c),None)
  if row is None:continue
  W=dict(zip(ring,row))
  for u,j,cset in reversed(order):W[u]=min(cset-{W[j]})
  return W
 return None
if __name__=='__main__':
 D,A,M=[json.load(open(f,encoding='utf-8')) for f in sys.argv[1:]]
 out=Counter();W=[]
 for word in list(map(lambda t:list(map(int,t)),M))+[D['reference'],A['reference']]:
  res=tuple(int(solve(*profile(G,59,word)) is None) for G in (A,D))
  out[res]+=1
  if len(W)<1 and res==(0,1):W.append(word)
 for G in (A,D):
  for w in [list(map(int,t)) for t in M]+[D['reference'],A['reference']]:
   x=solve(*profile(G,59,w))
   if x is not None:
    z=w[:59]+[x[i] for i in range(59,G['n'])]
    assert all(z[i]!=z[j] for i,j in G['edges'])
 print(sorted(out.items()),'including two targeted reference words')
