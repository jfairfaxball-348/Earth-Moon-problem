import importlib.util,itertools as I,json
from pathlib import Path
D=Path(__file__).resolve().parent
P=D.parent/'2026-12-08-force-palette-by-two-actually-overlapping-donors'
spec=importlib.util.spec_from_file_location('previous_exact_donor',P/'verify.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def E(W):return {m.edge(*f)for f in W}
def induced(E0,V):return {f for f in E0 if set(f)<=set(V)}
def k(V):return set(I.combinations(sorted(V),2))
def word(E0,w,n):assert len(w)==n and set(w)<=set(range(9))and all(w[u]!=w[v]for u,v in E0)
def part(q):
 d={};return ''.join(str(d.setdefault(x,len(d)))for x in q)
def verify(z,j):
 assert z['n']==33 and z['guard']==[j,18,32]
 p=z['ports'];assert p==[29,30,31,32] and z['role']==[18,31]
 Q=list(map(E,z['pages']));U=set.union(*Q);assert not Q[0]&Q[1] and len(U)==170
 assert list(map(len,Q))==([87,83]if j==0 else [86,84])
 for W,R in zip(Q,z['rotations']):m.rot(33,W,R)
 assert not (k(p)&U)
 S=z['source'];P0=list(map(E,S['pages']));assert len(set.union(*P0))==169
 assert Q==[W|({(18,32)}if h==j else set())for h,W in enumerate(P0)]
 V=set.union(*P0)
 B=m.known_donor(z['body']);assert induced(V,range(29))==B
 lift=lambda v:31 if v==18 else v
 assert {m.edge(lift(u),lift(v))for u,v in B}<=V
 assert {v for v in range(29)if all(m.edge(v,r)not in V for r in (29,30))}=={0,18}
 assert all(m.edge(31,r)not in V for r in (29,30))
 assert {(0,18),(0,31),(11,21)}<=V
 # If roots 29 and 30 agree on c and vertex 0 is not c, both rank-nine
 # donor copies must use c at their only possible remaining seats 18,31.
 # If 0 is c, their adjacent residues avoid c. The right and middle
 # blocks below avoid c throughout and hence use just eight hues.
 right=sorted({12}|set(range(19,29)));L=induced(V,right);f=(12,21)
 assert f not in L
 id0={v:i for i,v in enumerate(right)}
 m.sulanke({m.edge(id0[u],id0[v])for u,v in L|{f}})
 # The deleted right edge is monochromatic in eight. The actual
 # 11–21 edge gives different hues at 11,12, so the other missing
 # edge of each middle K9 must be monochromatic.
 for r in (18,31):
  U0={2,r}|set(range(11,18))
  assert induced(V,U0)==k(U0)-{(11,12),(2,r)}
 # In both cases 18=31. The sole added edge forbids 31=32.
 T={part(x)for x in I.product(range(4),repeat=4)}-{'0000','0011'}
 assert len(T)==13 and set(z['words'])==T
 for q,w in z['words'].items():word(U,w,33);assert part([w[v]for v in p])==q
 print('VERIFIED 33/170',list(map(len,Q)),'13 exact patterns, neither pair individually restricted')
for j,z in enumerate(json.loads((D/'certificate.json').read_text())):verify(z,j)
