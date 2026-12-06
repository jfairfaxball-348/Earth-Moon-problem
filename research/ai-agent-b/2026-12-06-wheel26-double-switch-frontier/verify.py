"""Enumerate every edit not covered by a literal proper-nine palette bank."""
import argparse,collections,itertools as I,json
from pathlib import Path

def build(root,pal):
 n=root['n'];E=sorted(tuple(x) for x in root['edges']);O=sorted(set(I.combinations(range(n),2))-set(E));P=collections.defaultdict(set)
 for z in pal:
  assert len(z)==n and all(type(x)==int and 0<=x<9 for x in z)
  W=tuple(i for i,(u,v) in enumerate(E) if z[u]==z[v])
  if 0<len(W)<=2:
   V=sum(1<<i for i,(u,v) in enumerate(O) if z[u]==z[v]);P[W].add(V)
 assert all((i,) in P for i in range(len(E)))
 K=(1<<len(O))-1;stats=collections.Counter();rows=[]
 for d in (1,2):
  for D in I.combinations(range(len(E)),d):
   V=set(P.get(D,()))
   for j in D:V.update(P[(j,)])
   assert V
   L=sorted(V,key=int.bit_count);c=L[0]
   R=set()
   while c:
    a=c&-c;c^=a
    S=K;one=True
    for b in L[1:]:
     if not a&b:
      one=False;S&=b
      if not S:break
    j=a.bit_length()-1
    if one:
     R.add((j,));S=K^a
    while S:
     b=S&-S;S^=b;k=b.bit_length()-1
     R.add(tuple(sorted((j,k))))
   stats['deletion_sets']+=1;stats['uncovered_edits']+=len(R)
   if R:stats['uncovered_deletion_sets']+=1
   for r in sorted(R):rows.append([D,r])
 return E,O,rows,stats


def main():
 import gzip
 p=Path(__file__).resolve().parent
 q=json.loads((p/'root.json').read_text())
 with gzip.open(p/'evidence.json.gz','rt') as f:T=json.load(f)
 B=T['deck'];V=T['classification'];pal=T['palettes']
 E,O,R,S=build(q,pal)
 assert E==list(map(tuple,B['root_edges'])) and O==list(map(tuple,B['absent_edges']))
 assert R==[[tuple(d),tuple(a)] for d,a in B['edits']]
 assert S==B['counts']==dict(deletion_sets=10153,uncovered_edits=114,uncovered_deletion_sets=54)
 assert len(R)==len(V['rows'])
 Q=[];C=collections.Counter()
 for i,((d,a),r) in enumerate(zip(R,V['rows'],strict=True)):
  X=set(E)-{E[k] for k in d}|{O[k] for k in a}
  assert r['index']==i
  assert {tuple(e) for e in r['removed']}=={E[k] for k in d}
  assert {tuple(e) for e in r['added']}=={O[k] for k in a}
  if r['state']=='isomorphic':
   M={int(x):y for x,y in r['mapping'].items()}
   assert set(M)==set(M.values())==set(range(q['n'])) and r['representative']<i
   assert {tuple(sorted((M[u],M[v]))) for u,v in X}==Q[r['representative']]
   C['isomorphic']+=1
  else:C['representative']+=1
  Q.append(X)
 assert C==dict(representative=10,isomorphic=104)
 print(dict(S),dict(C))
if __name__=='__main__':main()
