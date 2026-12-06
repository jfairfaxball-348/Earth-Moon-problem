"""One donor supplies two implied differences at once; check the resulting OR4."""
import itertools,json,runpy
from pathlib import Path
p=Path(__file__).resolve().parent
d=runpy.run_path(str(p.parent/'2026-12-06-unconditional-virtual-distinction'/'check.py'))
q=json.loads((p/'control.json').read_text())
P=d['pages'];check=d['planar'];assert q['n']==21;check(q)
v=q['virtual_triangle'];assert v['n']==14;check(v);d['check'](v['source'])
E=set.union(*P(v));Z=set(range(11));a=v['center'];b,c=v['leaves'];e=d['e'];H=(a,b,c)
assert e(b,c) in P(v)[v['literal_edge_page']] and e(a,b)not in E and e(a,c)not in E
for y in (b,c):
 assert all(e(a,u)in E or e(y,u)in E for u in Z)
d['L']['colour_ok'](14,P(v),v['colouring9'])
# The source donor needs all nine colours. Sharing a hue with the
# centre is impossible for either leaf; the leaf edge separates them.
w=q['source_core'];check(w);U=list(map(tuple,w['ports']))
assert U==[(0,1),(2,3),(4,5),(6,7),(8,9),(0,9)]
assert set.union(*P(w))==set(itertools.combinations(range(10),2))-set(U)
J={int(u):x for u,x in q['map'].items()};assert len(set(J.values()))==14 and {J[a],J[b],J[c]}=={0,8,9} and J[a]==9
assert set(J.values())&set(range(10))=={0,8,9}
R=[X|{e(J[u],J[w])for u,w in P(v)[j^q['page_flip']]}for j,X in enumerate(P(w))]
assert R==P(q)and len(R[0]|R[1])==105
assert list(map(tuple,q['ports']))==U[:4]
F=set()
for b,c in q['phase_projection']:
 d['L']['colour_ok'](q['n'],R,c);assert tuple(b)==tuple(int(c[u]==c[v])for u,v in U[:4]);F.add(tuple(b))
assert F==set(itertools.product((0,1),repeat=4))-{(0,0,0,0)}
print('14-vertex virtual triangle; 21-vertex, 105-edge positive OR4 with 15 proper nine-colourings')
