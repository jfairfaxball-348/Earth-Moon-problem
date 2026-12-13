"""Portable verification of the thin two-hue selector and its literal triangle."""
from itertools import combinations
from pathlib import Path
import json
from rotcheck import e,planar_rotation
from colorproof import decision
P=Path(__file__).parent
def cn(V):return {e(a,b)for a,b in combinations(V,2)}
def word(E,w,k):
 assert len(set(w))==k and all(w[u]!=w[v] for u,v in E)
def old_rows(d):
 n=15;p,q,x=d['poles']+[d['root']]
 assert (p,q,x)==(4,12,14)
 for entry in d['sources']:
  Q=[set(map(tuple,L))for L in entry['pages']]
  E=Q[0]|Q[1]
  assert len(E)==59 and not Q[0]&Q[1]
  for L,r in zip(Q,entry['rot']):planar_rotation(n,L,r)
  yield E,Q
def outward(Q,x,A):
 Z={x};todo=[x]
 N={}
 for u,v in Q:
  N.setdefault(u,set()).add(v);N.setdefault(v,set()).add(u)
 while todo:
  C=N.get(todo.pop(),set())-Z-set(A);Z.update(C);todo.extend(C)
 return {a for a in A if N.get(a,set())&Z}
if __name__=='__main__':
 d=json.loads((P/'data.json').read_text());p,q=d['poles'];x=d['root'];V=range(15);A={p,q}
 S=list(old_rows(d));E=S[0][0]
 assert all(F==E for F,Q in S)
 v={e(p,x),e(q,x)}
 assert not E&v and e(p,q)in E
 K=d['restore_clique'];assert len(K)==9 and q not in K and cn(K)<=E|{e(p,x)}
 word0,nodes=decision(15,E|v,9,tuple(K))
 assert word0 is None
 # Any hypothetical old eight-word would become a nine-word of E+v
 # after changing x to a new ninth hue. Thus every old word needs nine.
 # The exact search on E+v (which is NOT just a K9 proof) implies in
 # every old nine-word the root lies in the two marked pole hues.
 for i,w in enumerate(d['words']):
  assert len(w)==15
  word(E,w,9)
  assert w[x]==w[(p,q)[i]]!=w[(q,p)[i]]
 assert all(outward(L,x,A)==A for _,Q in S for L in Q)
 # For every ownership, the hard-pole path must exist in each page
 # with the other pole deleted: otherwise that page could insert the
 # root–hard-pole edge and the literal K9 would be biplanar.
 # The known ownerships happen to reach both, a stronger fact only
 # for those displayed drawings.
 J=[{int(u):v for u,v in M.items()}for M in d['triangles']['maps']]
 n=d['triangles']['n'];assert n==32 and all(min(u,v)>=3 for u,v in E)
 assert all(set(j)==set(range(3,15))and len(set(j.values()))==12 for j in J)
 for a,b in combinations(J,2):assert set(a.values())&set(b.values())=={0,1}
 assert all(j[p]==0 and j[q]==1 for j in J)
 B={e(j[u],j[v])for j in J for u,v in E};R=[j[x]for j in J]
 assert len(B)==175
 T=cn(R);X=set(map(tuple,d['triangles']['edges']))
 assert X==B|T and len(X)==178
 # Every root lies in the same pair of hues in any 9-colouring;
 # three roots on an actual triangle contradict this condition.
 w=d['triangles']['word10'];assert len(w)==n
 word(X,w,10)
 print('32/178 exactly ten, explicit ten-word; hard pole survives both sheets with other pole deleted. Both individual restorations are nonbiplanar; any cross root comparison of these wings is excluded.',nodes)
