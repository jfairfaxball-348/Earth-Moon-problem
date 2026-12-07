"""Replay two physical proper-nine lifts and prove exact ten of their images."""
import base64
import gzip
import itertools
import json
import pathlib
import networkx as nx

HERE = pathlib.Path(__file__).resolve().parent

def edge(u, v):
    assert u != v
    return tuple(sorted((u, v)))

def clique(nodes):
    return {edge(u, v) for u, v in itertools.combinations(nodes, 2)}

def proper(word, bound, n, E):
    assert len(word) == n and all(0 <= c < bound for c in word)
    assert all(word[u] != word[v] for u, v in E)

def kcolour(nodes, edges, cap):
    """Exact canonical colour search; use all existing colours or one new hue."""
    adj = {u: set() for u in nodes}
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    word = {}
    def visit(count):
        if len(word) == len(adj):
            return True
        state = [(u, {word[v] for v in adj[u] if v in word}) for u in adj if u not in word]
        u, blocked = max(state, key=lambda t: (len(t[1]), len(adj[t[0]]), -t[0]))
        for c in range(min(count + 1, cap)):
            if c in blocked:
                continue
            word[u] = c
            if visit(max(count, c + 1)):
                return True
            del word[u]
        return False
    return visit(0)

def literal(z):
    n = z["n"]
    layers = [{edge(*f) for f in z[k]} for k in ("edges_part1", "edges_part2")]
    assert not layers[0] & layers[1]
    for W in layers:
        G = nx.Graph()
        G.add_nodes_from(range(n))
        G.add_edges_from(W)
        assert set(G) == set(range(n)) and nx.check_planarity(G)[0]
    E = layers[0] | layers[1]
    proper(z["colouring9"], 9, n, E)
    return E, list(map(len, layers))

def target(z):
    q = z["target"]
    n, l, g = (q[k] for k in ("n", "left_donor_order", "guard"))
    a, b, ta, tb = l, l+1, l+2, l+3
    A, B = set(range(l+4, l+9)), set(range(l+9, n))
    assert (len(A), len(B)) == (5, 6)
    body = clique(A | {ta, tb}) - {edge(ta, tb)}
    body |= clique(B) | {edge(ta if u == max(B) else tb, u) for u in B}
    right = body | {edge(v, u) for v in (g, a, b) for u in A | B | {ta, tb}}
    right |= {edge(g, a), edge(g, b)}
    E = {edge(*f) for f in q["edges"]}
    D = {(u, v) for u, v in E if v < l}
    left_arms = set()
    for u in set(range(l)) - {g}:
        arm = {edge(u, v) for v in (a, b)} & E
        assert len(arm) == 1
        left_arms |= arm
    assert E == D | right | left_arms
    assert not kcolour(range(l), D, 8)
    # In six colours, ta=tb from the K5 joined to both. The K6 on B sees
    # that repeated hue at every vertex, impossible. The body needs >=7.
    # Thus in nine colours g,a,b have at most 2 colours; ga and gb force
    # a=b !=g. Their contacts and their edge to g then leave the entire
    # exact-nine left donor at most 8 colours, a contradiction.
    proper(q["colouring10"], 10, n, E)
    assert not any(len(C) >= 9 for C in nx.find_cliques(nx.Graph(sorted(E))))
    return n, E

def run(path, expected):
    data = json.loads(gzip.decompress(base64.b64decode(path.read_bytes())))
    z, prior = data["lift"], data["agent_a"]
    n, E = target(z)
    assert prior["target"] == z["target"]
    F, m = literal(z)
    assert (n, len(E), z["n"], m) == expected
    for t, U in [(z, F), (prior, literal(prior)[0])]:
        M = t["quotient_map"]
        assert len(M) == t["n"] and set(M) == set(range(n))
        assert {edge(M[u], M[v]) for u, v in U} == E and len(U) == len(E)
    print(n, len(E), "exact ten; lift", z["n"], m, "proper nine; prior", prior["n"])

if __name__ == "__main__":
    for n, m, l, p in [(29, 160, 31, [83,77]), (34,185,38,[94,91])]:
        run(HERE / f"wing-{n}-{m}.json.gz.b64", (n,m,l,p))
