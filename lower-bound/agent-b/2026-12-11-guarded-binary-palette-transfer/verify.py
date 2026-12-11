"""Standard-library replay of three native guarded binary-palette diagrams."""
from itertools import combinations, product
from pathlib import Path
import json
from rotation_replay import verify_pages

D=json.loads(Path(__file__).with_name('drawings.json').read_text())
assert set(D)=={'one-6','adjacent-same-5-5','adjacent-different-5-6'}
for name,row in D.items():
    P=verify_pages(row)
    G=P[0]|P[1]; B=row['bank']; x,y=row['pair']; Z=row['probes']; M=row['missed']
    assert B==list(range(7)) and [x,y]==[7,8] and Z==list(range(9,row['n']))
    want=set(combinations(B,2))|{(b,r) for b,r in product(B,(x,y))}
    want|={(r,z) for r,z in product((x,y),Z)}
    want|={(b,z) for z,holes in zip(Z,M) for b in B if b not in holes}
    want|=set(combinations(Z,2))
    assert want==G
    def patterns(a,b):
        extra=set(range(7,9))-{a,b}
        ret=[]
        for w in product(*(sorted(set(L)|extra) for L in M)):
            if len(set(w))!=len(w):continue
            c=B+[a,b]+list(w)
            assert all(c[u]!=c[v] for u,v in G)
            ret.append(w)
        return ret
    if name=='one-6':
        assert len(G)==43 and len(M[0])==1
        assert patterns(7,8)==[tuple(M[0])]
        assert set(patterns(7,7))=={tuple(M[0]),(8,)}
    elif name=='adjacent-same-5-5':
        assert len(G)==50 and M[0]==M[1] and len(M[0])==2
        assert {frozenset(w) for w in patterns(7,8)}=={frozenset(M[0])}
        assert len(patterns(7,8))==2 and len(patterns(7,7))==6
    else:
        assert len(G)==51 and M==[[0],[0,5]]
        assert patterns(7,8)==[(0,5)]
        assert set(patterns(7,7))=={(0,5),(0,8),(8,0),(8,5)}
    assert any(all(c<8 for c in w) for w in patterns(7,7))
    print(name,row['n'],len(G),[len(Q)for Q in P],patterns(7,8),patterns(7,7))
