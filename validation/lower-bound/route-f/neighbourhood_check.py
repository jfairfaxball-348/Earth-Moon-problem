"""Independent cross-check: reduced Z2 homology of the neighbourhood complex N(G) itself,
in dimensions 0..D (a simplex for every vertex set with a common neighbour). It should agree
with topo_bound.py in those dimensions. Cost grows with 2^(max degree), so use small seeds.

usage: neighbourhood_check.py D BUNDLE.jsonl ID ...
"""
import json, sys, time
from itertools import combinations


def faces(n, edges, maxdim):
    nb = [[] for _ in range(n)]
    for u, v in edges:
        nb[u].append(v); nb[v].append(u)
    by_dim = [set() for _ in range(maxdim + 1)]
    for v in range(n):
        N = sorted(nb[v])
        for k in range(1, min(len(N), maxdim + 1) + 1):
            for S in combinations(N, k):
                by_dim[k - 1].add(S)
    return [sorted(s) for s in by_dim]


def betti(n, edges, D):
    F = faces(n, edges, D + 1)
    index = [{s: i for i, s in enumerate(Fd)} for Fd in F]
    # reduced boundary: d_0 maps every vertex to the empty face (augmentation)
    rank = [0] * (D + 2)
    cleared = [set() for _ in range(D + 2)]
    for d in range(D + 1, -1, -1):
        if d == 0:
            cols = [1 for _ in F[0]]  # each vertex -> empty simplex (row 0)
            nonzero = [i for i in range(len(F[0])) if i not in cleared[0]]
            rank[0] = 1 if nonzero else 0
            continue
        rows = index[d - 1]
        pivots = {}
        r = 0
        for j, s in enumerate(F[d]):
            if j in cleared[d]:
                continue
            col = 0
            for t in range(len(s)):
                col ^= 1 << rows[s[:t] + s[t + 1:]]
            while col:
                low = col.bit_length() - 1
                if low in pivots:
                    col ^= pivots[low]
                else:
                    pivots[low] = col; r += 1
                    break
        rank[d] = r
        cleared[d - 1] = set(pivots)
    out = []
    for d in range(D + 1):
        out.append(len(F[d]) - rank[d] - rank[d + 1])
    return out, [len(f) for f in F]


if __name__ == "__main__":
    D = int(sys.argv[1]); want = set(sys.argv[3:])
    for line in open(sys.argv[2]):
        r = json.loads(line)
        if r["id"] not in want:
            continue
        t = time.time()
        E = [tuple(e) for L in r["layers"] for e in L]
        b, sizes = betti(r["n"], E, D)
        print(json.dumps({"graph": r["id"], "reduced_betti_0_to_D": b, "faces": sizes,
                          "seconds": round(time.time() - t, 1)}), flush=True)
