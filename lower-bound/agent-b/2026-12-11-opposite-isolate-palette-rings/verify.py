"""Replay opposite-isolate native rings and all minimal-colour modes."""
import itertools as I,json
from pathlib import Path
from rotation_replay import verify_pages,edge
def K(U):return set(I.combinations(sorted(U),2))
def proper(E,c):return all(c[u]!=c[v]for u,v in E)
for d in json.loads(Path(__file__).with_name('charts.json').read_text()):
 P=verify_pages(d);E=set.union(*P)
 k=d['leaves'];n=d['n'];R=d['rows'];t=k+4
 A=[L[2]for L in R];B=[L[3]for L in R];Z=[L[4]for L in R]
 assert n==3*(k+3)+2 and len(set(z for L in R for z in L))==n
 assert all(L[:2]==[0,1] and len(L)==k+5 for L in R)
 assert set.intersection(*(set(L)for L in R))=={0,1}
 F={(0,1)}|K(A)|K(B)
 for a,q,p,s,z,*U in R:
  F|=K(U)|{edge(u,v)for u in [z]+U for v in (a,q,p,s)}|{edge(q,p),edge(s,a),edge(p,s)}
 assert F==E and K(A)<=P[0] and K(B)<=P[1]
 assert not any(1 in f for f in P[0]-{(0,1)})
 assert not any(0 in f for f in P[1]-{(0,1)})
 assert set(d['word'])==set(range(t)) and proper(E,d['word'])
 # If t-1 colours suffice, after anchors there are k+1 hues. A real
 # k-clique in each row leaves at most one shared spare for p and s.
 # Every row then needs its own anchor on one rail, which is impossible
 # across the two literal triangles. The same excludes the zero mode in t
 # colours, when every row uses k+1 palette hues.
 cnt=0
 for C in I.product(range(-1,k),repeat=3):
  if max(C)<0:continue
  c=[None]*n;c[:2]=[0,1];b=next(i for i,h in enumerate(C)if h>=0)
  for i,x,y in ((b,2,3),((b+1)%3,0,4),((b+2)%3,5,1)):
   _,_,p,s,z,*U=R[i];c[p],c[s]=x,y
   F=iter(sorted(set(range(t))-{0,1,x,y}))
   for u in U:c[u]=next(F)
   c[z]=c[U[C[i]]]if C[i]>=0 else next(F)
   assert all((c[z]==c[u])==(C[i]==j)for j,u in enumerate(U))
  assert proper(E,c);cnt+=1
 assert cnt==(k+1)**3-1
 print(n,len(E),list(map(len,P)),f'chi={t}',cnt,'exact minimum-colour modes')
