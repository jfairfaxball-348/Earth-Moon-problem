from pathlib import Path
from itertools import combinations,product
from collections import Counter
import json,sys,networkx as nx
H=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent
n=59;A=json.loads((Path(sys.argv[2]) if len(sys.argv)>2 else H.parent/'audit1450'/'graft-59.json').read_text())
D,T=[json.loads((H/f).read_text())for f in ('tri-base.json','tri-plus.json')]
def verify(d):
 P=[{tuple(e) for e in p}for p in d['pages']];E=P[0]|P[1]
 assert not(P[0]&P[1]) and E=={tuple(e) for e in d['edges']}
 assert len(d['word9'])==d['n'] and all(d['word9'][i]!=d['word9'][j] for i,j in E)
 for p,r in zip(P,d['rot']):
  assert nx.check_planarity(nx.Graph(p))[0]
  b=nx.PlanarEmbedding();b.set_data(dict(enumerate(r)));b.check_structure()
  assert {tuple(sorted(e)) for e in b.edges}==p
 return P,E
P0,E0=verify(A);P1,E1=verify(D);P2,E2=verify(T)
assert all(p<=q<=r for p,q,r in zip(P0,P1,P2))
assert len(E2-E1)==1 and E2-E1=={tuple(T['added'][:2])}
u=T['added'][1];assert sum(u in e for e in E2)==10
words=[tuple(map(int,w))for w in json.loads((H/'menu.json').read_text())]
def check(w):assert len(w)==59 and all(w[i]!=w[j] for i,j in E0)
for w in words:check(w)
X=Counter()
for i,j in combinations(range(n),2):
 if (i,j) in E0:continue
 k=sum(w[i]==w[j] for w in words);assert k;X[k]+=1
g=nx.Graph(E0);S=set();C=Counter()
for c in nx.enumerate_all_cliques(g):
 k=len(c)
 if k<=1:continue
 assert k<=7
 sig=(k,tuple(sum(1<<w[i]for i in c)for w in words))
 assert sig not in S;S.add(sig);C[k]+=1
assert list(C.values())==[292,666,863,631,240,36]
print('Menu',len(words),sum(X.values()),list(C.values()),'min nonedge occurrence',min(X))
def ext(E,w):
 check(w)
 r=[sorted(set(range(9))-{w[i]for i,j in E if j==v and i<59}) for v in range(59,62)]
 return [p for p in product(*r) if len(set(p))==3],r
assert not ext(E1,D['blocked_parent'])[0]
w=T['blocked_parent'];a,b=ext(E1,w),ext(E2,w)
assert a[0] and not b[0]
print('Genuine degree-ten addition',T['added'],a[1],b[1])
