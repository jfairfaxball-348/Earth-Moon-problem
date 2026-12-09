import itertools as I
import json
import runpy
from pathlib import Path

D=Path(__file__).resolve().parent
r=runpy.run_path(str(D.parent/"2026-12-08-build-a-clique-seven-odd-residual-ring"/"verify.py"))
edge,es,clique=r["edge"],r["edges"],r["clique"]
x=json.loads((D/"18-90.json").read_text())
a=x["raw"]
P=list(map(es,x["pages"]))
assert x["n"]==18 and list(map(len,P))==[45,45] and not P[0]&P[1]
for f,t in zip(P,x["rotations"]):
    r["planar"](18,f,t)
F=set.union(*P)
U,V=map(set,a["panels"])
C=U|V
c=a["centre"]
u,v=a["bridge"]
assert len(U)==len(V)==9 and C==set(range(12))
assert c in U&V and u in U-V and v in V-U
B=(clique(U)-{edge(c,u)})|(clique(V)-{edge(c,v)})|{edge(u,v)}
# With eight hues both K9-e panels force the centre to match its
# missing neighbour. Their real bridge makes that impossible.
L=set(x["low"]); h=x["heavy"]; S=set(x["split"])
assert S=={7,9,11} and L=={12,14,15,16,17} and h==13
assert F==B|clique(L)|{edge(i,j) for i in L for j in S}|{edge(h,j) for j in C-S}
r["proper"](F,x["word"],18,9)
# If a low vertex and the heavy vertex shared a hue, that hue
# would have no seat anywhere in the rank-nine body.
# All five lows are physically pairwise adjacent, so these six are distinct.

K=[0,3,4,5,6,7,8,9]
assert clique(K)<=B
w=dict(zip(K,range(8)))
todo=sorted(C-set(K))
cases=set()
def visit(i):
    if i==len(todo):
        A={w[u] for u in S}; N={w[u] for u in C-S}
        cases.add((len(A),len(A-N)))
        return
    u=todo[i]
    for col in set(range(9))-{w[v] for v in w if edge(u,v) in B}:
        w[u]=col
        visit(i+1)
        del w[u]
visit(0)
assert cases=={(2,2),(3,1),(3,2)}
print("Verified 18/90, exact nine, six forced distinct sites, heavy palette capacity at most two.")
