"""Replay exact ten for a shared two-colour selector plus three rank-only limbs."""
import itertools as I, json, sys
from pathlib import Path
e=lambda a,b:tuple(sorted((a,b)))
cl=lambda X:set(I.combinations(sorted(X),2))
bp=lambda U,V:{e(u,v)for u,v in I.product(U,V)}
def cycle(R):return {e(u,v)for u,v in zip(R,R[1:]+R[:1])}
def join_cycle(R):return cl(R[:-5])|bp(R[:-5],R[-5:])|cycle(R[-5:])
def check(d):
 n=d['num_vertices'];F=set(map(tuple,d['edges']));a,q,r=d['selector']
 S=d['old_selector_body'];H={v for v in S if all(e(v,u)in F for u in S if v!=u)};J=set(S)-H
 assert len(H)==6 and len(J)==5
 G=cl(H)|bp(H,J)|{x for x in F if set(x)<=J}
 assert all(sum(u in x for x in G if set(x)<=J)==2 for u in J)
 assert len(G)==50 and len(H|J)==11 and {a,q}<=H|J and r not in H|J
 assert G|{e(a,q)}|bp([r],set(S)-{a,q})<=F
 L=d['limbs'];assert len(L)==3
 for X in L:
  A,B,C,Z,W,K=X['L'],X['R'],X['dock'],X['z'],X['w'],X['k']
  assert (len(A),len(B),len(C))==(K+2,K+1,9-K) and len(set(A+B+C+[q]))==len(A+B+C)+1
  assert X['a']==a and X['q']==q and Z in B and W in B and a in A and X['b'] in A
  D=(join_cycle(A)-{e(a,X['b'])})|join_cycle(B)|cl(C)|bp(C,A+B+[q])
  D|=bp([a],set(B)-{Z})|{e(X['b'],Z),e(a,q),e(r,Z)}|bp([q],set(B)-{Z,W})
  assert e(a,X['b']) in join_cycle(A) and (D<=F)
 assert cl([x['z']for x in L])|cl([x['w']for x in L])<=F
 # In any nine-colouring, selector uses a or q. The real r-z edges exclude
 # that one hue at all z, so the z triangle has >=2 hues outside {a,q}.
 # For each of those z, its limb's right half avoids a and needs k-1 of the
 # k nondock hues, forcing q's hue at the corresponding w. Contradiction.
 word=d['coloring'];assert len(word)==n and set(word)==set(range(10)) and all(word[u]!=word[v] for u,v in F)
 print(n,len(F),'exact ten; no geometric claim')
if __name__=='__main__':
 for f in sys.argv[1:]:check(json.loads(Path(f).read_text()))
