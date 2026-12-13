from pathlib import Path
import itertools as I,json

def pairs(A):
 return set(I.combinations(sorted(A),2))

for d in json.loads(Path(__file__).with_name('graph.json').read_text()):
 n=d['n'];E=set(map(tuple,d['edges']));w=d['word10']
 assert n==48 and len(E)in (274,275) and len(E)==len(d['edges'])
 assert len(w)==n and set(w)==set(range(10)) and all(w[u]!=w[v]for u,v in E)
 G=[set()for _ in range(n)]
 for a,b in E:
  assert 0<=a<b<n
  G[a].add(b);G[b].add(a)
 I0,I1=map(set,d['select_interiors']);T0,T1=map(set,d['interfaces'])
 assert all(len(A)==3 for A in (T0,T1)) and all(len(A)==9 for A in (I0,I1))
 assert all(not A&B for A,B in I.combinations([I0,I1,T0,T1],2))
 for P,T in [(I0,T0),(I1,T1)]:
  assert len(pairs(T)-E)>=2
  assert set.union(*(G[u]for u in P))<=P|T
 for u,v in I.product(I0,I1):assert v not in G[u] and not G[u]&G[v]
 slack=6*n-12-len(E)
 assert slack<4
 print(n,len(E),'two disjoint 3-interfaces; total room',slack,'< required four; nonbiplanar')
