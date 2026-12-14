"""Optional regeneration with NetworkX 3.4.2. Verify with examples.py."""
import networkx as nx
from itertools import combinations
from collections import Counter
import json

from verify import check_layers,partitions,order,norm


def make(x, M, T):
 n,P,F=check_layers(x['block'])
 j=x['layer']-1;S=set(x['S'])
 A=P[j]; B=P[1-j]
 pairleft = M-{e for t in T for e in combinations(t,2)}
 rows=sorted(T)+sorted(pairleft)
 def pick(t):
  return (sum(max(0,5-load[v]) for v in t),t)
 load=Counter()
 def charge(t):
  for v in t:load[v]+=2
  if len(t)==2:load[t[0]]+=1
 for t in rows:charge(t)
 while min(load[i]for i in S)<5:
  t=max(M,key=pick)
  rows.append(t);charge(t)
 c=len(rows)
 ico=nx.icosahedral_graph()
 pit=next(t for t in combinations(ico.nodes,3) if all(ico.has_edge(*e)for e in combinations(t,2)))
 key=dict(zip(list(pit)+sorted(set(ico)-set(pit)),[0,11]+list(range(1,11))))
 def vert(i,h):return n+c*h+i%c
 for i,t in enumerate(rows):
  A.update(order((vert(i,key[u]),vert(i,key[v]))) for u,v in ico.edges)
  outer=[vert(i,z) for z in [0,11,1]]
  if len(t)==3:
   A.update((v,z)for a,v in enumerate(t)for k,z in enumerate(outer)if a!=k)
  else:
   A.update((v,z)for a,v in enumerate(t)for k,z in enumerate(outer)if a==0 or k!=2)
 for h in range(12):
  B.update(order((vert(i,h),vert(i+1,h)))for i in range(c))
  if h!=11:
   B.update((vert(i,h),vert(i+t,h+1))for i in range(c)for t in (1,2))

 for h in (0,11):
  B.update((vert(0,h),vert(i,h))for i in range(2,c-1))
 face=next(iter(sorted(t for t in F[1-j] if set(t)<=S)),None)
 cap=[vert(0,4),vert(1,4),vert(2,5)]
 if face:
  B.update((v,z)for a,v in enumerate(face)for k,z in enumerate(cap)if a!=k)
 else:
  pair=min(e for e in B if set(e)<=S)
  B.update((v,z)for a,v in enumerate(pair)for k,z in enumerate(cap)if a==0 or k!=2)
 assert not A&B
 N=n+12*c
 deg=Counter(v for e in A|B for v in e)
 print(n,c,N,len(A|B),min(deg.values()),min(deg[i]for i in range(n,N)),flush=True)
 rot=[]
 for page in P:
  ok,H=nx.check_planarity(nx.Graph(sorted(page)));assert ok
  rot.append([list(H.neighbors_cw_order(v)) for v in range(N)])
 pages=check_layers(x['block'])[1]
 words={norm(w,x['S']):w for w in partitions(n,pages[0]|pages[1])}
 # Extend the core colouring with saturation-degree greedy selection.
 adj=[set()for _ in range(N)]
 for u,v in A|B:adj[u].add(v);adj[v].add(u)
 colours=[]
 for sig,w in sorted(words.items()):
  C=dict(enumerate(w))
  while len(C)<N:
   avail=set(range(N))-C.keys()
   forb={i:{C[v]for v in adj[i]if v in C}for i in avail}
   u=max(avail,key=lambda i:(len(forb[i]),len(adj[i]&avail),-i))
   free=set(range(9))-forb[u]
   if not free:break
   C[u]=min(free)
  assert len(C)==N
  colours.append([C[i] for i in range(N)])
 return {'n':N,'rotation':rot,'colours':colours}
allw=[]
for x in json.load(open('contacts.json')):
 for z in x['minimal']:
  allw.append(make(x,set(map(tuple,z['pairs'])),set(map(tuple,z['triples']))))
json.dump(allw,open('realised.json','w'),separators=(',',':'))
