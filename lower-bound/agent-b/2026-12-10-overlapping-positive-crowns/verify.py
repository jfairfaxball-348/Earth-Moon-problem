"""Replay chord-free complement cycles, all nine-colour modes and physical pockets."""
import json
from itertools import combinations
from pathlib import Path
from rotation import e, rotation

def faces(R):
    darts={(u,v) for u,row in enumerate(R) for v in row}
    while darts:
        start=u,v=min(darts)
        face=[]
        while (u,v) in darts:
            darts.remove((u,v))
            face.append(u)
            u,v=v,R[v][(R[v].index(u)+1)%len(R[v])]
        assert (u,v)==start
        yield face

D=json.loads(Path(__file__).with_name('certificate.json').read_bytes())
expects=[
    (11,[6],[25,24],8,11),
    (11,[7],[24,24],8,21),
    (11,[5,5],[26,19],7,110),
    (12,[5,7],[28,26],7,252),
    (12,[6,6],[30,24],6,257)
]
for Z,(n,blocks,sizes,chi,states) in zip(D,expects,strict=True):
    assert (Z['n'],Z['blocks'])==(n,blocks)
    P=set()
    i=0
    for k in blocks:
        assert k>=4 and i+k<=n
        P.update(e(i+j,i+(j+1)%k) for j in range(k))
        i+=k
    assert Z['ports']==list(map(list,sorted(P)))
    A=[]
    for edges,R,H in zip(Z['pages'],Z['rot'],Z['doorways'],strict=True):
        F=set(map(tuple,edges))
        assert len(F)==len(edges) and len(R)==n
        rotation(R,F)
        assert H==[[face,I] for face in faces(R)
                   if (I:=[i for i,p in enumerate(sorted(P)) if set(p)<=set(face)])]
        A.append(F)
    assert len(A)==2 and list(map(len,A))==sizes and not A[0]&A[1]
    E=A[0]|A[1]
    assert E==set(combinations(range(n),2))-P
    # Complement triangle-free: every colour class has size at most two.
    # The non-singleton classes form a matching in P, and vice versa.
    assert all(not {e(u,v),e(u,w),e(v,w)}<=P for u,v,w in combinations(range(n),3))
    masks=set()
    for m in range(1<<len(P)):
        endpoints=[v for i,p in enumerate(sorted(P)) if m>>i&1 for v in p]
        if len(set(endpoints))==len(endpoints) and len(endpoints)>=2*(n-9):
            masks.add(m)
    assert len(masks)==states and set(map(int,Z['words']))==masks
    assert n-max(m.bit_count() for m in masks)==chi
    assert n-sum(k//2 for k in blocks)==chi
    for m,w in Z['words'].items():
        assert len(w)==n and all(type(c) is int and 0<=c<9 for c in w)
        assert all(w[u]!=w[v] for u,v in E)
        assert int(m)==sum((w[u]==w[v])<<i for i,(u,v) in enumerate(sorted(P)))
    print(n,sum(sizes),blocks,'chi',chi,'exact nine modes',states,
          'doorways per sheet',list(map(len,Z['doorways'])))
