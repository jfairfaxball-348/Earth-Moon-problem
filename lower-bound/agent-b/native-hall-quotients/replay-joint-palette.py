"""Check the joint palette without a SAT dependency; pass A #1407 projection.json, then the product packet."""
from itertools import combinations
from pathlib import Path
import json,sys

d,p=(json.loads(Path(f).read_text())for f in sys.argv[1:])
n=d["n"];E=set(map(tuple,d["edges"]))
assert n==45 and len(E)==236
H=p["H"];J=p["J"]
assert H==list(range(22,30)) and J==d["anchors"]==[11,21,22,25,26,32,33,34]
assert set(H)&set(J)=={22,25,26}
def e(a,b):
    return tuple(sorted((a,b)))
def pats(A,w=()):
    if len(w)==len(A):
        yield w;return
    for c in range(2+max(w,default=-1)):
        if all(c!=k or e(A[i],A[len(w)])not in E for i,k in enumerate(w)):
            yield from pats(A,(*w,c))
def norm(w):
    rep={}
    return tuple(rep.setdefault(c,len(rep)) for c in w)
for a,b,R,W in [(11,21,H,p["W"]),(23,27,J,p["P"])]:
    assert e(a,b)in E and {a,b}.isdisjoint(R)
    assert all(e(x,y)in E for x in [a,b] for y in R)
    assert set(map(tuple,W))=={v for v in pats(R) if len(set(v))<8}
assert len(p["W"])==10 and len(p["P"])==31
assert len(p["words"])==10
for h,row in zip(p["W"],p["words"]):
    assert len(row)==31
    for j,w in zip(p["P"],row):
        assert len(w)==n and set(w)==set(range(9)) and all(w[a]!=w[b]for a,b in E)
        assert norm(w[v]for v in H)==tuple(h) and norm(w[v]for v in J)==tuple(j)
print("Both exact palette projections are independent: all 10 x 31 pairs have certified full lifts.")
