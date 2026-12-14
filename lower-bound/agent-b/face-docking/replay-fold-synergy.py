"""Independent labelled replay, including all proper subsets of the new comparisons."""
from collections import Counter
from itertools import product
from pathlib import Path
import json
import sys
from replay import rotations, clique8

def layer(d):
    n=d['n'];E=set(map(tuple,d['edges']))
    assert n==35 and len(E)==len(d['edges']) and all(0<=u<v<n for u,v in E)
    assert d['status']=='CONTROL'
    P=[set(map(tuple,s))for s in d['pages']]
    assert len(P)==len(d['rot'])==2 and P[0]|P[1]==E and not P[0]&P[1]
    for a,r in zip(P,d['rot']):rotations(a,r,n)
    assert not clique8(E,n)
    w=d['word9'];assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E)
    return E

def extends(E,w):
    assert len(w)==31 and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E if v<31)
    L=[set(range(9))-{w[u]for u in range(31)if (u,v)in E}for v in range(31,35)]
    T=[(u-31,v-31)for u,v in E if u>=31]
    return [w+list(z) for z in product(*L)if all(z[u]!=z[v]for u,v in T)]

def replay(d):
    source=d['base']; E=layer(d);A=layer(source);B=layer(source['base'])
    assert len(A)==185 and A==B|{(1,32)} and len(B)==184
    w,=source['cut_words'];assert len(extends(B,w))==17 and not extends(A,w)
    T=[tuple(z)for z,h in d['contacts']];r=len(T);S=d['separate_extensions']
    assert r in (2,3) and len(S)==r and set(T)==E-A and E==A|set(T)
    for z,h in d['contacts']:
        assert h in (0,1) and z in d['pages'][h]
    for i,w in enumerate(S):
        assert w[:31]==S[0][:31] and len(w)==35 and set(w)==set(range(9))
        assert all(w[u]!=w[v]for u,v in E-{T[i]}) and w[T[i][0]]==w[T[i][1]]
    W=S[0][:31];nx=1<<r;profiles=Counter()
    for w in extends(A,W):
        profiles[sum(1<<i for i,(u,v)in enumerate(T)if w[u]!=w[v])]+=1
    counts=[sum(v for mask,v in profiles.items()if mask&k==k)for k in range(nx)]
    expect=[4,1,1,0] if r==2 else [7,2,4,1,4,1,1,0]
    assert counts==expect
    if r==3:
        # Sample exclusion controls from A, with fixed previous page ownership.
        assert all(set(map(tuple,p))<=set(map(tuple,d['pages'][i]))for i,p in enumerate(source['pages']))
        for i,w in enumerate(d['comparison_words']):
            assert extends(A,w)
            if i<3:
                assert not extends(E,w) and [bool(extends(E-{z},w))for z in T]==[i==j for j in range(r)]
            else:assert extends(E,w)
        norm=lambda w:tuple(list(dict.fromkeys(w)).index(c)for c in w)
        assert norm(W) not in {norm(w)for w in d['comparison_words']}
    print(f"35/{len(E)}",list(map(len,d['pages'])),"same-word subset counts",counts,"nine-word verified")
if __name__=='__main__':
    for f in sys.argv[1:]:replay(json.loads(Path(f).read_text()))
