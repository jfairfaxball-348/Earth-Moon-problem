"""Soundness controls for k7_branch.py: planted biplanar graphs containing K8 (hence K7s).

Build a split of K8, extend both layers with random edges while each stays planar, run the
search, then require every learned clause (Kuratowski, two-branch and three-branch) to hold for
the planted split and for its layer swap. Also reports the verdict, which must not be NO_SPLIT.
usage: k7_controls.py N SEED SECONDS [--no-branch]
"""
import json, random, sys
import networkx as nx
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from k7_branch import Search, key

n, seed, seconds = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(seed)
K8 = sorted(key(u, v) for u in range(8) for v in range(u + 1, 8))
s0 = Search(8, K8, branch=False, three=False)
assert s0.run(60)[0] == "SPLIT"
L = {1: nx.Graph(s0.split[1]), 2: nx.Graph(s0.split[2])}
for H in L.values():
    H.add_nodes_from(range(n))
pairs = [(u, v) for u in range(n) for v in range(u + 1, n)]
rng.shuffle(pairs)
for u, v in pairs:
    if L[1].has_edge(u, v) or L[2].has_edge(u, v):
        continue
    for side in rng.sample([1, 2], 2):
        L[side].add_edge(u, v)
        if nx.check_planarity(L[side])[0]:
            break
        L[side].remove_edge(u, v)
E = sorted(key(*e) for H in L.values() for e in H.edges())
assert len(E) == len(set(E))
planted = {key(*e): 1 for e in L[1].edges()}
planted.update({key(*e): 2 for e in L[2].edges()})
s = Search(n, E, branch="--no-branch" not in sys.argv, seed=seed)
verdict, it = s.run(seconds)
lit_true = lambda l, side: (planted[s_inv[abs(l)]] == 1) == (l > 0) if side == 0 else (planted[s_inv[abs(l)]] == 2) == (l > 0)
s_inv = {v: e for e, v in s.x.items()}
bad = 0
for c in s.clauses[1:]:
    if all(abs(l) in s_inv for l in c):  # cut clauses use only edge variables
        for side in (0, 1):
            if not any(lit_true(l, side) for l in c):
                bad += 1
print(f"n={n} m={len(E)} K7s={len(s.K7)} verdict={verdict} iterations={it} cuts={s.cuts} violated_by_planted={bad}")
assert verdict != "NO_SPLIT" and bad == 0
