import importlib.util,itertools as I,json
from pathlib import Path
D=Path(__file__).resolve().parent
P=D.parent/'2026-12-08-force-palette-by-two-actually-overlapping-donors'
spec=importlib.util.spec_from_file_location('partial_guard_replay',P/'verify.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
m.verify(P/'certificate.json')
z=json.loads((D/'certificate.json').read_text())
base=json.loads((P/'certificate.json').read_text())
def E(L):return {m.edge(*e)for e in L}
def norm(q):
 d={};return ''.join(str(d.setdefault(t,len(d)))for t in q)
def word(E0,w,n):
 assert len(w)==n and set(w)<=set(range(9))and all(w[u]!=w[v]for u,v in E0)
a,b=z['edge_exits'];R=z['root'];B=[a,b];T=z['order'];assert T==R+B==[30,31,32,33,20,24]
assert z['n']==base['n']==34 and set(B)<=set(base['shared'])and base['residues']==z['residual']==[11,29]
O=list(map(E,base['pages']));W=list(map(E,z['pages']));assert not W[0]&W[1]
assert W==[{e for e in P0 if not(e[0]in B and e[1]in R)}for P0 in O]
assert [len(P0) for P0 in W]==[90,84] and (a,b)in set.union(*W)
for U,A in zip(W,z['rotations']):m.rot(34,U,A)
J=set.union(*W)
ap=[(j,u,v)for j,u,v,r in z['aperture_rotations']]
assert len(ap)==len(set(ap))==5
assert sorted(ap)==sorted((j,u,v)for j,A in enumerate(z['available_spokes'])for u,v in A)
for j,u,v,r in z['aperture_rotations']:
 f=m.edge(u,v)
 assert f not in J and u in R and v in B
 m.rot(34,W[j]|{f},r)
C={norm(t)for t in I.product(range(6),repeat=6)if t[4]!=t[5]}
F={t for t in C if len(set(t[:4]))==1 and t[0]not in t[4:]}
assert F=={'000012'}
# In the only additional forbidden pattern, neither exit uses
# the unanimous root hue, and every other shared label is covered.
# Both rank-nine bodies would force their adjacent residuals to it.
assert len(C)==151 and set(z['all_words'])==C-F and len(z['all_words'])==150
for k,w in z['all_words'].items():
 word(J,w,34);assert norm([w[v]for v in T])==k
settings={'exit24': ([(0,20,31)],[91,84],113,['000010']),
          'exit20': ([(1,24,30)],[90,85],113,['000001']),
          'forbid_unanimity': ([(0,20,31),(1,24,30)],[91,85],86,[])}
assert set(z['variants'])==set(settings)
for name,y in z['variants'].items():
 contacts,size,L,unanimity=settings[name];assert list(map(tuple,y['new_edges']))==contacts
 A=[set(x)for x in W]
 for j,u,v in contacts:A[j].add(m.edge(u,v))
 assert not A[0]&A[1] and list(map(len,A))==size
 for P0,R0 in zip(A,y['rotations']):m.rot(34,P0,R0)
 F0={s for s in C-F if all(s[T.index(u)]!=s[T.index(v)]for j,u,v in contacts)}
 assert set(y['allowed'])==F0 and len(F0)==L
 assert sorted(t for t in F0 if len(set(t[:4]))==1)==unanimity==y['unanimity']
 for k in F0:word(set.union(*A),z['all_words'][k],34)
print('VERIFIED four native boards with exact tables 150, 113, 113, 86; physical exits 20 and 24')
