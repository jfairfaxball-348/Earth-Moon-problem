from itertools import combinations
from pathlib import Path
import json,sys,networkx as nx
from pysat.solvers import Cadical195
root=Path(__file__).resolve().parent
D=[json.loads(Path(f).read_text()) for f in sys.argv[1:]]
assert [d['n'] for d in D]==[25,26,27,28]
def pg(d):
 n=d['n'];E={tuple(e) for e in d['edges']};P=[{tuple(e) for e in a} for a in d['pages']]
 assert P[0]|P[1]==E and not P[0]&P[1] and len(E)==len(d['edges'])
 for p,R in zip(P,d['rot']):
  g=nx.Graph(p);assert nx.check_planarity(g)[0]
  b=nx.PlanarEmbedding();b.set_data(dict(enumerate(R)));b.check_structure()
  assert {tuple(sorted(e)) for e in b.edges()}==p
 for k in ([8,9] if n>25 else [9]):
  w=d[f'word{k}'];assert len(w)==n and all(0<=x<k for x in w) and all(w[i]!=w[j] for i,j in E)
 return E,P
pairs=[(16,21),(16,19),(18,20)]; copies=[11,8,9]; shifts=[(8,12),(10,12),(11,14)]
for j,d in enumerate(D):
 E,P=pg(d)
 if not j:continue
 e,p=pg(D[j-1]);t=shifts[j-1];n=d['n']
 assert (p[0]-{t},p[1]|{t})==tuple({x for x in y if x[1]<n-1} for y in P)
 assert E-e=={(u,n-1) for u in ((set(range(8,15))-{copies[j-1]})|set(pairs[j-1]))}
 print('transfer',n,t,list(map(len,P)))
e,_=pg(D[0]);E,P=pg(D[-1]);n=28
g=nx.Graph(E);print('clique',max(map(len,nx.find_cliques(g))))
print('output coface possible on pages', {ij:[nx.check_planarity(nx.Graph(p|{ij}))[0] for p in P] for ij in combinations(range(25,28),2)})
S=Cadical195();v=lambda i,c:1+9*i+c
for i in range(n):
 S.add_clause([v(i,c) for c in range(9)])
 for c,d in combinations(range(9),2):S.add_clause([-v(i,c),-v(i,d)])
for i,j in E:
 for c in range(9):S.add_clause([-v(i,c),-v(j,c)])
diff={}
for t,x in enumerate(copies):
 b=1+n*9+t;diff[t]=b
 for c in range(9):S.add_clause([-b,-v(x,c),-v(25+t,c)])
def parts(m,k=0):
 if not m:yield ()
 else:
  for x in range(min(9,k+1)):
   for w in parts(m-1,max(k,x+1)):yield (x,)+w
G=[(i-15,j-15) for i,j in e if i>=15];T=[[j-15 for i,j in e if i==u and j>=15] for u in range(15)]
out=[[0,0,[]],[0,0,[]]]
for w in parts(10):
 if any(w[i]==w[j] for i,j in G):continue
 h=set.intersection(*({w[j] for j in t} for t in T))
 if len(h)!=2 or any({w[u-15] for u in p}!=h for p in pairs[:2]):continue
 r=3 if {w[u-15] for u in pairs[2]}==h else 2
 for j in range(r-1):out[j][0]+=1
 pins=[v(15+i,c) for i,c in enumerate(w)]
 if not S.solve(assumptions=pins):continue
 for j in range(r-1):out[j][1]+=1
 for t in range(r):assert not S.solve(assumptions=pins+[diff[t]])
 for k in range(2,r+1):
  if all(not S.solve(assumptions=pins+[v(25+t,c)]) for t in range(k) for c in set(w)):
   out[k-2][2].append(''.join(map(str,w)))
for a,b,words in out:print(a,b,len(words),words)
assert [(a,b,len(w)) for a,b,w in out]==[(390,329,21),(127,111,5)]
