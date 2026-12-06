"""Verify all singleton and nonedge-equalizing left terminal palettes."""
import gzip,itertools,json,sys
from pathlib import Path
a=json.loads(Path(sys.argv[1]).read_text());R=a['root'];n=R['n'];u,v=R['ports'];L=R['old_labels']
z=json.loads(gzip.decompress(Path(sys.argv[2]).read_bytes()))['root']
I={x:i for i,x in enumerate(L)}
E={tuple(e) for e in R['edges']}
assert n==19 and len(L)==len(I)==19 and (L[u],L[v])==(7,8)
assert E=={(I[x],I[y]) for i in (1,2) for x,y in z[f'edges_part{i}'] if x in I and y in I}
assert len(E)==95 and (u,v) not in E
def check(c):
    assert len(c)==n and set(c)<=set(range(9)) and c[u]!=c[v]
    assert all(c[x]!=c[y] for x,y in E)
assert len(a['singletons'])==19
for i,c in enumerate(a['singletons']):
    check(c);assert c.count(c[i])==1
known=set()
for t in a['equalizations']:
    x,y=t['pair'];p=t['palette'];check(p);assert p[x]==p[y] and (x,y) not in known
    known.add((x,y))
assert known==set(itertools.combinations(range(n),2))-E-{(u,v)}
# An eight-set must include a witnessed mergeable nonedge. This is the
# required repeat-colour property when a leaf has eight contacts.
assert all(any(p in known for p in itertools.combinations(A,2)) for A in itertools.combinations(range(n),8))
print(len(a['singletons']),'singleton palettes;',len(known),'equalizable nonedges; all eight-sets have a repeated-colour palette')
