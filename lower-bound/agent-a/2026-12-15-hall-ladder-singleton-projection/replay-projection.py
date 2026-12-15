"""Arguments in order: A #1427 packet, B #1428 packet, then A #1425
cross-factor-pair, cross-factor-triangle, cross-factor-tetrahedron."""
from pathlib import Path
from functools import lru_cache
import json,sys
def read(f):return json.loads(Path(f).read_text())
M=read(Path(__file__).with_name('singleton-matrix.json'))
assert len(sys.argv)==len(M)+1==6
old_edges={}
for (label,N,expected,W),path in zip(M,sys.argv[1:]):
    g=read(path); E=set(map(tuple,g['edges'])); n=g['n']
    E0={e for e in E if e[1]<N}
    assert len(W)==N and all(0<=u<v<n for u,v in E)
    assert (n,len(E),N)=={
        'critical-coupled':(39,211,37),'b1428':(40,219,37),
        'cross-factor-pair':(43,217,41),'cross-factor-triangle':(44,227,41),
        'cross-factor-tetrahedron':(45,236,41)
    }[label]
    assert E0==old_edges.setdefault(N,E0)
    for v,s in enumerate(W):
        w=list(map(int,s))
        assert len(w)==n and set(w)==set(range(9))
        assert [u for u,c in enumerate(w)if c==8]==[v]
        assert all(w[u]!=w[v]for u,v in E)
    A=[0]*N
    for u,v in E0:A[u]|=1<<v;A[v]|=1<<u
    @lru_cache(None)
    def ind(S):
        if not S:return 1
        x=S&-S;v=x.bit_length()-1;T=S^x
        return ind(T)+ind(T&~A[v])
    count=ind((1<<N)-1)-1
    assert count==expected=={37:20234,41:59075}[N]
    print(label,n,len(E),N,'singleton templates; exact class count',count)
