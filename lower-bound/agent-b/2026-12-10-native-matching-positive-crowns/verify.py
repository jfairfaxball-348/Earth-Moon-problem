"""Check the three native positive crowns and their ordinary colour thresholds."""
import json
from pathlib import Path
from itertools import combinations
from rotation import rotation
D=json.loads(Path(__file__).with_name('certificate.json').read_bytes())
for Z,expect in zip(D,[(11,5,50,[25,25],26),(11,4,51,[25,26],11),(12,6,60,[30,30],42)],strict=True):
    n,m,edges,lens,states=expect
    assert (Z['n'],Z['m'])==(n,m)
    assert Z['ports']==[[2*i,2*i+1]for i in range(m)]
    A=[]
    for U,R in zip(Z['pages'],Z['rot'],strict=True):
        E=set(map(tuple,U))
        assert len(E)==len(U) and len(R)==n
        rotation(R,E);A.append(E)
    assert len(A)==2 and not A[0]&A[1] and list(map(len,A))==lens
    E=A[0]|A[1]
    assert len(E)==edges and E==set(combinations(range(n),2))-set(map(tuple,Z['ports']))
    # A proper-colour class is either a singleton or a designated gap pair.
    # Thus the number of used colours is exactly n minus the count of agreements.
    masks={m0 for m0 in range(1<<m)if m0.bit_count()>=n-9}
    assert len(masks)==states and set(map(int,Z['words']))==masks
    for j,w in Z['words'].items():
        assert len(w)==n and all(0<=c<9 for c in w)
        assert all(w[u]!=w[v]for u,v in E)
        assert int(j)==sum((w[u]==w[v])<<i for i,(u,v)in enumerate(Z['ports']))
    assert len(set(Z['words'][str((1<<m)-1)]))==n-m
    print('native',n,edges,'chi',n-m,'minimum agreements at nine',n-9,'exact states',states)
