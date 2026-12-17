"""Split search with Kuratowski cuts and lazy K7 two-branch cuts (same-layer and cross-layer).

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

Status: unreviewed. The cross-layer case is a variant written for this pass; planted-split
controls (k7_controls.py) found no learned clause that excludes a known split.

usage: k7_branch.py GRAPH_JSON SECONDS [OUT_JSON] [--no-branch]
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


class Search:
    def __init__(self, n, E, branch=True, seed=1):
        self.n, self.E, self.branch = n, E, branch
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
        self.cuts = {"kuratowski": 0, "branch_same": 0, "branch_cross": 0}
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

    def run(self, seconds, say=print):
        self.cutlog = []
        timer = threading.Timer(seconds, self.S.interrupt); timer.start()
        start, it = time.time(), 0
        try:
            while True:
                r = self.S.solve_limited(expect_interrupt=True)
                it += 1
                if r is None:
                    return "TIMEOUT", it
                if r is False:
                    return "NO_SPLIT", it
                model = set(l for l in self.S.get_model() if l > 0)
                layers = {1: [e for e in self.E if self.x[e] in model], 2: [e for e in self.E if self.x[e] not in model]}
                new = 0
                for L in (1, 2):
                    for K in planar.kuratowski(self.n, layers[L], tries=8, want=2, seed=it):
                        K = [key(*e) for e in K]
                        if self.add_cut([(e, L) for e in K], "kuratowski"):
                            new += 1
                if self.branch and time.time() - start < seconds:
                    A = {L: [set() for _ in range(self.n)] for L in (1, 2)}
                    for L in (1, 2):
                        for u, v in layers[L]:
                            A[L][u].add(v); A[L][v].add(u)
                    new += self.branch_cuts(A)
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
    s = Search(n, E, branch="--no-branch" not in sys.argv)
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
