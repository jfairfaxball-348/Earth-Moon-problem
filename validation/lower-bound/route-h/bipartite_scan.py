"""Bipartite budget: a planar bipartite graph on s >= 3 vertices has at most 2s - 4 edges,
so in a biplanar graph e(A, B) <= 4(|A| + |B|) - 8 for disjoint A, B with |A|+|B| >= 3.
For fixed A the best B is {v not in A : deg_A(v) >= 5}, so we maximise
    f(A) = sum_{v not in A} max(0, deg_A(v) - 4) - 4|A| + 8
by local search (restarts from high-degree sets, fixed seed). f(A) > 0 refutes biplanarity.
This is a heuristic search for a certificate: finding none proves nothing.

usage: bipartite_scan.py GRAPH_JSON [GRAPH_JSON ...]
"""
import json, random, sys


def load(p):
    g = json.load(open(p))
    n = g["num_vertices"]; adj = [set() for _ in range(n)]
    for u, v in g["edges"]:
        adj[u].add(v); adj[v].add(u)
    return n, adj


def f(n, adj, A):
    dA = [0] * n
    for a in A:
        for v in adj[a]:
            dA[v] += 1
    B = [v for v in range(n) if v not in A and dA[v] >= 5]
    if not B or len(A) + len(B) < 3:
        return -10 ** 9
    return sum(dA[v] - 4 for v in B) - 4 * len(A) + 8


def climb(n, adj, A):
    A = set(A); best = f(n, adj, A)
    improved = True
    while improved:
        improved = False
        for v in random.sample(range(n), n):
            B = A ^ {v}
            if len(B) < 1:
                continue
            val = f(n, adj, B)
            if val > best:
                A, best, improved = B, val, True
    return best, sorted(A)


for p in sys.argv[1:]:
    random.seed(1)
    n, adj = load(p)
    order = sorted(range(n), key=lambda v: -len(adj[v]))
    best = (-10 ** 9, [])
    for k in range(1, 26):
        best = max(best, climb(n, adj, order[:k]))
    for _ in range(200):
        k = random.randint(1, 20)
        best = max(best, climb(n, adj, random.sample(order[:30], min(k, 30))))
    val, A = best
    dA = [sum(1 for a in A if v in adj[a]) for v in range(n)]
    B = [v for v in range(n) if v not in A and dA[v] >= 5]
    e = sum(dA[v] for v in B)
    print(p.split("/")[-1], "best f =", val, "|A| =", len(A), "|B| =", len(B), "e(A,B) =", e,
          "bound 4s-8 =", 4 * (len(A) + len(B)) - 8, "A degrees:", sorted(len(adj[a]) for a in A))
