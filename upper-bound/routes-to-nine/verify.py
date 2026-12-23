"""Replay every claim about the 1560-vertex graph in README.md. Needs networkx and g++. About a minute.
Usage: python verify.py"""
import itertools, json, os, random, subprocess, sys, tempfile
import networkx as nx
here = os.path.dirname(os.path.abspath(__file__))
S = [5, 3, 5, 3, 3]                       # sizes of A1..A5; a = (i,3,0)


def ring(r):
    """Szeider's graph G_r (Zenodo 25306810, version 2)."""
    G = nx.Graph()
    A = lambda i, k: [(i % r, k, t) for t in range(S[k - 1])]
    for i in range(r):
        for k in range(1, 6):
            G.add_edges_from(itertools.combinations(A(i, k), 2))
            G.add_edges_from(itertools.product(A(i, k), A(i, k % 5 + 1)))
        G.add_edges_from(((i, 3, 0), x) for x in A(i + 1, 1))
        G.add_edges_from((('z', i), x) for x in A(i, 3)[1:] + A(i, 4) + A(i, 5) + A(i + 1, 2) + A(i + 1, 5))
    return G


def long_edges(far):
    A = lambda i, k: [(i, k, t) for t in range(S[k - 1])]
    z, W = ('z', 0), A(far[0], 3) + A(far[0], 4) + A(far[0], 5)
    E = [((0, 3, 0), w) for w in W[:6]] + [(z, w) for w in W[6:]]
    for t in range(5):
        W = A(far[1 + t], 1) + A(far[1 + t], 2) + A(far[1 + t], 5)
        E += [(z, w) for w in W[:6]] + [((1, 1, t), w) for w in W[6:]]
    return E


exe = os.path.join(tempfile.mkdtemp(), 'density')
subprocess.run(['g++', '-O2', '-o', exe, os.path.join(here, 'density.cpp')], check=True)


def dense_ok(G):
    ix = {v: i for i, v in enumerate(G)}
    text = f"{len(G)} {G.number_of_edges()}\n" + '\n'.join(f"{ix[u]} {ix[v]}" for u, v in G.edges)
    p = subprocess.run([exe], input=text, text=True, capture_output=True)
    assert p.returncode in (0, 1), p
    return p.returncode == 0


# controls for the density test: brute force on small graphs, then Szeider's G_12 (pass) and G_11 (fail)
rng = random.Random(1); seen = [0, 0]
for _ in range(400):
    n = rng.randint(9, 12); P = list(itertools.combinations(range(n), 2))
    G = nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from(rng.sample(P, min(len(P), 6 * n - 12 - rng.randint(-1, 3))))
    truth = all(G.subgraph(T).number_of_edges() <= 6 * k - 12 for k in range(3, n + 1) for T in itertools.combinations(range(n), k))
    assert dense_ok(G) == truth; seen[truth] += 1
assert min(seen) > 20 and dense_ok(ring(12)) and not dense_ok(ring(11))
print('density test agrees with brute force', seen, 'and with G_12 / G_11')

c = json.load(open(os.path.join(here, 'sparse11.json')))
lab = [tuple(v) for v in c['labels']]
G = nx.Graph((lab[u], lab[v]) for u, v in c['edges'])
H = ring(c['R']); L = long_edges(c['far'])
assert not any(H.has_edge(*e) for e in L) and len(L) == 66
H.add_edges_from(L)
assert set(G) == set(H) and all(H.has_edge(*e) for e in G.edges) and G.number_of_edges() == H.number_of_edges()
n, m = len(G), G.number_of_edges(); assert (n, m) == (1560, 6 * n - 12)
assert max(map(len, nx.find_cliques(G))) == 8
assert dense_ok(G)
col = dict(zip(lab, c['colouring11'])); assert set(col.values()) == set(range(11)) and all(col[u] != col[v] for u, v in G.edges)
print(f'n={n} m={m}=6n-12, clique number 8, every |S|>=3 has e(S)<=6|S|-12, 11-colouring proper')
subprocess.run([sys.executable, os.path.join(here, 'lemma.py')], check=True)
print('ALL OK')
