#!/usr/bin/env python3
"""Checks for Theorem 2 of the delta-twelve note: no two K8s share three vertices.

    check_pair.py table [MAXLEN]     the word table F(alpha, beta, n), and the case list that uses it
    check_pair.py layers             the ways a layer of the pair can be disconnected
    check_pair.py last               the words of length 14, tested against the other layer
    check_pair.py random [SECONDS]   the two geometric lemmas, on random plane layers

A *word* is a cyclic sequence of letters, five of them called A-letters and five
B-letters, with no two neighbours equal and no pattern r s r s.  It records the
order in which an outside component meets the thirteen-vertex pair.

A *pairing* {a b | a' b'} takes two A-letters and two B-letters.  A word crosses
it when {a, b} and {a', b'} alternate, that is, when some letter of the first
set, then one of the second, then one of the first, then one of the second,
come in that cyclic order.

F(alpha, beta, n) is the largest number of pairings on alpha A-letters and beta
B-letters that one word of length n crosses.  pair_words.cpp computes the same
table with another generator.
"""
import itertools
import random
import sys
import time
from functools import lru_cache


# ---------------------------------------------------------------- the words

@lru_cache(None)
def linear(n):
    """Words of length n on a line, as tuples of block numbers in order of
    first appearance: neighbours differ, and no pattern r s r s."""
    if n == 0:
        return ((),)
    out = []
    for gaps, tail in first_block(n):
        parts = [linear(g) for g in gaps] + [linear(tail)]
        for choice in itertools.product(*parts):
            word, used = [0], 1
            for i, part in enumerate(choice):
                if i:
                    word.append(0)
                word += [x + used for x in part]
                used += max(part, default=-1) + 1
            out.append(tuple(word))
    return tuple(out)


@lru_cache(None)
def first_block(n):
    """(gaps, tail): the first letter returns after each gap (at least one
    letter long); the tail follows its last occurrence."""
    out = [((), n - 1)]
    for g in range(1, n - 1):
        out += [((g,) + gaps, tail) for gaps, tail in first_block(n - 1 - g)]
    return tuple(out)


def cyclic(n):
    """Cyclic words of length n: the linear ones whose two ends differ."""
    return [w for w in linear(n) if w[0] != w[-1]]


def representative(word):
    """Least form under rotation and reflection."""
    best = None
    for v in (word, word[::-1]):
        for r in range(len(v)):
            seen, t = {}, []
            for x in v[r:] + v[:r]:
                t.append(seen.setdefault(x, len(seen)))
            t = tuple(t)
            if best is None or t < best:
                best = t
    return best


def crosses(word, first, second):
    side = [0 if x in first else 1 for x in word if x in first or x in second]
    return sum(side[i] != side[i - 1] for i in range(len(side))) >= 4


def crossed_by(word):
    """For one word on blocks 0..k-1: the set of ((p, q), (r, s)) that alternate.
    None stands for a letter that does not occur in the word."""
    k = max(word) + 1
    items = list(range(k)) + [None]
    pairs = [(p, q) for p in items for q in items if p != q or p is None]
    out = set()
    for f in pairs:
        for s in pairs:
            if {x for x in f if x is not None} & {x for x in s if x is not None}:
                continue
            if crosses(word, f, s):
                out.add((f, s))
    return out


def table(top):
    """F[alpha, beta][n], and the words that cross all 200 pairings."""
    F = {(a, b): [0] * (top + 1) for a in range(2, 6) for b in range(2, 6)}
    full = []
    for n in range(4, top + 1):
        words = {representative(w) for w in cyclic(n)}
        for w in words:
            k = max(w) + 1
            if k > 10:
                continue
            hit = crossed_by(w)
            for mask in range(1 << k):
                A = [i for i in range(k) if mask >> i & 1]
                B = [i for i in range(k) if not mask >> i & 1]
                if len(A) > 5 or len(B) > 5:
                    continue
                # count over the letters present, with how many are absent
                AA = [(p, q) for p, q in itertools.combinations(A, 2)]
                BB = [(p, q) for p, q in itertools.permutations(B, 2)]
                both = sum(((p, r), (q, s)) in hit for p, q in AA for r, s in BB)
                oneA = sum(((p, r), (None, s)) in hit for p in A for r, s in BB)
                oneB = sum(((p, r), (q, None)) in hit for p, q in itertools.permutations(A, 2) for r in B)
                for (al, be), row in F.items():
                    if len(A) <= al and len(B) <= be:
                        c = both + (al - len(A)) * oneA + (be - len(B)) * oneB
                        row[n] = max(row[n], c)
                        if al == be == 5 and c == 200:
                            full.append((n, "".join("ABCDE"[A.index(x)] if x in A else "12345"[B.index(x)] for x in w)))
    return F, full


# ---------------------------------------------------------------- the cases

def best_sum(row, budget):
    """Most pairings that two or more words can cross when their (n - 2) sum to
    at most budget."""
    top = len(row) - 1
    one = [0] * (budget + 1)
    for c in range(budget + 1):
        one[c] = max((row[n] for n in range(4, min(top, c + 2) + 1)), default=0)
    some = one[:]                                   # any number of words
    for c in range(budget + 1):
        for d in range(2, c - 1):
            some[c] = max(some[c], one[d] + some[c - d])
    return max((one[d] + some[budget - d] for d in range(2, budget - 1)), default=0)


CASES = [("both layers connected", 0, 0, 0, 0, 0)] + [
    # name, A-, B-, C-vertices outside the main components, their number, edges among them at most
    ("c alone in one layer", 0, 0, 1, 1, 0),
    ("c, c' in one layer", 0, 0, 2, 2, 1),
    ("a in one layer", 1, 0, 0, 1, 0),
    ("a, c in one layer", 1, 0, 1, 2, 1),
    ("a, b in one layer", 1, 1, 0, 2, 0),
    ("a, b, c in one layer", 1, 1, 1, 3, 2),
    ("a, a' in one layer", 2, 0, 0, 2, 1),
    ("a in one layer, b in the other", 1, 1, 0, 2, 0),
    ("a, a' in one layer, b in the other", 2, 1, 0, 3, 1),
    ("a, a' in one layer, b, b' in the other", 2, 2, 0, 4, 2),
]


def run_table(top=14):
    t = time.time()
    F, full = table(top)
    print("F(alpha, beta, n) for n = 4 ..", top)
    for (al, be), row in F.items():
        if al <= be:
            print(f"  ({al},{be}) of {al*(al-1)//2*be*(be-1):3d}: ", *row[4:])
            assert row == F[be, al]
    print("words crossing all 200 pairings:", sorted(set(full)))
    ok = True
    for name, xa, xb, xc, size, inner in CASES:
        al, be = 5 - xa, 5 - xb
        total = al * (al - 1) // 2 * be * (be - 1)
        slack = 13 - 3 * size + inner
        row = F[al, be]
        single = next((n for n in range(4, top + 1) if row[n] == total), None)
        need = single - 1                       # n + 2 - 3
        many = best_sum(row, slack)
        closed = need > slack and many < total
        ok &= closed or size == 0
        print(f"  {name:42s} slack {slack:2d}; one word needs {need:2d}; several cross at most {many:3d} of {total}",
              "closed" if closed else "ONE WORD OF LENGTH %d IS LEFT" % single)
        if size == 0:
            ok &= need == slack and many < total
    print("OK" if ok else "FAILED", f"{time.time()-t:.0f} s")
    return ok


# ---------------------------------------------------------------- disconnected layers

def edge(u, v):
    """The pair: A = 0..4, B = 5..9, C = 10..12, no A-B edges."""
    u, v = min(u, v), max(u, v)
    return u != v and not (u < 5 <= v < 10)


def run_layers():
    """Sets P (up to symmetry) for which all edges between P and the rest fit in one plane layer."""
    import networkx as nx
    found = []
    for a, b, c in itertools.product(range(6), range(6), range(4)):
        P = list(range(a)) + list(range(5, 5 + b)) + list(range(10, 10 + c))
        Q = [v for v in range(13) if v not in P]
        if not P or len(P) > len(Q):
            continue
        H = nx.Graph([(u, v) for u in P for v in Q if edge(u, v)])
        if nx.check_planarity(H)[0]:
            found.append((a, b, c))
    want = {(0, 0, 1), (0, 0, 2), (1, 0, 0), (1, 0, 1), (1, 1, 0), (1, 1, 1), (2, 0, 0), (4, 0, 2), (5, 0, 1)}
    want |= {(b, a, c) for a, b, c in want}
    print("sets (A, B, C) that can be cut off in one layer:", sorted(found))
    print("OK" if set(found) == want else "FAILED")
    return set(found) == want


# ---------------------------------------------------------------- the last words

def run_last():
    """A second way to finish the proof.  A letter r that occurs twice in a word closes
    curves through the outside component and r, so two vertices of the pair on different
    sides are not joined in that layer, and their edge is in the other one.  Test both
    words of length 14 with every placement of C: the other layer is never planar."""
    import networkx as nx
    ok = True
    for text in ("121345ABCDE543", "ABACDE12345EDC"):
        word = [int(x) - 1 if x.isdigit() else ord(x) - ord("A") + 5 for x in text]
        at = {v: [i for i, x in enumerate(word) if x == v] for v in range(10)}
        assert all(at.values())
        twice = [v for v in at if len(at[v]) > 1]
        arc = lambda r, i: sum(p <= i for p in at[r]) % len(at[r])
        place = {v: {r: arc(r, at[v][0]) for r in twice if r != v} for v in at}
        # a vertex of C lies in some region; each region has a gap of the word on its boundary
        regions = {tuple(arc(r, i) for r in twice) for i in range(len(word))}
        planar = tested = 0
        for choice in itertools.combinations_with_replacement(sorted(regions), 3):
            for c, region in zip((10, 11, 12), choice):
                place[c] = dict(zip(twice, region))
            H = nx.Graph([(u, v) for u, v in itertools.combinations(range(13), 2) if edge(u, v)
                          and any(place[u][r] != place[v][r] for r in twice if r not in (u, v))])
            tested += 1
            planar += nx.check_planarity(H)[0]
        print(f"{text}: {len(regions)} regions, {tested} placements of C, {planar} leave the other layer planar")
        ok &= planar == 0
    print("OK" if ok else "FAILED")
    return ok


# ---------------------------------------------------------------- random layers

def random_layer(rng, extra):
    """A random plane graph on the pair (0..12) and `extra` outside vertices, with
    no A-B edge and no outside neighbour of C."""
    import networkx as nx
    n = 13 + extra
    G = nx.Graph()
    G.add_nodes_from(range(n))
    pairs = [(u, v) for u, v in itertools.combinations(range(n), 2)
             if (v < 13 and edge(u, v)) or (v >= 13 and not 10 <= u < 13)]
    rng.shuffle(pairs)
    inside = rng.random()
    pairs.sort(key=lambda e: rng.random() + (inside if e[1] < 13 else 0))
    for u, v in pairs[:rng.randrange(len(pairs) // 2, len(pairs))]:
        G.add_edge(u, v)
        if not nx.check_planarity(G)[0]:
            G.remove_edge(u, v)
    return G


def contact_word(emb, K, P):
    """Cyclic order in which the outside component K meets P, from the plane
    embedding: contract K along a spanning tree and drop the loops.  P lies in
    one face of K, so the order does not depend on the tree."""
    import networkx as nx
    root = next(iter(K))
    if len(K) == 1:
        order = [w for w in emb.neighbors_cw_order(root) if w in P]
    else:
        T = nx.minimum_spanning_tree(emb.to_undirected().subgraph(K))
        order, start = [], (root, next(iter(T[root])))
        v, came = root, start[1]
        first = True
        while first or (v, came) != start:              # walk round the tree
            first = False
            ring = list(emb.neighbors_cw_order(v))
            i = ring.index(came)
            for j in range(1, len(ring) + 1):
                w = ring[(i + j) % len(ring)]
                if w in P:
                    order.append(w)
                elif w in K and T.has_edge(v, w):
                    v, came = w, v
                    break
    return [w for i, w in enumerate(order) if w != order[i - 1]] if len(set(order)) > 1 else order[:1]


def merged(G, a, b, a2, b2):
    """The layer on the outside vertices, with a = b and a' = b' identified and joined."""
    import networkx as nx
    H = nx.Graph(G.subgraph([v for v in G if v >= 13]))
    H.add_edge("x", "y")
    for r, m in ((a, "x"), (b, "x"), (a2, "y"), (b2, "y")):
        H.add_edges_from((m, w) for w in G[r] if w >= 13)
    return H


def run_random(seconds):
    import networkx as nx
    rng = random.Random(20261222)
    t = time.time()
    layers = words = free = blocked = planar_anyway = 0
    while time.time() - t < seconds:
        G = random_layer(rng, rng.randrange(1, 9))
        emb = nx.check_planarity(G)[1]
        inner = G.subgraph(range(13))
        P = max(nx.connected_components(inner), key=len)
        if len(P) < 5:
            continue
        layers += 1
        slack = 3 * len(P) - 6 - inner.subgraph(P).number_of_edges()
        W = []
        for K in nx.connected_components(G.subgraph(range(13, len(G)))):
            w = contact_word(emb, K, P)
            words += 1
            for r, s in itertools.combinations(set(w), 2):
                assert not crosses(w, {r}, {s}), "pattern r s r s"
            W.append(w)
        A, B = [v for v in P if v < 5], [v for v in P if 5 <= v < 10]
        used = set()
        for a, a2 in itertools.combinations(A, 2):
            for b, b2 in itertools.permutations(B, 2):
                hit = [i for i, w in enumerate(W) if crosses(w, {a, b}, {a2, b2})]
                used |= set(hit)
                planar = nx.check_planarity(merged(G, a, b, a2, b2))[0]
                if not hit:
                    assert planar, "an uncrossed pairing failed to merge"
                    free += 1
                else:
                    blocked += 1
                    planar_anyway += planar
        switch = lambda w: sum((w[i] < 5) != (w[i - 1] < 5) for i in range(len(w)))
        cost = sum(len(W[i]) - 3 + switch(W[i]) / 2 for i in used)
        assert cost <= slack, "the slack count failed"
        if len(used) == 1:
            i, = used
            assert len(W[i]) + switch(W[i]) - 3 <= slack, "the slack count for one word failed"
    print(f"{layers} layers, {words} words; {free} uncrossed pairings all merge in the plane; {blocked} crossed ones"
          f" ({planar_anyway} of them merge in another drawing); the slack counts held every time")
    print("OK")
    return True


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "table"
    if mode == "table":
        top = int(sys.argv[2]) if len(sys.argv) > 2 else 14
        if top < 14:
            sys.exit("MAXLEN must be at least 14: the case list needs words of that length")
        good = run_table(top)
    elif mode == "layers":
        good = run_layers()
    elif mode == "last":
        good = run_last()
    elif mode == "random":
        good = run_random(float(sys.argv[2]) if len(sys.argv) > 2 else 60)
    else:
        sys.exit(__doc__)
    sys.exit(0 if good else 1)
