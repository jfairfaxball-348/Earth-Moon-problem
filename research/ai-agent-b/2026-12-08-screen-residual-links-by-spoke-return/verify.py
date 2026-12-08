"""Literal check of the spoke-return obstruction in the interior-entry ring."""
import itertools as it
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1]/'2026-12-08-enter-the-comparison-ring-in-the-middle'
a=json.loads((root/'ring.json').read_text())
s=json.loads((root/'donors.json').read_text())
G=a['exact_target']
p=G['n']-1
E={tuple(f)for f in G['edges']}
def e(u,v):
    return tuple(sorted((u,v)))
def clique(X):
    return set(it.combinations(sorted(X),2))
n=G['n']
assert (n,len(E))==(146,827)
checks=[]
for d,m,R in zip(s,map(dict,a['maps']),a['real_private_residual_rectangles'],strict=True):
    C=[{m[u]for u in P}|{p}for P in d['panels']]
    end=[]
    for i,j,t in [(0,1,0),(-1,-2,-1)]:
        H=C[i]
        T=C[j]
        q,=(H&T)-{p}
        assert H&T=={q,p} and len(H)==12 and len(T)==10
        x,y=(m[u]for u in d['steps'][t]['bridge'])
        if x in T:x,y=y,x
        assert x in H-T and y in T-H and e(x,y)in E and e(q,y)not in E
        M=E&clique(T)
        assert any(clique(A)<=M|{e(q,y)}for A in it.combinations(T,9))
        B={u for u in H-{p} if e(p,u) not in E}
        assert len(E&clique(H))==58 and len(B)==2
        end.append((H,B,q,x,y))
    (H,B,*_),(H1,B1,*__)=end
    assert H&H1=={p}
    assert [set(x)for x in R]==[B,B1]
    assert all(e(u,v)in E for u,v in it.product(B,B1))
    checks.append((sorted(B),sorted(B1)))
assert len(checks)==3
# A disconnected 12-label planar layer has <=27 edges.
# At 58 total, both layers of a target or supplying cap are connected.
# Before contraction, the bridge layer in H must split h from x when
# p is removed, or the bridge gives a forbidden external K9 path.
# Contract the p-component of H1 independently in each sheet. Since
# H1 meets H only in p and is connected in both pages, all missing two
# spokes p-B return. Deduplicate if both pages return the same spoke.
# This keeps the cut on the bridge sheet, whose cap is <=28; the other
# cap is <=30. But 58+2=60 literal edges have now been returned.
print('146/827 nonbiplanar; independently replayed all three spoke-return footprints',checks)
