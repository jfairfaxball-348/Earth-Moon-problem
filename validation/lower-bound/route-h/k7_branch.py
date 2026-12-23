"""Split search with Kuratowski cuts and lazy K7 two-branch and three-branch cuts.

Lemma (two branch sets over a K7). Let G = L1 u L2 be a biplanar split, Q a K7 of G, and
R, S disjoint vertex sets outside Q with r in R, s in S. Suppose R is connected in layer a
and S in layer b (a, b in {1, 2}, possibly equal), and:
  (1) every q in Q not adjacent to r in G has a layer-a neighbour in R;
  (2) every q in Q not adjacent to s in G has a layer-b neighbour in S;
  (3) rs is an edge of G, or
        a == b and some layer-a edge joins R and S, or
        a != b and some layer-a edge joins R to s, or some layer-b edge joins S to r.
This is impossible. In layer c, contract each of R, S whose layer is c, and keep only the
representative of the other (delete the rest of it). Both minors are planar and live on
Q u {r, s}. Q's edges survive. Edge qr: an original qr survives in whichever layer holds
it (r is kept or contracted into in both); otherwise (1) gives q a layer-a edge to the
contracted R. Likewise qs. Edge rs: an original rs survives in its layer; otherwise (3)
gives the edge in the layer named. So the union of two planar graphs contains K9, which
has thickness three. a == b is CLM-0097 (research/S026_TWO_BRANCH_LEMMA.md); a != b is the
cross-layer variant.

A cut lists edges with layers (a spanning tree of R in layer a, contact edges, the same for
S, and an rs witness). Its clause says not all of them lie in those layers. Every cut is
re-checked by `check_cut`, which uses only G and the listed edges. Both layer orientations
are added (the layers are interchangeable).

Lemma (three branch sets over a K7). Let Q be a K7 of G. In each layer c let X[c][0..2] be
pairwise disjoint vertex sets outside Q, each empty or connected in layer c. Suppose that for
every q in Q and every j, one of these holds:
  (1) q has a layer-c neighbour in X[c][j], for c = 1 or c = 2;
  (2) q has a neighbour in G that lies in both X[1][j] and X[2][j].
This is impossible. In each layer c, contract every X[c][j] to a vertex x_j (an isolated one if
the set is empty) and delete what is outside Q and these sets. Both minors are planar and live
on Q u {x_0, x_1, x_2}. Q's edges survive. (1) gives the edge q x_j in layer c. In case (2) the
edge from q to its neighbour lies in one of the layers, and gives q x_j there. So the union of
two planar graphs contains K10 minus a triangle, which is not biplanar (CLM-0157, checked by
enumeration and by a DRAT proof in upper-bound/delta-twelve/). `check_three_cut` re-checks every cut.

Status: unreviewed. The cross-layer case and the three-branch lemma were written for this file;
planted-split controls (k7_controls.py) found no learned clause that excludes a known split.

usage: k7_branch.py GRAPH_JSON SECONDS [OUT_JSON] [--no-branch] [--no-three]
"""
import itertools, json, random, sys, threading, time
from collections import deque
from pathlib import Path
import networkx as nx
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Glucose4

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
import earth_moon_planar as planar  # native Kuratowski extraction when built

key = lambda u, v: (u, v) if u < v else (v, u)


def check_cut(adj, cut):
    """Independent check of one two-branch cut. Returns True or raises."""
    Q, R, S, r, s, a, b, lits = cut["Q"], set(cut["R"]), set(cut["S"]), cut["r"], cut["s"], cut["a"], cut["b"], cut["lits"]
    Q = list(Q)
    assert len(Q) == 7 and all(v in adj[u] for u, v in itertools.combinations(Q, 2)), "Q not a K7"
    assert not (R & S) and not (R & set(Q)) and not (S & set(Q)) and r in R and s in S
    layer = {}
    for (u, v), L in lits:
        assert v in adj[u], "listed edge not in G"
        layer[key(u, v)] = L
    def connected(X, L):
        X = set(X); start = next(iter(X)); seen = {start}; stack = [start]
        while stack:
            u = stack.pop()
            for w in adj[u]:
                if w in X and w not in seen and layer.get(key(u, w)) == L:
                    seen.add(w); stack.append(w)
        return seen == X
    assert connected(R, a) and connected(S, b), "branch set not connected by listed edges"
    for q in Q:
        if r not in adj[q]:
            assert any(layer.get(key(q, y)) == a for y in R if y in adj[q]), "missing contact for r"
        if s not in adj[q]:
            assert any(layer.get(key(q, y)) == b for y in S if y in adj[q]), "missing contact for s"
    if s not in adj[r]:
        if a == b:
            assert any(layer.get(key(x, y)) == a for x in R for y in S if y in adj[x]), "no R-S edge"
        else:
            assert any(layer.get(key(x, s)) == a for x in R if s in adj[x]) or \
                   any(layer.get(key(y, r)) == b for y in S if r in adj[y]), "no cross rs witness"
    return True


def check_three_cut(adj, cut):
    """Independent check of one three-branch cut. Returns True or raises."""
    Q, X = list(cut["Q"]), {c: [set(x) for x in cut["X"][c]] for c in (1, 2)}
    assert len(Q) == 7 and all(v in adj[u] for u, v in itertools.combinations(Q, 2)), "Q not a K7"
    layer = {}
    for (u, v), L in cut["lits"]:
        assert v in adj[u], "listed edge not in G"
        layer[key(u, v)] = L
    for c in (1, 2):
        union = set().union(*X[c])
        assert len(X[c]) == 3 and sum(map(len, X[c])) == len(union) and not union & set(Q), "branch sets not disjoint"
        for x in X[c]:
            tree = nx.Graph(e for e, L in layer.items() if L == c and set(e) <= x)
            tree.add_nodes_from(x)
            assert not x or nx.is_connected(tree), "branch set not connected by listed edges"
    for j in range(3):
        for q in Q:
            assert adj[q] & X[1][j] & X[2][j] or any(layer.get(key(q, y)) == c for c in (1, 2) for y in X[c][j]), "missing contact"
    return True


class Search:
    def __init__(self, n, E, branch=True, seed=1, three=True):
        self.n, self.E, self.branch, self.three = n, E, branch, three
        self.rng = random.Random(seed)
        self.adj = [set() for _ in range(n)]
        for u, v in E:
            self.adj[u].add(v); self.adj[v].add(u)
        self.pool = IDPool()
        self.x = {e: self.pool.id(("x", e)) for e in E}  # true = layer 1
        G = nx.Graph(E)
        self.K7 = sorted({tuple(sorted(c)) for Q in nx.find_cliques(G) if len(Q) >= 7
                          for c in itertools.combinations(sorted(Q), 7)})
        self.S = Glucose4()
        self.clauses = []
        self.seen = set()
        self.cuts = {"kuratowski": 0, "branch_same": 0, "branch_cross": 0, "three_branch": 0}
        self.add([-self.x[E[0]]])
        for c in CardEnc.atmost(lits=[self.x[e] for e in E], bound=3 * n - 6, vpool=self.pool, encoding=EncType.totalizer).clauses:
            self.add(c)
        for c in CardEnc.atmost(lits=[-self.x[e] for e in E], bound=3 * n - 6, vpool=self.pool, encoding=EncType.totalizer).clauses:
            self.add(c)

    def add(self, c):
        self.S.add_clause(c); self.clauses.append(c)

    def lit(self, e, L):
        return self.x[e] if L == 1 else -self.x[e]

    def add_cut(self, edge_layers, kind):
        k = frozenset((e, L) for e, L in edge_layers)
        if k in self.seen:
            return False
        self.seen.add(k)
        self.seen.add(frozenset((e, 3 - L) for e, L in edge_layers))
        self.add([-self.lit(e, L) for e, L in edge_layers])
        self.add([-self.lit(e, 3 - L) for e, L in edge_layers])
        self.cuts[kind] += 1
        return True

    def grow(self, root, need, L, A, banned):
        """Connected set containing root, in layer L, avoiding banned, touching a layer-L
        neighbour of each q in need. Returns (set, tree edges, contact edges) or None."""
        parent = {root: None}; order = deque([root]); dist = {root: 0}
        contact = {}
        todo = set(need)
        while order and todo:
            u = order.popleft()
            for q in list(todo):
                if u in A[q]:
                    contact[q] = u; todo.discard(q)
            for w in A[u]:
                if w not in parent and w not in banned:
                    parent[w] = u; dist[w] = dist[u] + 1; order.append(w)
        if todo:
            return None
        R, tree = {root}, []
        for q, y in contact.items():
            while y not in R:
                R.add(y); tree.append(key(y, parent[y])); y = parent[y]
        return R, tree, [(key(q, y), L) for q, y in contact.items()]

    def branch_cuts(self, A, limit=32, seconds=3.0):
        found, t0 = 0, time.time()
        K7 = self.K7[:]
        self.rng.shuffle(K7)
        for Q in K7:
            Qs = set(Q)
            out = [v for v in range(self.n) if v not in Qs]
            for a, b in ((1, 1), (2, 2), (1, 2)):
                rs = out[:]; self.rng.shuffle(rs)
                for r in rs[:24]:
                    need_r = [q for q in Q if q not in self.adj[r]]
                    g = self.grow(r, need_r, a, A[a], Qs)
                    if g is None:
                        continue
                    R, treeR, conR = g
                    ss = [v for v in out if v not in R]; self.rng.shuffle(ss)
                    for s in ss[:24]:
                        need_s = [q for q in Q if q not in self.adj[s]]
                        h = self.grow(s, need_s, b, A[b], Qs | R)
                        if h is None:
                            continue
                        S, treeS, conS = h
                        lits = [(e, a) for e in treeR] + conR + [(e, b) for e in treeS] + conS
                        if s not in self.adj[r]:
                            w = None
                            if a == b:
                                w = next(((key(x, y), a) for x in R for y in A[a][x] if y in S), None)
                            else:
                                w = next(((key(x, s), a) for x in R if s in A[a][x]), None) or \
                                    next(((key(y, r), b) for y in S if r in A[b][y]), None)
                            if w is None:
                                continue
                            lits.append(w)
                        lits = sorted(set(lits))
                        cut = dict(Q=Q, R=sorted(R), S=sorted(S), r=r, s=s, a=a, b=b, lits=lits)
                        check_cut(self.adj, cut)
                        if self.add_cut(lits, "branch_same" if a == b else "branch_cross"):
                            found += 1
                            self.cutlog.append(cut)
                        if found >= limit or time.time() - t0 > seconds:
                            return found
                        break
        return found

    def grow_both(self, r, Q, A, used):
        """Sets X1, X2 holding r, connected in layers 1 and 2, that together reach all of Q. Returns ({c: X}, literals) or None."""
        free = [c for c in (1, 2) if r not in used[c]]
        need = [q for q in Q if len(free) < 2 or q not in self.adj[r]]
        near, parents = {}, {}
        for c in free:
            parent = parents[c] = {r: None}
            order, depth, todo = deque([r]), {r: 1}, set(need)
            while order and todo:
                u = order.popleft()
                for q in [q for q in todo if u in A[c][q]]:
                    todo.discard(q)
                    if q not in near or depth[u] < near[q][0]:
                        near[q] = depth[u], c, u
                for w in A[c][u]:
                    if w not in parent and w not in Q and w not in used[c]:
                        parent[w] = u; depth[w] = depth[u] + 1; order.append(w)
        if len(near) < len(need):
            return None
        X, lits = {c: {r} if c in free else set() for c in (1, 2)}, []
        for q, (_, c, y) in near.items():
            lits.append((key(q, y), c))
            while y not in X[c]:
                X[c].add(y); lits.append((key(y, parents[c][y]), c)); y = parents[c][y]
        return X, lits

    def three_cuts(self, A, limit=32, seconds=3.0, roots=16):
        found, t0 = 0, time.time()
        K7 = self.K7[:]
        self.rng.shuffle(K7)
        for Q in K7:
            out = [v for v in range(self.n) if v not in Q]
            used, X, lits = {1: set(), 2: set()}, {1: [], 2: []}, []
            for _ in range(3):
                grown = [g for g in (self.grow_both(r, Q, A, used) for r in self.rng.sample(out, min(roots, len(out)))) if g]
                if not grown:
                    break
                sets, more = min(grown, key=lambda g: len(g[1]))
                lits += more
                for c in (1, 2):
                    X[c].append(sorted(sets[c])); used[c] |= sets[c]
            else:
                cut = dict(Q=Q, X=X, lits=sorted(set(lits)))
                check_three_cut(self.adj, cut)
                if self.add_cut(cut["lits"], "three_branch"):
                    found += 1
                    self.cutlog.append(cut)
            if found >= limit or time.time() - t0 > seconds:
                break
        return found

    def run(self, seconds, say=print):
        self.cutlog = []
        timer = threading.Timer(seconds, self.S.interrupt); timer.start()
        start, it = time.time(), 0
        try:
            while True:
                r = self.S.solve_limited(expect_interrupt=True)
                it += 1
                if r is False:
                    return "NO_SPLIT", it
                if r is None or time.time() - start > seconds:
                    return "TIMEOUT", it
                model = set(l for l in self.S.get_model() if l > 0)
                layers = {1: [e for e in self.E if self.x[e] in model], 2: [e for e in self.E if self.x[e] not in model]}
                new = 0
                for L in (1, 2):
                    for K in planar.kuratowski(self.n, layers[L], tries=8, want=2, seed=it):
                        K = [key(*e) for e in K]
                        if self.add_cut([(e, L) for e in K], "kuratowski"):
                            new += 1
                if (self.branch or self.three) and time.time() - start < seconds:
                    A = {L: [set() for _ in range(self.n)] for L in (1, 2)}
                    for L in (1, 2):
                        for u, v in layers[L]:
                            A[L][u].add(v); A[L][v].add(u)
                    new += self.branch_cuts(A) if self.branch else 0
                    new += self.three_cuts(A) if self.three else 0
                if new == 0:
                    for L in (1, 2):
                        H = nx.Graph(); H.add_nodes_from(range(self.n)); H.add_edges_from(layers[L])
                        assert nx.check_planarity(H)[0]
                    self.split = layers
                    return "SPLIT", it
                if it % 200 == 0:
                    say(f"  it={it} cuts={self.cuts} t={time.time() - start:.0f}s", flush=True)
        finally:
            timer.cancel()


if __name__ == "__main__":
    g = json.load(open(sys.argv[1]))
    n = g["num_vertices"]; E = sorted({key(*e) for e in g["edges"]})
    s = Search(n, E, branch="--no-branch" not in sys.argv, three="--no-three" not in sys.argv)
    print(f"n={n} m={len(E)} K7s={len(s.K7)} native={planar.LIBRARY is not None}", flush=True)
    t = time.time()
    verdict, it = s.run(float(sys.argv[2]))
    res = dict(verdict=verdict, iterations=it, seconds=round(time.time() - t, 1), cuts=s.cuts)
    print(res, flush=True)
    if len(sys.argv) > 3 and not sys.argv[3].startswith("--"):
        out = dict(res, graph=dict(num_vertices=n, edges=[list(e) for e in E]), branch_cuts=s.cutlog)
        if verdict == "SPLIT":
            out["layers"] = {str(L): [list(e) for e in s.split[L]] for L in (1, 2)}
        json.dump(out, open(sys.argv[3], "w"))
