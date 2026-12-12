"""Independent graph/packing replay, no SAT packages."""
import json
import sys
from itertools import combinations
from pathlib import Path
from packing_utils import independent_sets, no_bare_clique, no_induced_alpha2, cover_factory

def verify(d):
 n=d['n']
 assert n==29
 E=set(map(tuple,d['edges']))
 assert all(sum(v in q for q in E)>=9 for v in range(n)), 'target must retain the full 9-core'
 assert len(E)==len(d['edges']) and all(0<=a<b<n for a,b in E)
 r,s=d['held']
 assert (r,s)==(27,28) and (r,s) in E
 U=(1<<27)-1
 F={e for e in E if e[1]<27}
 assert F==set(map(tuple,d['old_edges']))
 assert not independent_sets(27,F,4)
 sets=independent_sets(27,F,3)
 B=cover_factory(27,sets)
 assert B(U)
 def mask(t):return sum(1<<v for v in t)
 assert d['nonneighbours']==[[v for v in range(27)if (v,p)not in E]for p in (r,s)]
 elig=[[(t,mask(t)) for t in sets if set(t)<=set(X) and B(U^mask(t))]for X in d['nonneighbours']]
 assert [[t for t,_ in q]for q in elig]==[list(map(tuple,q))for q in d['eligible']]
 assert all(elig)
 for a,A in elig[0]:
  for b,B0 in elig[1]:
   # Identical or overlapping triples cannot be distinct colour classes.
   assert A&B0 or not B(U^A^B0)
 w=d['word9_without_held']
 assert len(w)==n and set(w)==set(range(9)) and w[r]==w[s]
 assert all(w[a]!=w[b]for a,b in E-{(r,s)})
 for p,v in zip((r,s),d['words10']):
  assert len(v)==n and set(v)==set(range(10)) and all(v[a]!=v[b]for a,b in E)
  assert v[(r,s)[1-int(p==s)]]==9
 four=independent_sets(n,E,4)
 assert four and set(four)==set(map(tuple,d['alpha_fours']))
 assert not set.intersection(*map(set,four)), 'all four-sets cannot use one common old or new site'
 assert not independent_sets(n,E,5)
 pairs=sum(not set(A)&set(B0) for A,B0 in combinations(four,2))
 if 'thinning_history' in d:
  assert pairs==42, 'thinned examples must not rely on pairwise intersecting fours'
 assert no_bare_clique(n,E,9)
 ok,states=no_induced_alpha2(n,independent_sets(n,E,3))
 assert ok
 print(f'29/{len(E)}: exact ten via held pair, two individual 9-extensions, true crossed fours, no literal K9/19 alpha2; {states} guard states')

if __name__=='__main__':
 files=[Path(sys.argv[1])] if len(sys.argv)>1 else [Path(__file__).with_name(p) for p in ('targets.json','thinned.json')]
 for f in files:
  for d in json.loads(f.read_text()):verify(d)
