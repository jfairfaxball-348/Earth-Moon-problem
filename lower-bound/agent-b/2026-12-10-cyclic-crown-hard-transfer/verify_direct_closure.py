from itertools import combinations
import json
from pathlib import Path
D=json.loads(Path(__file__).with_name('direct-closure.json').read_bytes()); n=D['n']; V=range(n); E=set(map(tuple,D['base']))
P=sorted(set(combinations(V,2))-E); J={f:1<<i for i,f in enumerate(P)}
K=[];W=[]
assert n==19 and len(E)==98
for U in combinations(V,9):
 if len(Q:=[J[p]for p in combinations(U,2)if p in J])<=4:K.append(sum(Q))
K=list(set(K))
for w in D['words']:
 assert len(w)==n and all(0<=x<9 for x in w)
 assert all(w[u]!=w[v]for u,v in E)
 W.append(sum(J[(u,v)]for u,v in P if w[u]==w[v]))
# Every four-edge set either contains a cap producing K9 or some proper
# nine-word avoids all four edges. A smaller K9-free set either extends
# to a K9-free four-set or can be checked explicitly; we check all sizes.
stats=[]
for i in range(5):
 c=[0,0]
 for S in combinations(J.values(),i):
  mask=sum(S)
  if any(q&mask==q for q in K):
   c[0]+=1
  elif any(mask&q==0 for q in W):
   c[1]+=1
  else:raise AssertionError(S)
 stats.append(c)
print('covered (K9, proper nine) for 0..4 added edges:',stats)
