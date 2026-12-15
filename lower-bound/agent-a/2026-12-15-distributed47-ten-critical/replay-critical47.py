import json,itertools
from pathlib import Path
def e(u,v):return tuple(sorted((u,v)))
def maps(d):
 n=d['n'];V=d['modules']; generators=[]
 def perm(L):
  p=list(range(n))
  for a,b in L:p[a]=b;p[b]=a
  generators.append(p)
 for L in V:
  for i in range(3,6):perm([(L[i],L[i+1])])
 for group in [(0,1,5),(2,3,4)]:
  for i,j in zip(group,group[1:]):perm(zip(V[i],V[j]))
  a,b,_=d['anchors'][group[0]]
  perm([(a,b),*((V[i][0],V[i][1])for i in group)])
 perm([(0,3),(1,4),*(x for i,j in zip((0,1,5),(2,3,4))for x in zip(V[i],V[j]))])
 return generators
def orbit_table(d):
 A=set(map(tuple,d['edges']));left=A.copy();table={};I={};gens=maps(d)
 for g in gens:assert {e(g[a],g[b])for a,b in A}==A
 n=d['n']
 while left:
  a=min(left);Q=[a];D={a:tuple(range(n))};left.remove(a)
  for b in Q:
   p=D[b]
   for g in gens:
    c=e(g[b[0]],g[b[1]])
    if c in D:continue
    assert c in left
    left.remove(c);Q.append(c);D[c]=tuple(g[v]for v in p)
  table[a]=Q;I.update({c:(a,p)for c,p in D.items()})
 return table,I
def replay(d,W):
 n=d['n']; A=set(map(tuple,d['edges']));T,I=orbit_table(d)
 assert n==47 and len(A)==261 and len(T)==14
 X=d['anchors'];V=d['modules'];L=d['comparisons'];w=d['word10']
 assert len(w)==n and set(w)==set(range(10)) and all(w[a]!=w[b]for a,b in A)
 g=[(0,1,5),(2,3,4)]
 assert X==[[0,1,2] if i in g[0] else [3,4,2]for i in range(6)]
 assert V==[list(range(5+7*i,12+7*i))for i in range(6)]
 K=set()
 for x,y in zip(X,V):
  K|={e(a,b)for a,b in itertools.combinations(x+y,2)}-{e(a,b)for a,b in zip(x,y)}
 K|={e(V[i][j],V[k][j])for i,k,j in L}
 assert K==A and all(X[i][k]==X[j][k]for i,j,k in L)
 assert all(any(s[i]==s[j]==k for i,j,k in L)for s in itertools.product(range(3),repeat=6))
 assert set(W)==set(T)
 for q,z in W.items():
  assert len(z)==n and set(z)==set(range(9)) and all(z[a]!=z[b]for a,b in A-{q})
 for q,(k,g)in I.items():
  assert sorted(g)==list(range(n)) and e(g[k[0]],g[k[1]])==q
  z=[None]*n
  for a,v in enumerate(g):z[v]=W[k][a]
  assert len(z)==n and all(a in range(9)for a in z)
  assert all(z[a]!=z[b]for a,b in A-{q})
 assert all(any(a in f for f in A)for a in range(n))
 print('14 literal representatives lift to all 261 edge deletions; every proper subgraph admits nine.')
 print('The full graph has exact chromatic number ten; no planarity verdict.')
if __name__=='__main__':
 import sys
 d=json.loads(Path(sys.argv[1]).read_text())
 W={tuple(e):w for e,w in json.loads(Path(__file__).with_name('representative-deletion-words.json').read_text())}
 replay(d,W)
