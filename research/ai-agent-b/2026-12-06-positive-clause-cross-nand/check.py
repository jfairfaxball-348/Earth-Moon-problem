"""Replay a real endpoint fold and a cross-edge over an expanded positive clause."""
import json,runpy
from pathlib import Path
p=Path(__file__).resolve().parent
d=p.parent/'2026-12-06-arbitrary-signed-clause-expansion';g=runpy.run_path(str(d/'check.py'))
root=g['root'](json.loads((d/'inputs.json').read_text())['donor_root'])
z=json.loads((p/'control.json').read_text());tile=g['root'](z['template']);i0=tile['seam'];base=[W.copy()for W in root['P']];X=[];fresh=set()
assert root['bad']==1 and tile['bad']==0 and len(root['U'])==4 and len(tile['U'])==5
for (u,v),(M0,sw) in zip(root['U'],z['source_attachments'],strict=True):
 M={int(a):b for a,b in M0.items()};s,t=tile['U'][i0]
 assert sw in (0,1)and len(M)==tile['n']and len(set(M.values()))==len(M)
 assert {M[s],M[t]}=={u,v}and set(M.values())&set(range(root['n']))=={u,v}
 H=set(M.values())-set(range(root['n']));assert not fresh&H;fresh|=H
 base=[W|{g['edge'](M[a],M[b])for a,b in tile['P'][j^sw]}for j,W in enumerate(base)]
 X.extend(g['edge'](M[a],M[b])for j,(a,b)in enumerate(tile['U'])if j!=i0)
S=[set(map(tuple,W))for W in z['source_pages']];assert S[0]|S[1]==base[0]|base[1] and X==list(map(tuple,z['source_ports']))
g['plane'](46,S)
D=z['map'];u,v=z['folded'];C={}
for a,b in enumerate(D):C.setdefault(b,[]).append(a)
assert len(D)==46 and set(D)==set(range(45)) and [set(U)for U in C.values()if len(U)>1]==[{u,v}]
P=[{g['edge'](D[a],D[b])for a,b in W}for W in S];P[1]-=P[0]
a,b=z['opposed_flags'];assert {u,v}&set(X[a]) and {u,v}&set(X[b])
X=[g['edge'](D[u],D[v])for u,v in X];common=set(X[a])&set(X[b]);assert len(common)==1
cross=tuple(z['new_edge']);assert cross==tuple(sorted((set(X[a])|set(X[b]))-common))and cross not in P[0]|P[1]
P[z['new_page']].add(cross);assert P==[set(map(tuple,z[f'edges_part{i}']))for i in (1,2)]
g['plane'](45,P)
assert list(map(tuple,z['ports']))==X
seen=set()
for w,c in z['checked']:
 g['colour_ok'](45,P,c);assert tuple(w)==tuple(int(c[u]==c[v])for u,v in X)
 seen.add(tuple(w))
assert len(seen)==38 and all(any(w)and not(w[a]and w[b])for w in seen)
assert {tuple(int(j==i)for j in range(16))for i in range(16)}<=seen
print('45 vertices,',len(P[0]|P[1]),'edges; OR on sixteen flags plus a cross NAND. 38 whole colourings checked.')
