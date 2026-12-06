"""Reconstruct the two unresolved saturated 15-vertex tiles."""
import itertools as it
from pathlib import Path
import json

def build(split):
    assert split in (1,2)
    H=set(it.combinations(range(6),2))-{(0,1)}
    H|=set(it.combinations(range(6,11),2))
    H|={(0,u) if u<6+split else (1,u) for u in range(6,11)}
    assert len(H)==29
    assert all(any(e in H for e in it.combinations(S,2)) for S in it.combinations(range(11),3))
    for S in ((0,2,3,4,5),(6,7,8,9,10)):
        assert all(e in H for e in it.combinations(S,2))
    A=set(range(11,15))
    Q=H|{(u,v) for u in range(11) for v in A}|(set(it.combinations(sorted(A),2))-{(13,14)})
    assert len(Q)==78
    assert not any(all(e in Q for e in it.combinations(S,2)) for S in it.combinations(range(15),9))
    return Q

if __name__=='__main__':
    out=[dict(n=15,split=d,edges=sorted(build(d))) for d in (1,2)]
    print(json.dumps(out,separators=(',',':')))
