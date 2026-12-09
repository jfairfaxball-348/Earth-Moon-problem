import json
import runpy
from pathlib import Path
D=Path(__file__).resolve().parent
r=runpy.run_path(str(D.parent/"2026-12-08-build-a-clique-seven-odd-residual-ring"/"verify.py"))
x=json.loads((D/"31-148.json").read_text())
P=list(map(r["edges"],x["pages"]))
assert x["n"]==31 and list(map(len,P))==[72,76] and not (P[0]&P[1])
for E,R in zip(P,x["rotations"]):
    r["planar"](31,E,R)
F=set.union(*P)
d=x["donor"]
r["donor"](d)
E=r["edges"](d["edges_part1"])|r["edges"](d["edges_part2"])
A,B=map(set,x["masks"])
assert len(A)==len(B)==7 and len(A&B)==5
assert r["clique"](A)|r["clique"](B)<=E
assert F==E|{(u,29)for u in A}|{(u,30)for u in B}
# Each probe's list has two entries. The two lists intersect in
# precisely the hues absent from the union of the two supports.
# Agreement with a disjoint list is the only excluded state.
assert set(x["table"])=={"0,0","1,0","1,1","2,0","2,1"}
for key,w in x["table"].items():
    r["proper"](F,w,31,9)
    a=set(range(9))-{w[u] for u in A}
    b=set(range(9))-{w[u] for u in B}
    assert len(a)==len(b)==2 and w[29] in a and w[30] in b
    assert key==f"{len(a&b)},{int(w[29]==w[30])}"
print("Verified 31/148 exact nine and five exact joint two-choice states.")
