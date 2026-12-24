#!/usr/bin/env python3
"""C5[K3] together with one vertex joined to all of it is not the union of two planar graphs.

M = C5[K3] has vertices 3b+i (b = 0..4, i = 0..2), adjacent when their blobs b are equal or consecutive:
15 vertices, 60 edges.  A new vertex v is joined to all of M.  Suppose the edges are split into planar layers 1 and 2,
each edge in exactly one layer.  Let Sj be the set of vertices of M whose edge to v lies in layer j.  After swapping
the layers |S1| <= 7, and after a symmetry of M the set S1 consists of the first k_b vertices of each blob b.  Up to
rotation and reflection there are 68 cases (k_0,...,k_4).

In each case a SAT solver looks for the split of the 60 edges of M (variable e true: edge e in layer 1).  Clauses:
  order   In layer j the edges from v reach Sj in some cyclic order.  Disjoint paths joining two pairs of Sj that
          alternate in this order would cross, so they are not both in layer j.  Used for paths with one or two edges.
  Euler   Layer j with v has at most 3*16 - 6 edges, without v at most 3*15 - 6.
  lex     Of all splits that are equivalent under symmetries of M preserving S1 we look for the first.
  cuts    Read from the certificate, together with all their images under symmetries of M:
          R A e.. -f..   if the edges e are in layer 1 and the edges f in layer 2, then the vertices outside A can be
                         contracted into A in each layer so that A becomes a K8.  With v this is a K9, which is not the
                         union of two planar graphs.  Valid in every case, and with the layers swapped.
          S e..          these edges and the edges from v to S1 form a nonplanar graph (S -e..: the same for S2).
                         Valid in the case it is listed under, for symmetries preserving S1.
The certificate only has to contain enough cuts.  Every cut is checked here from its definition.

  python3 check_catlin_cone.py cuts [file]          check all cuts and the list of cases
  python3 check_catlin_cone.py control [file]       real splits of the graph with a few edges missing must pass every clause
  python3 check_catlin_cone.py 3,3,1,0,0 [file]     rule out one case
  python3 check_catlin_cone.py all [workers]        everything, workers cases at a time
Needs numpy, networkx and python-sat.
"""
import gzip, itertools, os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
import networkx as nx, numpy as np
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver

HERE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(HERE, "cuts.txt.gz")
V = range(15)
E = [(u, v) for u in V for v in V if u < v and (u // 3 - v // 3) % 5 in (0, 1, 4)]
ID = -np.ones((15, 15), dtype=int)
for i, (u, v) in enumerate(E):
    ID[u, v] = ID[v, u] = i
assert len(E) == 60


def cases():
    """The vectors (k_0,...,k_4) with sum at most 7, one from each class under rotation and reflection."""
    turn = lambda k: [tuple(k[(r + d * b) % 5] for b in range(5)) for r in range(5) for d in (1, -1)]
    return sorted({max(turn(k)) for k in itertools.product(range(4), repeat=5) if sum(k) <= 7}, key=lambda k: (sum(k), k))


def read(path):
    """The R cuts [(A, edges in layer 1, edges in layer 2)] and the S cuts {case: [(edges in layer 1, edges in layer 2)]}."""
    r, s = [], {}
    split = lambda w: ([int(x) - 1 for x in w if int(x) > 0], [-int(x) - 1 for x in w if int(x) < 0])
    with (gzip.open if path.endswith(".gz") else open)(path, "rt") as f:
        for w in map(str.split, f):
            if w and w[0] == "R":
                r.append(([a for a in V if int(w[1]) >> a & 1],) + split(w[2:]))
            elif w and w[0] == "C":
                here = s.setdefault(tuple(map(int, w[1].split(","))), [])
            elif w and w[0] == "S":
                here.append(split(w[1:]))
    return r, s


# ---------------------------------------------------------------- checking the cuts

def contractions(edges, A):
    """Every set of pairs of A that become adjacent when vertices outside A are contracted into A along the edges."""
    nb = {}
    for u, v in edges:
        nb.setdefault(u, []).append(v)
        nb.setdefault(v, []).append(u)
    seen, out, todo = set(), set(), [{a: a for a in A}]
    while todo:
        to = todo.pop()
        key = tuple(sorted(to.items()))
        if key in seen:
            continue
        seen.add(key)
        more = {(x, to[y]) for x in nb if x not in to for y in nb[x] if y in to}
        todo += [{**to, x: a} for x, a in more]
        if not more:
            out.add(frozenset(frozenset((to[u], to[v])) for u, v in edges if u in to and v in to and to[u] != to[v]))
    return out


def check_cuts(R, S):
    assert set(S) == set(cases()), "wrong list of cases"
    for A, one, two in R:
        assert len(A) == 8 and not set(one) & set(two)
        missing = {frozenset(p) for p in itertools.combinations(A, 2) if ID[p] < 0}
        c1, c2 = contractions([E[e] for e in one], A), contractions([E[e] for e in two], A)
        assert any(missing <= x | y for x in c1 for y in c2), "R cut fails"
    for k, cuts in S.items():
        s1 = [u for u in V if u % 3 < k[u // 3]]
        for one, two in cuts:
            assert not (one and two)
            spokes = s1 if one else [u for u in V if u not in s1]
            assert not nx.check_planarity(nx.Graph([E[e] for e in one + two] + [("v", u) for u in spokes]))[0], "S cut fails"


# ---------------------------------------------------------------- one case

def symmetries():
    """All symmetries of M that permute blobs and vertices in blobs, as arrays of 15 vertices."""
    p = list(itertools.permutations(range(3)))
    c = np.array([[y for x in t for y in x] for t in itertools.product(p, repeat=5)])       # inside the blobs
    return np.concatenate([3 * ((r + d * np.repeat(range(5), 3)) % 5) + c for r in range(5) for d in (1, -1)])


def images(one, two, bit, swap):
    """The images of a cut as pairs of 60-bit masks, without most repetitions."""
    x, y = np.zeros((2, len(bit)), dtype=np.uint64)
    for e in one:
        x |= bit[:, e]
    for e in two:
        y |= bit[:, e]
    if swap:
        x, y = np.concatenate([x, y]), np.concatenate([y, x])
    keep = np.unique(x * np.uint64(0x9E3779B97F4A7C15) ^ y, return_index=True)[1]            # a collision only loses a clause
    return x[keep], y[keep]


def rule_out(k, R, S, split=None, name="cadical153"):
    """True if the clauses are contradictory.  For the control: only the given split (edges of layer 1, edges of layer 2)
    is tried.  All other edges of M are missing, so an R cut is used only where A keeps all its edges."""
    s1 = [u for u in V if u % 3 < k[u // 3]]
    s2 = [u for u in V if u not in s1]
    top = [60]
    solver = Solver(name=name)
    add = solver.add_clause

    def new():
        top[0] += 1
        return top[0]

    # layer[j][e] is the literal "edge e is in layer j"
    no = new()
    add([-no])
    gone = [e for e in range(60) if split and e not in split[0] + split[1]]
    layer = {j: [no if e in gone else j * (e + 1) for e in range(60)] for j in (1, -1)}                    # -1 for layer 2

    # Euler
    for lits, most in ((layer[1], min(39, 42 - len(s1))), (layer[-1], min(39, 42 - len(s2)))):
        card = CardEnc.atmost(lits, most, top_id=top[0], encoding=EncType.seqcounter)
        top[0] = max(top[0], card.nv)
        for c in card.clauses:
            add(c)

    # lex: x is at most its image, reading the variables in order, for generators and dihedral maps preserving S1
    def first(p):
        y = [layer[1][ID[p[u], p[v]]] for u, v in E]
        same = None                                                      # true if all earlier positions agree
        for a, b in zip(layer[1], y):
            if a == b:
                continue
            pre = [] if same is None else [-same]
            add(pre + [-a, b])
            q = new()
            add(pre + [q, a, b])
            add(pre + [q, -a, -b])
            same = q
    maps = []
    for b in range(5):
        for i, j in ((0, 1), (0, 2), (1, 2)):
            p = list(V)
            p[3 * b + i], p[3 * b + j] = 3 * b + j, 3 * b + i
            maps.append(p)
    maps += [[3 * ((r + d * (u // 3)) % 5) + u % 3 for u in V] for r in range(5) for d in (1, -1) if (r, d) != (0, 1)]
    for p in maps:
        if {p[u] for u in s1} == set(s1) and {ID[p[E[e][0]], p[E[e][1]]] for e in gone} == set(gone):
            first(p)

    # order
    for side, F in ((1, s1), (-1, s2)):
        if len(F) < 4:
            continue
        rest = [u for u in V if u not in F]
        before = {}
        for a, b in itertools.combinations(F, 2):
            before[a, b] = new()
            before[b, a] = -before[a, b]
        for b in F[1:]:
            add([before[F[0], b]])                                       # start the cyclic order at the first vertex
        add([before[F[1], F[2]]])                                        # reflect if necessary
        for a, b, c in itertools.permutations(F, 3):
            add([-before[a, b], -before[b, c], before[a, c]])
        joined = {}                                                      # literals: a and b joined by an edge or 2-path in this layer
        for a, b in itertools.combinations(F, 2):
            here = joined[a, b] = []
            if ID[a, b] >= 0:
                here.append((layer[side][ID[a, b]], None))
            for z in rest:
                if ID[a, z] >= 0 and ID[z, b] >= 0:
                    w = new()
                    add([w, -layer[side][ID[a, z]], -layer[side][ID[z, b]]])
                    here.append((w, z))
        between = {}                                                     # c lies between a and b in the linear order
        for a, b in itertools.combinations(F, 2):
            for c in F:
                if c not in (a, b):
                    w = between[a, b, c] = new()
                    add([-before[a, c], -before[c, b], w])
                    add([-before[b, c], -before[c, a], w])
                    add([-w, before[a, c], before[b, c]])
                    add([-w, before[c, b], before[c, a]])
        for a, b, c, d in itertools.combinations(F, 4):
            alt = []
            for (p, q), (r, s) in (((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c))):
                w = new()                                                # the pairs pq and rs alternate
                t, u = between[p, q, r], between[p, q, s]
                add([-t, u, w]), add([t, -u, w]), add([t, u, -w]), add([-t, -u, -w])
                alt.append(w)
                for l1, z1 in joined[p, q]:
                    for l2, z2 in joined[r, s]:
                        if z1 is None or z1 != z2:
                            add([-l1, -l2, -w])
            add(alt)
            for w1, w2 in itertools.combinations(alt, 2):
                add([-w1, -w2])

    # cuts, added when a proposed split violates them
    sym = symmetries()
    ev = np.array(E)
    bit = np.uint64(1) << ID[sym[:, ev[:, 0]], sym[:, ev[:, 1]]].astype(np.uint64)
    fix = bit[np.isin(sym[:, s1], s1).all(axis=1)] if s1 else bit
    mask = lambda edges: np.uint64(sum(1 << e for e in edges))
    whole = lambda A: [ID[p] for p in itertools.combinations(A, 2) if ID[p] >= 0]
    keeps = lambda A: bit[(bit[:, whole(A)] & mask(gone) == 0).all(axis=1)] if gone else bit
    got = [images(one, two, keeps(A), True) for A, one, two in R] + [images(one, two, fix, False) for one, two in S[k]]
    P, N = np.concatenate([g[0] for g in got]), np.concatenate([g[1] for g in got])
    given = [e + 1 for e in split[0]] + [-e - 1 for e in split[1]] if split else []
    count = rounds = 0
    while solver.solve(assumptions=given):
        rounds += 1
        model = solver.get_model()
        one = mask(e for e in range(60) if model[e] > 0 and e not in gone)
        two = mask(e for e in range(60) if model[e] < 0 and e not in gone)
        bad = np.flatnonzero((P & ~one == 0) & (N & ~two == 0))
        if not len(bad):
            return False, rounds, count, [E[e] for e in range(60) if model[e] > 0]
        for i in bad:
            p, n = int(P[i]), int(N[i])
            add([-e - 1 for e in range(60) if p >> e & 1] + [e + 1 for e in range(60) if n >> e & 1])
        count += len(bad)
    return True, rounds, count, None


# ---------------------------------------------------------------- control

# Real splits of the graph with a few edges missing: the layers of the 60 edges E and of the 15 edges from v to 0, ..., 14.
# In the first three a single edge is missing: one inside a blob, one between two blobs, one at v.
SPLITS = """
-21112221112221111221112222222212211112111211111221122212222121211212212212
11-211212122111221111121122122222121111111121112222222212221211112122221122
211212222121122111222122221111212112222122112212112211211221-12111211212212
22--12212111211111222122211212221221112222121212121112111121212211212222222
122222-11221111-212-12211221111111212112221222-1222111121111222221112222222
22212122-11122-11122211--22122112122122222211121111112212221221211211112211
""".split()


def control(R, S):
    """Deleting any one edge makes the graph biplanar, and the clauses and cuts allow every split in SPLITS where no edge
    at v is missing, after the usual choice of layer 1 and of the first image."""
    sym, ev = symmetries(), np.array(E)
    to = ID[sym[:, ev[:, 0]], sym[:, ev[:, 1]]]                              # to[g, e] is the image of edge e
    edges = E + [("v", u) for u in V]
    for text in SPLITS:
        assert len(text) == 75 and set(text) == set("-12")
        for j in "12":
            assert nx.check_planarity(nx.Graph([e for e, c in zip(edges, text) if c == j]))[0]
        if text.count("-") == 1:
            print("biplanar without the edge", edges[text.index("-")])
        if "-" in text[60:]:
            continue
        if text[60:].count("1") > 7:
            text = text.translate(str.maketrans("12", "21"))
        s1 = [u for u in V if text[60 + u] == "1"]
        for k in cases():
            use = np.flatnonzero((1 << sym[:, s1]).sum(axis=1) == sum(1 << u for u in V if u % 3 < k[u // 3]))
            if len(use):
                break
        here = np.array(["-21".index(c) for c in text[:60]])                 # 2 for layer 1, 1 for layer 2, 0 for missing
        code = np.zeros((len(use), 60), dtype=int)
        np.put_along_axis(code, to[use], np.tile(here, (len(use), 1)), axis=1)
        same = ((code == 0) == (code[0] == 0)).all(axis=1)
        first = min(map(tuple, code[same]))
        pair = [e for e in range(60) if first[e] == 2], [e for e in range(60) if first[e] == 1]
        assert not rule_out(k, R, S, pair)[0], "the clauses exclude a real split"
        print("%s, a real split with %d missing: allowed" % (",".join(map(str, k)), first.count(0)), flush=True)


def main():
    what = sys.argv[1] if len(sys.argv) > 1 else "cuts"
    t = time.time()
    if what == "all":
        jobs = [["cuts"], ["control"]] + [[",".join(map(str, k))] for k in reversed(cases())]
        run = lambda j: subprocess.run([sys.executable, os.path.abspath(__file__)] + j).returncode
        with ThreadPoolExecutor(int(sys.argv[2]) if len(sys.argv) > 2 else 1) as pool:
            bad = sum(map(bool, pool.map(run, jobs)))
        print("FAILED: %d jobs" % bad if bad else "K1 joined to C5[K3] is not biplanar: all %d cases ruled out" % len(cases()))
        sys.exit(bool(bad))
    R, S = read(sys.argv[2] if len(sys.argv) > 2 else FILE)
    if what == "cuts":
        check_cuts(R, S)
        print("%d R cuts and %d S cuts are valid; %d cases  (%.0f s)" % (len(R), sum(map(len, S.values())), len(S), time.time() - t))
        return
    if what == "control":
        control(R, S)
        return
    k = tuple(map(int, what.split(",")))
    ok, rounds, count, left = rule_out(k, R, S)
    print("%s %s: %d rounds, %d cuts used, %.0f s" % (what, "ruled out" if ok else "NOT ruled out, no cut applies to layer 1 = %s" % left, rounds, count, time.time() - t), flush=True)
    sys.exit(not ok)


if __name__ == "__main__":
    main()
