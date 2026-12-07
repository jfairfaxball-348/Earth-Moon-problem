"""Generators and premise checker for guarded-probe K8 frame targets.

Target family T(D_1..D_t; X_i; miss_i):
  R = right clique K8 on labels 0..7.
  Left clique L = probes p_1..p_t (pairwise adjacent).
  p_i adjacent to R - miss_i.
  Donor D_i (exact-nine graph) on fresh labels; p_i adjacent to D_i - X_i.
  Every x in X_i adjacent to every vertex of miss_i (guard edges).
Lower bound (no absorbers): any 9-colouring gives K8 eight colours; |L|>=2
distinct probe colours so some probe p_i has a colour c present on R, hence
on some y in miss_i.  D_i needs all nine colours, so c lies on a vertex of
D_i not adjacent to p_i, i.e. in X_i, but X_i ~ y.  Contradiction.
check_premises() verifies exactly these premises on a literal labelled graph.
"""
import itertools, json, networkx as nx

def build(donors, Xs, misses, extra_edges=()):
    t = len(donors)
    E = set()
    R = list(range(8))
    for a, b in itertools.combinations(R, 2): E.add((a, b))
    P = list(range(8, 8 + t))
    for a, b in itertools.combinations(P, 2): E.add((a, b))
    nxt = 8 + t
    rows = []
    for i, (D, X, miss) in enumerate(zip(donors, Xs, misses)):
        p = P[i]
        for r in R:
            if r not in miss: E.add((r, p))
        lab = {v: nxt + v for v in range(D['n'])}
        nxt += D['n']
        for a, b in D['edges']:
            a, b = lab[a], lab[b]; E.add((min(a, b), max(a, b)))
        for v in range(D['n']):
            if v not in X: E.add((p, lab[v]))
        for x in X:
            for y in miss: E.add((y, lab[x]))
        rows.append({'probe': p, 'donor': [lab[v] for v in range(D['n'])],
                     'X': [lab[x] for x in X], 'miss': list(miss),
                     'donor_edges': [[lab[a], lab[b]] for a, b in D['edges']]})
    for a, b in extra_edges: E.add((min(a, b), max(a, b)))
    return {'n': nxt, 'edges': sorted(E), 'R': R, 'L': P, 'rows': rows}

def check_premises(T, donor_is_nine):
    """donor_is_nine(n, edges) must return True only after an exhaustive
    proof that the donor is not 8-colourable."""
    G = nx.Graph(); G.add_nodes_from(range(T['n'])); G.add_edges_from(map(tuple, T['edges']))
    R, L = T['R'], T['L']
    assert len(R) == 8 and all(G.has_edge(a, b) for a, b in itertools.combinations(R, 2))
    assert len(L) >= 2 and all(G.has_edge(a, b) for a, b in itertools.combinations(L, 2))
    assert not set(R) & set(L)
    for row in T['rows']:
        p, D, X, miss = row['probe'], row['donor'], row['X'], row['miss']
        assert p in L and not set(D) & (set(R) | set(L))
        assert set(miss) == set(R) - set(G[p])
        for v in D:
            if v not in X: assert G.has_edge(p, v)
        for x in X:
            for y in miss: assert G.has_edge(x, y)
        H = G.subgraph(D)
        loc = {v: k for k, v in enumerate(D)}
        assert donor_is_nine(len(D), [(loc[a], loc[b]) for a, b in H.edges()])
    # every probe must be guarded (no absorbers in this family)
    assert {row['probe'] for row in T['rows']} == set(L)
    return True


# ---------------------------------------------------------------------------
# Matching frames: K10 minus a t-matching, each matched pair (a_i, b_i)
# replaced by an inequality gadget D_i (exact-nine donor) with
#   a_i adjacent to D_i - X_i  and  b_i adjacent to X_i.
# Lower bound: a 9-colouring of the ten frame vertices repeats a colour, and
# the only frame non-edges are matched pairs, so some a_i, b_i share colour c.
# D_i needs all nine colours; every vertex of D_i sees a_i or b_i.  Contradiction.
def build_matching(t, donors, Xs, extra_edges=()):
    F = list(range(10))
    pairs = [(i, 5 + i) for i in range(t)]           # a_i = i, b_i = 5 + i
    E = set()
    for a, b in itertools.combinations(F, 2):
        if (a, b) not in pairs:
            E.add((a, b))
    nxt = 10
    rows = []
    for (a, b), D, X in zip(pairs, donors, Xs):
        lab = {v: nxt + v for v in range(D['n'])}
        nxt += D['n']
        for u, v in D['edges']:
            u, v = lab[u], lab[v]; E.add((min(u, v), max(u, v)))
        for v in range(D['n']):
            E.add((a, lab[v]) if v not in X else (b, lab[v]))
        rows.append({'pair': [a, b], 'donor': [lab[v] for v in range(D['n'])],
                     'X': [lab[x] for x in X]})
    for u, v in extra_edges: E.add((min(u, v), max(u, v)))
    return {'n': nxt, 'edges': sorted(E), 'frame': F, 'pairs': pairs, 'rows': rows}


def check_matching_premises(T, donor_is_nine):
    G = nx.Graph(); G.add_nodes_from(range(T['n'])); G.add_edges_from(map(tuple, T['edges']))
    F = T['frame']; pairs = {tuple(sorted(p)) for p in T['pairs']}
    assert len(F) == 10
    for a, b in itertools.combinations(F, 2):
        assert G.has_edge(a, b) or (a, b) in pairs
    covered = set()
    for row in T['rows']:
        a, b = row['pair']; D = row['donor']
        assert not set(D) & set(F)
        assert all(G.has_edge(a, v) or G.has_edge(b, v) for v in D)
        H = G.subgraph(D); loc = {v: k for k, v in enumerate(D)}
        assert donor_is_nine(len(D), [(loc[x], loc[y]) for x, y in H.edges()])
        covered.add(tuple(sorted((a, b))))
    # every frame non-edge must carry a gadget
    for a, b in itertools.combinations(F, 2):
        if not G.has_edge(a, b): assert (a, b) in covered
    return True
