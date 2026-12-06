"""Verify the last old palette directly on every maximum contact pair."""
import gzip,itertools,json,sys
from pathlib import Path
q=json.loads(Path(sys.argv[1]).read_text())
z=json.loads(gzip.decompress(Path(sys.argv[2]).read_bytes()))
assert q['id']==579 and len(z['rows'])==590
s=next(x for x in z['rows'] if x['id']==579)
assert s['moves']==[[1,[24,32]],[1,[29,35]],[0,[33,37]]]
p=q['universal_palette'];n=z['root']['n']
E={tuple(e) for j in (1,2) for e in z['root'][f'edges_part{j}']}
assert n==38 and len(E)==193 and len(p)==n and set(p)<=set(range(9))
assert all(p[u]!=p[v] for u,v in E)
M=[sum(1<<i for i,t in enumerate(p) if t==j) for j in range(9)]
A,B=[z['support_pages'][i]['support_masks'] for i in s['pages']]
def seen(W):
    return sum(1<<j for j,U in enumerate(M) if U&W)
assert all(x|y!=511 for x,y in itertools.product(map(seen,A),map(seen,B)))
print('verified',len(A)*len(B),'contact pairs with one literal old palette')
