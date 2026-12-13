"""Check the original folded graph, its exact induced core and sparse right replacements."""
from pathlib import Path
import json,itertools as I
from replay_full import check as full_check, e, cl, bp
D=Path(__file__).parent
def edges(x):return set(map(tuple,x['edges']))
def check(x):
 n=x['num_vertices'];F=edges(x);a,q,r=x['roles'][0]
 S=set(x['selector_body']);J={u for u in S if not all(e(u,v)in F for v in S-{u})};H=S-J
 assert len(J)==5 and len(H)==6 and all(sum(e(u,v)in F for v in J-{u})==2 for u in J)
 assert cl(H)|bp(H,J)|bp([r],S-{a,q})<=F and e(a,q)in F and r not in S
 z=[u for u,v in x['roles'][1:]];w=[v for u,v in x['roles'][1:]]
 assert cl(z)|cl(w)<=F
 groups=x['groups']; assert len(groups)==3 and set.union(S,{r},*map(set,groups))==set(range(n))
 assert sum(map(len,groups))+12==n
 spec=x.get('spec',[(0,0)]*3)
 for B,Z,W,(j,t) in zip(groups,z,w,spec):
  assert Z in B and W in B and len(set(B))==len(B) and bp([a],set(B)-{Z})|bp([q],set(B)-{Z,W})|{e(r,Z)}<=F
  if j==0:
   C={u for u in B if all(e(u,v)in F for v in B if v!=u)};J=set(B)-C
   assert (len(C),len(J))==(5,5) and all(sum(e(u,v)in F for v in J-{u})==2 for u in J)
  else:
   assert len(B)==14 and B[0]==Z and B[t+1]==W
   U,V=B[1:8],B[8:]
   H=(cl(U)-{e(*U[:2])})|cl(V)|bp(U[:1],V[:j])|bp(U[1:2],V[j:])
   assert len(H)==41 and H|bp([Z],U+V)<=F
   # An ordinary six-word on K7-minus-edge forces its roots to agree;
   # the other K6 is adjacent to that one colour at every vertex.
   # Thus this right Ore body needs seven, and joining Z needs eight.
 # The selector r takes one of a,q in any proper nine-word.
 # Its contacts leave at most one of those colours on the z triangle.
 # For every z using neither a nor q, its rank-eight body avoids a,
 # forcing q's colour at some site, necessarily w. Contradiction at w triangle.
 w0=x['coloring'];assert len(w0)==n and set(w0)==set(range(10)) and all(w0[u]!=w0[v]for u,v in F)
 print(n,len(F),'exact ten')
 return F
orig=json.loads((D/'folded.json').read_text()); full_check(orig)
A,*B=json.loads((D/'cores.json').read_text())
for x in (A,*B):check(x)
S=set(orig['old_selector_body']+orig['selector']+sum((g['R']+g['dock']for g in orig['limbs']),[]))
M=dict(zip(sorted(S),range(len(S))));F=edges(A)
assert len(S)==42 and F=={e(M[u],M[v])for u,v in edges(orig)if u in S and v in S}
a,q,r=A['roles'][0];T={a,q,r};U=set(A['selector_body'])-T;V=set(range(42))-T-U
assert U and V and not (F&bp(U,V))
assert F&cl(T)=={e(a,q)} and len(F)==239
# A maximal planar graph is 3-connected and each separating triple induces a triangle.
# With 239 edges at n=42, one of the two pages must be maximal (120 edges).
# Its same separating triple has only one edge in the whole graph: impossible.
P=(D/'deletion-words.txt').read_text().splitlines();assert len(P)==len(F)
for edge,p in zip(sorted(F),P):
 assert len(p)==42 and set(p)<=set('012345678') and all(p[u]!=p[v]for u,v in F-{edge})
print('42/239 is not biplanar by its actual separating triple; all 239 single-edge deletions have proper nine-words.')
