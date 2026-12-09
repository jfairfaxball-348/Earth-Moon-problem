import json
import runpy
from pathlib import Path

D = Path(__file__).resolve().parent
p = runpy.run_path(str(D.parent / "2026-12-08-build-a-clique-seven-odd-residual-ring" / "verify.py"))
x = json.loads((D / "66-343.json").read_text())
n = x["n"]
P = [p["edges"](q) for q in x["pages"]]
E = P[0] | P[1]
assert n == 66 and list(map(len, P)) == [173, 170] and not (P[0] & P[1])
for q, r in zip(P, x["rotations"]):
    p["planar"](n, q, r)
p["donor"](x["donor"])
b = x["Bmap"]
assert len(b) == len(set(b)) == 29
for j in (0, 1):
    assert {p["edge"](b[u], b[v]) for u, v in x["donor"]["edges_part" + str(1+j)]} <= E
a = x["Amap"]
assert len(a) == 41 and len(set(a)) == 40
assert len(set(a) & set(b)) == 3
u, v = x["adapter"]["ports"][1]
assert a[u] == a[v]
assert sum(a[u] == a[v] for u in range(41) for v in range(u+1,41)) == 1
for q in x["adapter"]["pages"]:
    assert {p["edge"](a[u], a[v]) for u, v in q} <= E
s = [x["adapter"]["ports"][0]] + x["adapter"]["controls"]
assert x["pairs"] == [[a[u], a[v]] for u, v in s]
assert set(x["words"]) == set(map(str, range(7)))
for mask, word in x["words"].items():
    p["proper"](E, word, n, 9)
    assert int(mask) == sum((word[u] == word[v]) << i for i, (u,v) in enumerate(x["pairs"]))
print("66/343; two planar layers; exact nine; seven literal allowed comparison masks.")
