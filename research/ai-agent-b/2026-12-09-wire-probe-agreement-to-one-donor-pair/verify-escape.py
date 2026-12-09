import json
import runpy
from pathlib import Path

D=Path(__file__).resolve().parent
a=runpy.run_path(str(D/"verify.py"))
r=a["r"]; Q=a["Q"]
x=json.loads((D/"30-143.json").read_text())
P=list(map(r["edges"],x["pages"]))
assert x["n"]==30 and list(map(len,P))==[70,73] and not P[0]&P[1]
f=lambda v:min(v,29)
T=[{r["edge"](f(u),f(v))for u,v in q}for q in Q]
T[1]-=T[0]
K={11,19,21,24,25,26,27,28,29}
assert r["clique"](K)<=set.union(*T)
# The full fold is impossible: it contains a literal K9.
assert P==[p-{(25,29)} for p in T]
for A,B in zip(P,x["rotations"]):
    r["planar"](30,A,B)
E=set.union(*P)
S=set.union(*map(set,a["x"]["masks"]))
assert len(S)==9 and r["clique"](S)-E=={(22,28)}
assert {u for u,v in E if v==29}==S-{25}
# If 22 and 28 differ, all nine support hues are distinct.
# The folded probe sees eight of them, so it must choose 25's hue.
assert x["escape"]==25 and set(x["words"])=={"1","2","3"}
for k,w in x["words"].items():
    r["proper"](E,w,30,9)
    assert int(k)==int(w[22]==w[28])+2*int(w[25]==w[29])
assert {e for e in E if max(e)<29}=={e for e in a["E"] if max(e)<29}
print("Verified 30/143, exact nine, three exact nonzero two-comparison masks.")
