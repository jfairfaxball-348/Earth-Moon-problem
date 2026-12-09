import itertools as I
import json
import runpy
from pathlib import Path

D = Path(__file__).resolve().parent
q = runpy.run_path(str(D.parent / "2026-12-08-share-two-input-triples-at-one-real-exit" / "verify.py"))
edge, E, norm = q["m"].edge, q["E"], q["norm"]
old, new = q["z"], json.loads((D/"34-174.json").read_text())
n = new["n"]
P = list(map(E, new["pages"]))
assert n == 34 and list(map(len,P)) == [87,87] and not P[0]&P[1]
for s,r in zip(P,new["rotations"]):
    q["m"].rot(n,s,r)
R, t = new["ports"][:4], new["ports"][-1]
a, j = new["guard"]
guard = edge(a,t)
assert a == 33 and t == 28 and guard in P[j]
removed = E(new["removed"])
assert len(removed) == 6 and all(set(f)&set(R) for f in removed)
assert new["ports"] == old["port_order"]
for i in (0,1):
    assert P[i] == (E(old["pages"][i])-removed) | ({guard} if i==j else set())
S = P[0] | P[1]
H = set(old["shared"])
# Compare coverage before adding the new guard. Both original edge-disjoint
# residue roles still lie in two verified overlapping rank-nine bodies.
F = S-{guard}
groups = new["groups"]
assert groups == old["groups"]
O = [{u for u in H if all(edge(u,r) not in F for r in group)} for group in groups]
assert list(map(sorted,O)) == new["exits"]
assert O[0]&O[1] == {t}
assert O[0] == set(old["exits"][0])
assert all(sum(edge(u,r) in F for r in R) == (u!=t) for u in H)
# In an all-agree root assignment its hue must occur in both full donor bodies.
# No covered shared site can carry it, and the two residues are adjacent.
# Therefore the hue must occur at t, but the actual guard prohibits that.
want = {k for k in old["exact_words_expected"] if k[3]!=k[4]}
assert len(want) == 36 and set(new["words"]) == want
for k,w in new["words"].items():
    assert len(w)==n and set(w)<=set(range(9))
    assert all(w[u]!=w[v] for u,v in S)
    assert norm([w[u] for u in R+[t]]) == k
assert len({k[:4] for k in want}) == 14
print("Verified 34/174 (87+87), exact nine, 36 exact states, four-root NAE.")
