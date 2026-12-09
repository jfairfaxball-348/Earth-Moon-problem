"""Replay the shared donor, both rotations, and the exact joint signal."""
from pathlib import Path
import json
import runpy
import itertools as I
D=Path(__file__).resolve().parent
parent=D.parent/'2026-12-09-route-a-shared-fork-through-a-rank-nine-donor'
v=runpy.run_path(str(parent/'verify.py'))
b=json.loads((parent/'26-120.json').read_text())
x=json.loads((D/'33-164.json').read_text())
edge=v['edge']
DB=v['donor19'](b)
E=v['geometry'](x)
assert x['n']==33 and len(E)==164
assert list(map(len,x['pages']))==[82,82]
F=v['geometry'](b)
h={int(j):r for j,r in b['map'].items()}
M=[edge(h[a],h[c]) for a,c in b['pairs']]
f,g=[{int(k):v for k,v in m.items()}for m in x['masks']]
assert set(f)==set(g)=={0,12,13,*range(19,26)}
assert set(f.values())&set(g.values())=={0,12,13}
assert set(f.values())|set(g.values())=={0,12,13,*range(19,33)}
def transform(S,m):
    return {edge(m[a],m[b])for a,b in S}
A,B=[transform(F-DB,m)for m in (f,g)]
L=[set([0,12,13])|set(m.values())for m in (f,g)]
for S in (A,B):
    assert len(S)==35
U=[list(map(tuple,x[k]))for k in ('first','second')]
assert U==[[edge(m[a],m[b])for a,b in M]for m in (f,g)]
a,b0=x['amask'],x['bmask']
cross=tuple(x['contact'])
assert cross not in A|B|DB
assert E==DB|A|B|{cross}|{u for j,u in enumerate(U[0])if a>>j&1}|{u for j,u in enumerate(U[1])if b0>>j&1}
# Returned edges were selected after a real two-layer overlay, not by
# abstractly imposing inequations on the comparison bits.
Z=[set(map(tuple,q))for q in b['donor_pages']]
Y=v['pages'](b)
P=[Z[j]|transform(Y[j]-DB,f)|transform(Y[j^x['flip']]-DB,g)for j in range(2)]
j,h0=x['edit']
P[j].add(cross)
if h0 is not None:
    h0=tuple(h0)
    P[j].remove(h0)
    P[1-j].add(h0)
ret=[0,0]
for side,index,j,h0 in x['path']:
    ed=U[side][index]
    assert ed not in set.union(*P)
    ret[side]|=1<<index
    P[j].add(ed)
    if h0 is not None:
        h0=tuple(h0)
        P[j].remove(h0)
        P[1-j].add(h0)
assert ret==[a,b0] and P==v['pages'](x)
# Upper bounds: enumerate normalized proper words on just the small
# parent shell (separate from the donor), then apply the real guards.
shell=(F-DB)|{e for e in DB if set(e)<={0,12,13}}
base=v['all_patterns'](sorted({*h.values()}),shell,M)
assert len(base)==21
i,j=x['indices']
C,D0=U[0][i],U[1][j]
anchor,=set(C)&set(D0)
assert anchor==0 and cross==tuple(sorted((set(C)|set(D0))-{anchor}))
pre={(l,r) for l,r in I.product(base,repeat=2)if not(l&a or r&b0)}
expected={(l,r)for l,r in pre if not(l>>i&1 and r>>j&1)}
assert len(pre)==16 and pre-expected=={(4,4)}
assert expected=={tuple(map(int,s.split(',')))for s in x['words']}
for s,w in x['words'].items():
    v['proper'](E,w,33,9)
    assert tuple(sum((w[u]==w[v])<<j for j,(u,v)in enumerate(L))for L in U)==tuple(map(int,s.split(',')))
print('33/164; planar 82+82; exact nine; 15 exact joint modes, only 4,4 excluded among 16 local products')
