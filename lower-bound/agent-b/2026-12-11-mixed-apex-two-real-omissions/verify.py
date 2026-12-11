"""Independent coverage and hereditary page-budget replay, without a solver."""
import json,itertools as I
from pathlib import Path
D=Path(__file__).parent
e=lambda u,v:tuple(sorted((u,v)))
cl=lambda U:{e(u,v)for u,v in I.combinations(U,2)}
bp=lambda U,V:{e(u,v)for u,v in I.product(U,V)}
def ore(R,k,s):
 assert len(R)==2*k-1
 U,V=R[:k],R[k:]
 return (cl(U)-{e(*U[:2])})|cl(V)|bp(U[:1],V[:s])|bp(U[1:2],V[s:])
def excess(F,C,U):
 assert len(U)>=3
 q=sum({u,v}<=U for u,v in F);s=len(U&C)
 bound=(3*len(U)-6)+min(3*len(U)-6,3*len(U)-3-s)
 assert q>bound
 return len(U),q,s,bound
d=json.loads((D/'examples.json').read_text());A=d['B29'];W=set(d['obstructions']['B29 universal'][1][0])
print('B29 hereditary asymmetric obstruction',excess(set(map(tuple,A['edges'])),set(A['contacts']),W))
p,r,s,t=d['A_mixed_parameters'];assert (p,s)==(7,6)
for i,x in enumerate(d['variants']):
 n=x['n'];F=set(map(tuple,x['edges']));A,B=map(set,x['groups']);R,T=x['terminals'];C=set(x['contact'])
 assert n==29 and len(A)==2 and len(B)==3 and len(A|B|set(R)|set(T))==n
 assert F==ore(R,p,r)|ore(T,s,t)|cl(A)|cl(B)|bp(A,R)|bp(B,T)|set(map(tuple,x['central_comparisons']))
 guards=set(x['guards']);assert guards<=A|B and C==set(R+T)|guards
 for a,b in I.product(A,B):assert e(a,b)in F or bool({a,b}&guards)
 # In a k-1 colouring of a k-Ore body, the old deficient roots coincide,
 # leaving its right (k-1)-clique too few colours. Thus the two bodies
 # exactly fill the complementary palettes of their docks in ordinary nine.
 # An apex colour absent from both bodies occurs once in each dock,
 # so the matching dock pair is nonadjacent and one endpoint is guarded.
 E=F|bp([n],C);w=x['word10']
 assert len(w)==n+1 and set(w)==set(range(10)) and all(w[u]!=w[v]for u,v in E)
 Z=set(d['obstructions'][f'one-sheet-mixed-spokes-{i}'][1][0])
 print('exact ten',n+1,len(E),'; pure one-sheet apex forbidden by',excess(F,C,Z))
 # When neither contact side may be empty, test the local budgets explicitly.
 if i==0:
  U=set(B)|set(T)
  m=sum({u,v}<=U for u,v in F);k=len(U);contact=len(C&U)
  assert (k,m,contact)==(14,65,11)
  caps=[min(3*k-6,3*k-3-i)+min(3*k-6,3*k-3-(contact-i))for i in range(contact+1)]
  assert caps[0]<m==caps[1]
  print('Right spoke must use both sheets; with a single light spoke the two planar budgets are saturated.')
for x in d['two_real_omissions']:
 n=x['n'];F=set(map(tuple,x['edges']));A,B=map(set,x['dock'])
 R,T=x['bodies'];U=A|set(R);V=B|set(T);x0,y0=x['omitted'];g=x['guard'];a,=A-{g}
 assert (len(U),len(V),len(U|V))==(15,14,29)
 assert x0 in R and y0 in T and g in A
 C=set(x['contacts']);assert C==(set(R+T)-{x0,y0})|{g}
 left=ore(R,p,r)|cl(A)|bp(A,R);right=ore(T,s,t)|cl(B)|bp(B,T)
 cross=bp([a],B)|{e(a,y0)}|bp(B,[x0])|{e(x0,y0)}
 assert F==left|right|cross and len(cross)==8
 assert all(not set(f)<=C for f in cross)
 assert all((f[0]in U and f[1]in V)or(f[1]in U and f[0]in V) for f in cross)
 assert not any((set(f)&V and set(f)&V<=C)or(set(f)&U and set(f)&U<=C)for f in cross)
 assert (len(left),len(right),len(U&C),len(V&C))==(68,65,13,10)
 # If apex colour is in both docks the pair is either a real comparison
 # or uses g, adjacent to the apex. If in just one dock, it must reach
 # the opposite omission, where the real veto blocks it. Otherwise the
 # colour must reach both x0 and y0, which are adjacent.
 E=F|bp([n],C);w=x['word10'];assert set(map(tuple,x['full_edges']))==E
 assert len(w)==n+1 and set(w)==set(range(10)) and all(w[u]!=w[v]for u,v in E)
 print('30/164 exact ten with two actual omitted spokes; at least two spokes required on each sheet',x['omitted'])
