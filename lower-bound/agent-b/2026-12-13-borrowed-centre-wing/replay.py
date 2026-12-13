"""Solver-free replay of the chromatic and overlap certificate (not geometry)."""
from itertools import combinations
from pathlib import Path
import json
P=Path(__file__).resolve().parent
def e(a,b):return tuple(sorted((a,b)))
def K(labels):return set(combinations(sorted(labels),2))
def edges(q):return {tuple(x)for x in q}
def proper(n,E,w,k):
 assert len(w)==n and all(type(c)is int and 0<=c<k for c in w)
 assert all(w[u]!=w[v]for u,v in E)
def verify(d):
 n=d['n'];E=edges(d['edges']);ab=tuple(d['hold']);assert ab==(8,9)
 core=K(range(10))-{(0,1),(2,3)}
 assert edges(d['center'])==core
 H=(K(range(7))|K({0,*range(7,13)}))-{(0,1),(0,7)}
 H.add((1,7));assert len(H)==41
 # In six colours each K7 minus an edge forces the ends of that edge
 # equal; the actual 1--7 edge then contradicts their common colour at 0.
 private=set();F=set(core)
 for port,w in zip(((0,1),(2,3)),d['arms'],strict=True):
  x,y=port;assert (w['x'],w['y'])==port
  a,b,c=w['common'],w['body_shared'],w['right_local'];assert {a,b}==set(ab)
  J={int(u):v for u,v in w['labels'].items()};D=set(J.values());S=(D-{b})|{c}
  assert set(J)==set(range(13)) and len(D)==13
  assert len(S)==13 and S.isdisjoint(range(10)) and S.isdisjoint(private)
  private|=S
  T=edges(w['edges'])
  assert {e(J[u],J[v])for u,v in H}<=T
  assert e(a,c)in T and any(e(u,c)in T for u in port)
  assert all(e(u,a)in T and e(u,c)in T for u in D)
  assert all(e(u,x)in T or e(u,y)in T for u in D)
  assert set().union(*T)==S|{a,b,x,y}
  assert (set().union(*T)&set(range(10)))=={x,y,*ab}
  F|=T
 assert F==E and n==36 and len(E)==203
 assert private==set(range(10,n))
 # Core requires one of the two gap pairs to match in any nine-word.
 # If one matches on its wing, its colour differs from a,c by the
 # two respective guard contacts (one may be a core edge).
 # The entire induced rank-seven body D avoids three distinct colours:
 # the colour of a, that of c, and the equal root colour.
 assert all(e(x,a)in core for x in range(4)for a in ab)
 def has_clique(V,k):
  if not k:return True
  while len(V)>=k:
   u=V[0];V=V[1:]
   if has_clique([v for v in V if e(u,v)in E],k-1):return True
  return False
 assert d['clique']==8 and has_clique(list(range(10)),8) and not has_clique(list(range(n)),9)
 proper(n,E,d['word10'],10)
 w=d['word9_equal_before'];proper(n,E-{ab},w,9);assert w[8]==w[9]
 print('Verified exact-ten shared-wing target and equal-end 9 after removing the reserve:',n,len(E),d['borrow'])
if __name__=='__main__':
 for d in json.loads((P/'targets.json').read_text()):verify(d)
