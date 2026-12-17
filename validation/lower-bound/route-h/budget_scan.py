"""Exact Euler-budget scan of the route-H candidates.

A biplanar graph on s >= 3 vertices has at most 6s - 12 edges, and so does every subgraph.
For each graph this script finds the exact minimum of

    slack(S) = 6|S| - 12 - e(S)    over all vertex sets S with |S| >= 3,

where e(S) counts the edges induced by S. A negative value proves the graph is not
biplanar, with S as the certificate.

Method. For a fixed set T, the maximum of e(S) - 6|S| over S containing T is a
maximum-closure problem, solved exactly by one minimum cut (Picard 1976). A set S with
|S| >= 3 is either a clique or contains two non-adjacent vertices u, w. So the minimum
slack is the smaller of:
- the minimum over cliques, which is 6k - 12 - k(k-1)/2 for the largest k, here k <= 7, so positive;
- the minimum over non-adjacent pairs {u, w} of 6|S| - 12 - e(S) with S forced to contain both.
Forcing a non-adjacent pair is what makes the closure honest: the pair alone has slack 0,
and any S found with negative slack has at least three vertices. When the optimum over
S containing the pair is 0, the largest maximiser is recorded if it has at least three
vertices: these are the tight subgraphs, which a biplanar graph would have to split into
two triangulations.

Each graph's labelled hash is checked against the solver-verdict ledger, and any
certificate set is re-counted directly before it is written.

Output fields. min_slack is the least slack over all sets containing a non-adjacent pair,
the pair itself included (slack 0), and over cliques. So min_slack = 0 with
witness_size = 2 means every S with |S| >= 3 has slack at least 0. tight_sets lists the
largest maximisers with slack 0 and at least three vertices.

usage: budget_scan.py OUT_JSON GRAPH_JSON [GRAPH_JSON ...]
"""
import hashlib, json, os, sys
from concurrent.futures import ProcessPoolExecutor
import networkx as nx
from networkx.algorithms.flow import boykov_kolmogorov

HERE = os.path.dirname(os.path.abspath(__file__))
LEDGER = os.path.join(HERE, "..", "solver-verdicts", "verdicts.jsonl")
INF = 10 ** 9


def labelled_sha256(n, edges):
    return hashlib.sha256(json.dumps([n, edges], separators=(",", ":")).encode("ascii")).hexdigest()


def flow_network(n, edges, lam=6):
    D = nx.DiGraph()
    for i, (u, v) in enumerate(edges):
        D.add_edge("s", ("e", i), capacity=1)
        D.add_edge(("e", i), ("v", u), capacity=INF)
        D.add_edge(("e", i), ("v", v), capacity=INF)
    for v in range(n):
        D.add_edge(("v", v), "t", capacity=lam)
    return D


def best_containing(D, m, forced):
    """Return (max of e(S) - 6|S| over S containing forced, the largest maximising S).

    The maximisers of a closure problem form a lattice. The largest one is everything
    that cannot reach the sink in the residual network of a maximum flow.
    """
    for v in forced:
        D.add_edge("s", ("v", v), capacity=INF)
    try:
        R = boykov_kolmogorov(D, "s", "t")
        cut = R.graph["flow_value"]
        reach, stack = {"t"}, ["t"]
        while stack:
            y = stack.pop()
            for x in R.predecessors(y):
                if x not in reach and R[x][y]["capacity"] - R[x][y]["flow"] > 0:
                    reach.add(x); stack.append(x)
    finally:
        for v in forced:
            D.remove_edge("s", ("v", v))
    return m - cut, sorted(x[1] for x in D.nodes if isinstance(x, tuple) and x[0] == "v" and x not in reach)


def induced_edges(edges, S):
    S = set(S)
    return sum(1 for u, v in edges if u in S and v in S)


def scan_pairs(job):
    n, edges, pairs = job
    D = flow_network(n, edges)
    best, tight = None, set()
    for u, w in pairs:
        value, S = best_containing(D, len(edges), (u, w))
        slack = -12 - value
        if len(S) >= 3 and slack == 0:
            tight.add(tuple(S))
        if best is None or (slack, -len(S)) < (best[0], -len(best[1])):
            best = (slack, S, (u, w))
    return best, tight


def scan(n, edges, workers):
    adj = {v: set() for v in range(n)}
    for u, v in edges:
        adj[u].add(v); adj[v].add(u)
    pairs = [(u, w) for u in range(n) for w in range(u + 1, n) if w not in adj[u]]
    chunks = [pairs[i::workers] for i in range(workers)]
    with ProcessPoolExecutor(workers) as pool:
        results = [r for r in pool.map(scan_pairs, [(n, edges, c) for c in chunks]) if r[0]]
    slack, S, pair = min((r[0] for r in results), key=lambda r: (r[0], -len(r[1])))
    tight = sorted(set().union(*(r[1] for r in results)), key=lambda t: (len(t), t))
    G = nx.Graph(edges)
    omega = max(len(c) for c in nx.find_cliques(G))
    clique_slack = 6 * omega - 12 - omega * (omega - 1) // 2
    return dict(pairs_checked=len(pairs), omega=omega, clique_min_slack=clique_slack,
                min_slack=min(slack, clique_slack), witness_size=len(S), witness_pair=list(pair),
                witness=S if slack < 0 else None,
                witness_edges=induced_edges(edges, S),
                tight_sets=[list(t) for t in tight])


def main():
    out, paths = sys.argv[1], sys.argv[2:]
    ledger = {}
    for line in open(LEDGER):
        r = json.loads(line)
        ledger[r["id"]] = r
    rows = []
    for p in paths:
        name = os.path.splitext(os.path.basename(p))[0]
        g = json.load(open(p))
        n, edges = g["num_vertices"], g["edges"]
        key = labelled_sha256(n, edges)
        assert ledger[name]["labelled_sha256"] == key, f"{name}: hash differs from the ledger"
        norm = sorted({tuple(sorted(e)) for e in edges})
        r = scan(n, norm, workers=max(1, min(12, (os.cpu_count() or 2) - 2)))
        if r["witness"] is not None:
            s = len(r["witness"]); e = induced_edges(norm, r["witness"])
            assert e > 6 * s - 12, "certificate failed its recount"
            r["certificate"] = f"{s} vertices induce {e} edges > 6*{s} - 12 = {6 * s - 12}"
        row = dict(id=name, labelled_sha256=key, n=n, m=len(norm), whole_graph_slack=6 * n - 12 - len(norm), **r)
        rows.append(row)
        print(name, {k: row[k] for k in ("n", "m", "omega", "pairs_checked", "min_slack", "witness_size")},
              "tight sets of size >= 3:", sorted({len(t) for t in row["tight_sets"]}),
              row.get("certificate", ""), flush=True)
    json.dump(rows, open(out, "w"), indent=1)


if __name__ == "__main__":
    main()
