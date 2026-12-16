"""Two frames with both gaps separated at the same two hinges."""

from itertools import combinations, permutations, product

import networkx as nx

from check import complete, pair
from three import next_order
from kuratowski import Obstructions


def image(E, p):
    return frozenset(pair(p[x], p[y]) for x, y in E)


def templates():
    # Representatives of the large eight-site extensions. Even the
    # permutations used only for coalescence must respect the four roles.
    graphs = [nx.complete_graph(4)]
    for count in (1, 2, 5, 14):
        graphs = next_order(graphs)
        assert len(graphs) == count
    seen = set()
    for g in graphs:
        for w, z, x, c in permutations(g, 4):
            order = (w, z, x, c, *sorted(set(g) - {w, z, x, c}))
            E = image(g.edges, {v: i for i, v in enumerate(order)})
            if E in seen:
                continue
            orbit = set()
            for W in permutations((0, 1)):
                for U in permutations((2, 3)):
                    for P in permutations(range(4, 8)):
                        orbit.add(image(E, (*W, *U, *P)))
            seen.update(orbit)
            yield min(orbit, key=sorted)


def extensions(A):
    # Small side 8,9, large side 2..7, hinges 0,1.
    if (0, 1) in A:
        yield A | {(8, 9), (0, 8), (0, 9), (1, 8), (1, 9)}
    else:
        for w in (0, 1):
            yield A | {(8, 9), (w, 8), (w, 9)}
            yield A | {(w, 8), (1 - w, 9)}


def double_check(generate=False):
    proof = Obstructions(generate)
    E = complete(range(10)) - {(2, 8), (3, 9)}
    count = trials = 0
    accepted = []
    for A in templates():
        count += 1
        assert len(A) == 18
        for R in extensions(A):
            trials += 1
            B = E - R
            if not proof.nonplanar(B):
                assert nx.check_planarity(nx.Graph(sorted(R)))[0]
                assert (0, 1) in R
                assert proof.nonplanar(B | {(0, 1)})
                accepted.append(B)
    assert (count, trials, len(accepted)) == (2505, 5274, 7)
    print("Eight-site templates, extensions, survivors", count, trials, len(accepted))
    tested = 0
    # All relative orders of gaps, choice of shared tips and hinge alignment.
    for L, R in product(accepted, repeat=2):
        for m in (1, 2):
            for left, right in product(permutations((0, 1), m), repeat=2):
                for choices in product((0, 1), repeat=2 * m):
                    X = [2 + i + 6 * j for i, j in zip(left, choices[:m], strict=True)]
                    Y = [2 + i + 6 * j for i, j in zip(right, choices[m:], strict=True)]
                    for w in (0, 1):
                        f = dict(
                            zip(
                                (0, 1, *Y, *sorted(set(range(2, 10)) - set(Y))),
                                (w, 1 - w, *X, *range(10, 18 - m)),
                                strict=True,
                            )
                        )
                        H = L | image(R, f)
                        assert len(set().union(*H)) == 18 - m and proof.nonplanar(H)
                        tested += 1
    assert tested == 7840
    print("Opposite layer nonplanar in every gluing", tested)
    proof.finish()


def forced(g, S, B, gap, hinges):
    # Is this gap separated off the hinges in at least one layer?
    for x, y in (gap, gap[::-1]):
        for a in set(g[y]) - B:
            for body in S.get(pair(x, a), ()):
                if set(body) & B <= hinges:
                    return True
        # If internally linked on both layers, contract to restore the
        # edges of a K9 on the exterior together with x and the hinges.
        T = (set(g) - B) | hinges
        possible = (set(g[x]) | set(g[y])) & T
        if any(len(c) >= 8 for c in nx.find_cliques(g.subgraph(possible))):
            return True
    return False


def double(g, S, hint):
    w, z, x, y, a, b, u, v, p, q = hint
    hinges = {w, z}
    # Common root x and bridge y--a. Other gaps ub and vp.
    # q gives the first of four private ordinary vertices in the second
    # frame. The first four private sites are found by adjacency.
    L0 = {x, y, u, b, w, z}
    R0 = {x, a, v, p, w, z}
    assert len(L0) == len(R0) == 6 and y not in R0 and a not in L0
    assert L0 & R0 in (hinges | {x}, hinges | {x, u}) and (u == v or u not in R0)
    E = set(g.edges)
    R = R0 | set(range(q, q + 4))
    assert len(R) == 10 and R <= set(g) and complete(R) - E == {pair(x, a), pair(v, p)}
    candidates = set.intersection(*(set(g[t]) for t in L0)) - R
    for W in combinations(sorted(candidates), 4):
        L = L0 | set(W)
        if complete(L) - E != {pair(x, y), pair(u, b)} or L & R != L0 & R0:
            continue
        if u in R and u != v:
            continue
        # Can drop the other common tip from either frame to seal xy,xa.
        if (
            g.has_edge(y, a)
            and forced(g, S, L, pair(u, b), hinges)
            and forced(g, S, R, pair(v, p), hinges)
        ):
            return True
    return False


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--generate", action="store_true")
    double_check(parser.parse_args().generate)
