"""The Z2-cohomological colouring bound of a graph, from the homology of its box complex.

For a graph G, Hom(K2, G) is a free Z2-complex X, and chi(G) >= h(X) + 2, where h is the
Stiefel-Whitney height (cohomological index): the largest k with w1^k != 0. That bound sits
above Lovasz's connectivity bound and both coindex bounds in the Matousek-Ziegler hierarchy,
and it is what certifies Sulanke's K6 v C5 as 9-chromatic. Two facts pin h between
dimensions where the reduced Z2 homology of X is nonzero (proofs in README.md):

  (a) if reduced H_i(X; Z2) = 0 for every i < k, then h(X) >= k;
  (b) if h(X) = k >= 1, then H^k(X; Z2) != 0.

So with d_lo and d_hi the least and greatest dimensions with nonzero reduced homology,
    d_lo + 2  <=  h(X) + 2  <=  d_hi + 2,
and no bound of this kind can certify more than d_hi + 2 colours.

The homology is computed exactly on Lovasz's lattice of closed sets (the nonempty
intersections of vertex neighbourhoods): its order complex is homotopy equivalent to the
neighbourhood complex N(G) and to X. lattice_betti.cpp does the GF(2) column reduction.

usage:
  topo_bound.py controls
  topo_bound.py graph FILE.json ...            ({num_vertices, edges})
  topo_bound.py bundle FILE.jsonl [ID ...]     (one {id, n, layers} per line)
Prints one JSON line per graph.
"""
import json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
EXE = os.path.join(HERE, "lattice_betti.exe")


def controls():
    out = {}
    for k in (5, 7):
        out[f"C{k}"] = (k, [(i, (i + 1) % k) for i in range(k)])
    for k in (4, 6, 8):
        out[f"K{k}"] = (k, [(i, j) for i in range(k) for j in range(i + 1, k)])
    E = [(i, j) for i in range(6) for j in range(i + 1, 11)] + [(6 + i, 6 + (i + 1) % 5) for i in range(5)]
    out["K6vC5"] = (11, E)
    # Groetzsch graph = Mycielski(C5): outer cycle 0-4, shadows 5-9, apex 10
    E = [(i, (i + 1) % 5) for i in range(5)]
    E += [(5 + i, (i + 1) % 5) for i in range(5)] + [(5 + i, (i - 1) % 5) for i in range(5)]
    E += [(5 + i, 10) for i in range(5)]
    out["Groetzsch"] = (11, E)
    for k in (4, 5, 8):
        out[f"Hajos(K{k},K{k})"] = hajos(k)
    return out


def hajos(k):
    """Hajos sum of two copies of K_k: identify vertex 0, delete 0-1 and 0-k, add 1-k."""
    A = list(range(k)); B = [0] + list(range(k, 2 * k - 1))
    E = set()
    for X in (A, B):
        for i in range(len(X)):
            for j in range(i + 1, len(X)):
                E.add((X[i], X[j]))
    E -= {(0, 1), (0, k)}
    E.add((1, k))
    return 2 * k - 1, sorted(E)


def closed_sets(n, edges):
    """All nonempty intersections of vertex neighbourhoods, as bitmasks."""
    nb = [0] * n
    for u, v in edges:
        nb[u] |= 1 << v
        nb[v] |= 1 << u
    seen = set(x for x in nb if x)
    frontier = list(seen)
    while frontier:
        new = []
        for A in frontier:
            for b in range(n):
                C = A & nb[b]
                if C and C not in seen:
                    seen.add(C)
                    new.append(C)
        frontier = new
    return sorted(seen, key=lambda x: (bin(x).count("1"), x))


def bound(name, n, edges):
    t = time.time()
    L = closed_sets(n, edges)
    W = (n + 63) // 64
    mask = (1 << 64) - 1
    inp = f"{len(L)} {W}\n" + "\n".join(" ".join(str((x >> (64 * w)) & mask) for w in range(W)) for x in L) + "\n"
    p = subprocess.run([EXE], input=inp, capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"{name}: lattice_betti failed: {p.stderr[-300:]}")
    out = {l.split()[0]: [int(x) for x in l.split()[1:]] for l in p.stdout.splitlines() if l.strip()}
    b = out["betti"]
    nz = [d for d, x in enumerate(b) if x]
    return {"graph": name, "n": n, "m": len(edges), "closed_sets": len(L),
            "chains_by_dim": out["chains"], "reduced_betti": b,
            "bound_low": nz[0] + 2, "bound_high": nz[-1] + 2,
            "seconds": round(time.time() - t, 1)}


def main(argv):
    mode = argv[0]
    if mode == "controls":
        items = [(k, *v) for k, v in controls().items()]
    elif mode == "graph":
        items = []
        for f in argv[1:]:
            d = json.load(open(f))
            items.append((os.path.basename(f)[:-5], d["num_vertices"], [tuple(e) for e in d["edges"]]))
    elif mode == "bundle":
        want = set(argv[2:])
        items = []
        for line in open(argv[1]):
            r = json.loads(line)
            if not want or r["id"] in want:
                items.append((r["id"], r["n"], [tuple(e) for L in r["layers"] for e in L]))
    else:
        raise SystemExit(__doc__)
    for name, n, E in items:
        print(json.dumps(bound(name, n, E)), flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
