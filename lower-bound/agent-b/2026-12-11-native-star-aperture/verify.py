"""Replay the literal high-contact charts and an independent exact rank proof."""
import itertools as I,json
from pathlib import Path
from rotation_replay import verify_pages,edge
D=Path(__file__).parent
def K(U):return set(I.combinations(sorted(U),2))
def sulanke(E):
 F=K(range(11))-E
 U={v for f in F for v in f}
 assert len(U)==len(F)==5 and all(sum(u in f for f in F)==2 for u in U)
 # A simple 2-regular graph on five sites is C5, whose complement is C5.
 # Its complement on all eleven sites is thus K6 join C5, with rank nine.
b=json.loads((D/'donor.json').read_text());P=[set(map(tuple,Q))for Q in b['base_pages']];F=set.union(*P);sulanke(F);V=set(range(11))
for s in b['steps']:
 f=tuple(s['old_edge']);g=tuple(s['local_gap']);R=set.union(*(set(map(tuple,Q))for Q in s['local_pages']))
 if s['local_order']==9:assert R|{g}==K(range(9))
 else:assert s['local_order']==11;sulanke(R|{g})
 assert f in F and g not in R
 M=dict(s['new_map']);W=set(M.values());u,=V&W;assert len(W)==len(M)==s['local_order']
 w,=set(f)-{u};x,={M[v]for v in g}-{u};assert u in f and edge(w,x)==tuple(s['bridge'])
 F=(F-{f})|{edge(M[a],M[b])for a,b in R}|{edge(w,x)};V|=W
 # Below nine the two removed edges would each have equal-coloured
 # endpoints, which the new actual w-x edge forbids.
assert len(V)==29 and len(F)==134
assert F==set(map(tuple,b['edges_part1']+b['edges_part2']))
seen=set()
for z in json.loads((D/'stars.json').read_text()):
 P=verify_pages(z);E=set.union(*P);assert z['n']==30
 assert {f for f in E if 29 not in f}==F
 U={a for a,v in E if v==29}
 assert len(U)==17 and U==set(z['contact_labels'])
 c=z['word'];assert len(c)==30 and set(c)==set(range(9)) and all(c[a]!=c[b]for a,b in E)
 seen.add(frozenset(U))
 print('native 30/151 exact nine,',list(map(len,P)),'actual star contacts',sorted(U))
assert len(seen)==2
