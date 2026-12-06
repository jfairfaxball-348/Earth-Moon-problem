"""Check every pair of chord insertions for each double-deletion orbit."""
import gzip,itertools as it,json
from pathlib import Path
n=28
U=list(it.combinations(range(n),2))
E={e for e in U if e[0]//4==e[1]//4 or (e[0]//4-e[1]//4)%7 in (1,6)}
A=sorted(set(U)-E);B=list(it.combinations(range(len(A)),2))
M=[0]*len(A)
for i,(a,b) in enumerate(B):M[a]|=1<<i;M[b]|=1<<i
def sig(e,f):
    def key(x):return x//4,x%4 if x in e else -1
    return tuple(sorted(map(key,f)))
keys={(e,sig(e,f)) for e in ((0,1),(0,4)) for f in E-{e}}
P=Path(__file__).resolve().parent
L=json.loads(gzip.decompress((P/'palettes.json.gz').read_bytes()))
assert len(L)==40
for d in L:
    e,f=map(tuple,d['deleted'])
    keys.remove((e,sig(e,f)))
    H=E-{e,f}
    remaining=(1<<len(B))-1
    assert len(d['palettes'])>=1
    for p in d['palettes']:
        assert len(p)==n and all(0<=v<9 for v in p) and all(p[u]!=p[v] for u,v in H)
        killed=0
        for j,(u,v) in enumerate(A):
            if p[u]==p[v]:killed|=M[j]
        remaining&=killed
    assert not remaining
assert not keys
print('all',len(L),'deletion cases and',len(B),'insertion pairs per case covered')
