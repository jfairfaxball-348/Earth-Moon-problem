"""Check two routed split-universal gadgets and the positive clause derived from one."""
import itertools,json,runpy
from pathlib import Path
p=Path(__file__).resolve().parent
L=runpy.run_path(str(p.parent/'2026-12-06-arbitrary-signed-clause-expansion'/'check.py'))
def get(f):return json.loads((p/f).read_text())
def pages(z):return [set(map(tuple,z[f'edges_part{j}']))for j in (1,2)]
def e(u,v):return tuple(sorted((u,v)))
def planar(z):L['plane'](z['n'],pages(z))
def check(z):
 n=z['n'];P=pages(z);E=P[0]|P[1];q=z['source_donor'];U=pages(q);F=U[0]|U[1]
 planar(z);planar(q)
 A={u for u in range(11)if sum(u in e for e in F)==10};B=set(range(11))-A
 assert n==13 and q['n']==11 and len(A)==6 and len(B)==5 and F<=E and len(E)==61
 assert set(itertools.combinations(sorted(A),2))|{e(u,v)for u,v in itertools.product(A,B)}<=F
 assert all(sum(u in e for e in F if set(e)<=B)==2 for u in B)
 assert set(E-F)<={e(u,v)for u,v in itertools.product(range(11),(11,12))}
 assert {u for u,v in E-F}==set(range(11))
 assert [11,12]==z['ports'][0] and (11,12)not in E
 L['colour_ok'](n,P,z['colouring9']);assert z['colouring9'][11]!=z['colouring9'][12]
 if 'isolated' in z:
  u,j=z['isolated'];assert all(u not in e for e in P[j])
 # The K6 exhausts six distinct colours; the 5-cycle joined to it
 # needs three more. Equal clones would collectively see all nine.
 print('Physical virtual distinction:',n,len(E),'edges; clone relation certified.')
for f in ('double-clone.json','one-sided.json'):check(get(f))
b=get('binary-positive.json');planar(b);r=b['donor'];check(r)
s=L['root'](b['shell']);J={int(u):v for u,v in b['wing_map'].items()};i=s['seam'];u,v=s['U'][i]
assert set(J.values())&set(range(13))=={11,12}=={J[u],J[v]}and len(set(J.values()))==10
P=[Q|{e(J[u],J[v])for u,v in S}for Q,S in zip(pages(r),s['P'],strict=True)]
assert P==pages(b)
V=[e(J[a],J[b])for j,(a,b)in enumerate(s['U'])if j!=i];assert V==list(map(tuple,b['ports']))
rows=set()
for x,c in b['phase_projection']:
 L['colour_ok'](b['n'],P,c);assert tuple(x)==tuple(int(c[u]==c[v])for u,v in V);rows.add(tuple(x))
assert rows=={(0,1),(1,0),(1,1)}
print('21-vertex, 103-edge positive binary clause after the virtual edge.')
