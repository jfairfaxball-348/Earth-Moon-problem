"""Tests of attach.cpp, the search behind ONE_MISSING_EDGE.md. The proof does not use them.

  published   without an edge limit, the numbers of k-critical graphs agree with the published ones (arXiv:2311.08194).
              attach leaves out graphs with a vertex adjacent to all others, which are counted at k-1, and graphs without
              a K_(k-1). For k = 4 and 5 those have at least 11 vertices; for k = 6 they are listed here
  plain       with the rules (c)-(f) switched off, attach finds the same graphs
  walk        every critical graph that random walks (walk.cpp) reach is one that the proof predicts

usage: search_tests.py MODE NAUTY [SECONDS]
NAUTY is a folder with geng and shortg. SECONDS is the time of one walk (default 60). Needs g++, networkx and numpy.
"""
import itertools
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from math import comb
from pathlib import Path

import networkx as nx

from close_windows import colourable, colourings
from one_missing_edge import (CORES, DATA, HERE, bits, blow_up, canonical, cliques, complement, core_graphs, edges_of,
                              from_graph6, join, triangle_free)

PUBLISHED = {(3, 6): 0, (3, 7): 1, (3, 8): 0, (3, 9): 1, (4, 7): 2, (4, 8): 5, (4, 9): 21, (4, 10): 150, (5, 9): 21, (5, 10): 162, (6, 11): 393}


def run(command, text=b""):
    return subprocess.run([str(c) for c in command], input=text, capture_output=True, check=True).stdout


def build(name, folder):
    run(["g++", "-O3", "-march=native", "-std=c++17", "-o", folder / name, HERE / f"{name}.cpp"])
    return folder / name


def classes(lines):
    return {canonical(from_graph6(line)) for line in run([NAUTY / "shortg", "-q"], lines).decode().split()}


def attach(program, k, h, cap, *options):
    m = h - k + 1
    most = comb(m, 2) - max(0, comb(k - 1, 2) + (k - 1) * m - cap)
    return classes(run([program, k, h, cap, *options], run([NAUTY / "geng", "-q", m, f"0:{most}"])))


def critical(adj, k):
    G = nx.Graph(edges_of(adj))
    if len(G) < len(adj) or colourable(G, k - 1):
        return False
    for e in list(G.edges):
        G.remove_edge(*e)
        if not colourable(G, k - 1):
            return False
        G.add_edge(*e)
    return True


def without_k5():
    """All 6-critical graphs on 11 vertices without K_5. If the independence number is 2, the complement is triangle-free
    with maximum degree and independence number at most 4. If not, delete an independent triple: a 5-chromatic graph B
    on 8 vertices is left, and each partition of B into 5 independent sets is met completely by a vertex of the triple."""
    found = {canonical(complement(H)) for H in triangle_free(11, 0, 4, 4)}
    for line in run([NAUTY / "geng", "-cq", "8"]).decode().split():
        B = from_graph6(line)
        G = nx.Graph(edges_of(B))
        if any(cliques(B, 5)) or colourable(G, 4) or not colourable(G, 5):
            continue
        partitions, fours, choices = colourings(G, 5), list(cliques(B, 4)), []
        for N in range(256):
            spoils = sum(1 << i for i, p in enumerate(partitions) if len({p[v] for v in bits(N)}) == 5)
            if spoils and all(q & ~N for q in fours):
                choices.append((N, spoils))
        for triple in itertools.combinations_with_replacement(choices, 3):
            if triple[0][1] | triple[1][1] | triple[2][1] == (1 << len(partitions)) - 1:
                F = B + [N for N, _ in triple]
                for i, (N, _) in enumerate(triple):
                    for v in bits(N):
                        F[v] |= 1 << 8 + i
                found.add(canonical(F))
    return [F for F in found if critical(list(F), 6)]


def published(folder):
    program = build("attach", folder)
    for (k, h), total in PUBLISHED.items():
        if k > 3:
            listed, hub, rest = len(attach(program, k, h, comb(h, 2))), PUBLISHED[k - 1, h - 1], len(without_k5()) if k == 6 else 0
            print(f"k = {k}, h = {h}: {listed} listed + {hub} with a vertex adjacent to all others + {rest} without K_{k - 1};",
                  "published", total, flush=True)
            assert listed + hub + rest == total


def plain(folder):
    program = build("attach", folder)
    for k, h, cap in [(4, 8, 28), (4, 9, 36), (5, 9, 36), (6, 11, 34), (7, 13, 46)]:
        pruned = attach(program, k, h, cap)
        assert pruned == attach(program, k, h, cap, "plain")
        print(f"k = {k}, h = {h}, at most {cap} edges: the same {len(pruned)} graphs", flush=True)


def walk(folder):
    """The proof predicts all k-critical graphs within the budget: those with a K_(k-1) (cores), those with independence
    number 2 and no K_(k-1), and joins of a vertex with a graph of the previous window."""
    program, predicted = build("walk", folder), {}
    for (k, h), cap in {**CORES, (7, 15): 49}.items():
        predicted[k, h, cap] = {canonical(F) for F in (core_graphs(k, h) if (k, h) in CORES else [])}
    predicted[8, 15, 60] |= {canonical(join(F, 1)) for F in core_graphs(7, 14)} | {canonical(blow_up())}
    predicted[9, 17, 80] |= {canonical(join(F, 1)) for F in core_graphs(8, 16)}
    predicted[9, 17, 80] |= {canonical(from_graph6(line)) for line in open(DATA / "dense-17.g6")}
    jobs = [(w, seed) for w in predicted for seed in ((1, 2, 3) if w[0] == 9 else (1,))]
    with ThreadPoolExecutor(4) as pool:
        output = list(pool.map(lambda job: run([program, *job[0], job[1], SECONDS]), jobs))
    for window, graphs in predicted.items():
        seen = classes(b"".join(text for (w, _), text in zip(jobs, output) if w == window))
        print("k = %d, h = %d, at most %d edges:" % window, len(graphs), "graphs predicted,", len(seen & graphs), "of them seen,", len(seen - graphs), "others", flush=True)
        assert seen <= graphs


if __name__ == "__main__":
    mode, NAUTY, SECONDS = sys.argv[1], Path(sys.argv[2]), float(sys.argv[3]) if len(sys.argv) > 3 else 60
    with tempfile.TemporaryDirectory() as folder:
        {"published": published, "plain": plain, "walk": walk}[mode](Path(folder))
