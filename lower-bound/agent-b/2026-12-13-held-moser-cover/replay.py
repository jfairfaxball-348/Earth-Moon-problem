"""Exact nonclique held-cover charts and hereditary screens for mounting."""
from itertools import combinations,product
from pathlib import Path
from base64 import b85decode
from gzip import decompress
import json
from rotcheck import e,planar_rotation
P=Path(__file__).resolve().parent
def K(S):return set(combinations(sorted(S),2))
def word(w,n,E,k):
 assert len(w)==n and set(w)==set(range(k))and all(w[u]!=w[v]for u,v in E)
def replay(d):
 n=d['n'];p=d['inlet'];old=set(range(12));assert n==14 and p==[12,13]
 B=[set(map(tuple,q))for q in d['base']];E0=set.union(*B)
 Q=[set(map(tuple,p))for p in d['pages']];E=set.union(*Q)
 assert not Q[0]&Q[1]and E==set(map(tuple,d['edges']))and len(E)==68
 for p0,r in zip(Q,d['rot']):planar_rotation(n,p0,r)
 C=set(d['old_clique']);M=old-C
 spindle=(K({0,9,10,11})-{(9,11)})|(K({1,7,8,11})-{(8,11)})|{(8,9)}
 assert len(C)==5 and M=={0,1,7,8,9,10,11}
 assert E0==K(C)|{e(u,v)for u,v in product(C,M)}|spindle and E&K(old)==E0
 # The two diamonds force their nonadjacent tips 9 and 8 to
 # share 11's hue in a 3-word, contradicting the old 8--9 edge.
 # Thus the old graph uses nine hues. The added inlets cover it
 # exactly once; equality would leave just eight available hues.
 F=E-E0
 assert len(F)==12 and all(sum(e(u,v)in F for v in p)==1 for u in old)
 w=d['word9'];word(w,n,E,9);assert w[12]!=w[13]
 assert F=={tuple(f)for f,_ in d['reserves']}and len(d['reserves'])==12
 for f,w in d['reserves']:
  word(w,n,E-{tuple(f)},9);assert w[12]==w[13]and w[f[0]]==w[f[1]]
 print('Verified all 12 held comparisons, including full equal-end words.')
def screen(d):
 root=d['root'];R=set(map(tuple,root['edges']));term={14,28,29,30};i=(28,29);j=(14,30);S={1,4,31}
 assert root['n']==35 and len(R)==175 and R&K(term)=={e(u,v)for u,v in product(i,j)}
 assert {e(u,v)for u,v in product(S,term)}<=R
 # Every donor label is touched by each terminal pair. Identifying
 # these 3 donor labels with the root separator gives 6 duplicate
 # terminal contacts in addition to the required 2 per donor label.
 t=len(R&K(term));delta=sum(sum(e(u,v)in R for v in term)-2 for u in S)
 assert (t,delta)==(4,6)
 assert 56+2*12+delta+t==90>6*(12+4)-12==84
 assert 50+2*11+delta+t==82>6*(11+4)-12==78
 print('This separator cannot support both complete covers on one Moser or Sulanke donor.')
if __name__=='__main__':
 d=json.loads(decompress(b85decode(''.join((P/'proof.b85').read_text().split()))))
 for e0 in d['charts']:replay(e0)
 screen(d)
