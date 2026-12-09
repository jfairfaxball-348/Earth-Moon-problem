import itertools as I
import json
import runpy
from pathlib import Path

D=Path(__file__).resolve().parent
q=runpy.run_path(str(D.parent/"2026-12-09-share-five-reservation-anchors"/"verify.py"))
r=q["r"]
P=q["P"]
x=json.loads((D/"31-149.json").read_text())
Q=list(map(r["edges"],x["pages"]))
assert x["n"]==31 and not Q[0]&Q[1] and list(map(len,Q))==[73,76]
assert Q==[P[0]|{(11,24)},P[1]] and (11,24) not in P[0]|P[1]
for a,b in zip(Q,x["rotations"]):
    r["planar"](31,a,b)
E=set.union(*Q)
A,B=map(set,x["masks"])
assert x["masks"]==q["x"]["masks"]
assert A-B=={22,24} and B-A=={11,28}
assert {r["edge"](u,w) for u,w in I.product(A-B,B-A)}-E=={(22,28)}
# Each support is a seven-clique, and the five shared sites use
# colours unavailable at any of the four private support sites.
# Hence only 22 and 28 can agree across those two pairs.
# The two probes can agree only if the support union uses <=8 colours.
# With 22=28 it uses exactly eight; agreement remains optional.
assert set(x["table"])=={"0,0","1,0","1,1"}
for key,w in x["table"].items():
    r["proper"](E,w,31,9)
    unused=set(range(9))-{w[u] for u in A|B}
    assert key==f"{len(unused)},{int(w[29]==w[30])}"
    assert len(unused)==int(w[22]==w[28])
print("Verified 31/149, exact nine, probe agreement forces donor pair 22=28.")
