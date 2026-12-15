"""Parity-boundary annealer over pairs of labelled sphere triangulations (own code, short pilots).

Fixed template: weights w (1 or 2), capacity A, total W = k*A, odd set S.
Energy = #minimal heavy independent sets (w(I) > A, every one-vertex deletion has w <= A)
       + #tight independent sets (w(I) = A) meeting S in an odd number of vertices.
Energy 0  =>  every k-colouring would be a partition into tight sets, each meeting S evenly,
              contradicting |S| odd: chi > k  (and chi_f >= k).  [Theorem P, PARITY.md]
The union is biplanar by construction (split: T0 edges, T1 edges not in T0).
Every zero-energy state is re-verified from scratch, then by DRAT, by the caller.
"""
import json, math, random, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import emk


class Tri:
    """Sphere triangulation on 0..n-1: opposite-vertex map for each edge."""

    def __init__(self, n, rng):
        self.n = n
        # start from a stacked triangulation built by random face insertion
        faces = [(0, 1, 2), (0, 2, 1)]
        faces = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]
        for v in range(4, n):
            i = rng.randrange(len(faces))
            a, b, c = faces.pop(i)
            faces += [(a, b, v), (a, c, v), (b, c, v)]
        self.opp = {}
        for f in faces:
            for i in range(3):
                a, b = sorted((f[i], f[(i + 1) % 3]))
                c = f[(i + 2) % 3]
                self.opp.setdefault((a, b), []).append(c)
        assert all(len(v) == 2 for v in self.opp.values())
        assert len(self.opp) == 3 * n - 6

    def edges(self):
        return list(self.opp)

    def flip_target(self, e):
        c, d = self.opp[e]
        f = (min(c, d), max(c, d))
        if f in self.opp or c == d:
            return None
        return f

    def flip(self, e):
        a, b = e
        c, d = self.opp.pop(e)
        f = (min(c, d), max(c, d))
        def repl(x, y, old, new):
            k = (min(x, y), max(x, y))
            L = self.opp[k]
            L[L.index(old)] = new
        # triangles abc, abd -> acd, bcd
        repl(a, c, b, d); repl(b, c, a, d); repl(a, d, b, c); repl(b, d, a, c)
        self.opp[f] = [a, b]
        return f


class State:
    def __init__(self, n, w, A, S, seed, protect=(), lam=1):
        self.rng = random.Random(seed)
        self.protect = set(tuple(sorted(e)) for e in protect); self.lam = lam
        self.n, self.w, self.cap, self.S = n, w, A, S
        self.T = [Tri(n, self.rng), Tri(n, self.rng)]
        for t in self.T:
            for _ in range(10 * n):
                e = self.rng.choice(t.edges())
                if t.flip_target(e):
                    t.flip(e)
        perm = list(range(n)); self.rng.shuffle(perm)
        # relabel second layer randomly
        t = self.T[1]
        t.opp = {tuple(sorted((perm[a], perm[b]))): [perm[c] for c in v] for (a, b), v in t.opp.items()}
        self.mult = {}
        for t in self.T:
            for e in t.opp:
                self.mult[e] = self.mult.get(e, 0) + 1
        self.adj = [0] * n
        for (a, b) in self.mult:
            self.adj[a] |= 1 << b; self.adj[b] |= 1 << a
        self.Smask = sum(1 << v for v in S)
        self.E = self.full_energy() + self.lam * sum(1 for e in self.mult if e in self.protect)

    def bad_containing(self, u, v, adj=None):
        """#bad independent sets containing u and v (u,v assumed nonadjacent in adj)."""
        adj = adj or self.adj
        w, cap, Sm = self.w, self.cap, self.Smask
        full = (1 << self.n) - 1
        cnt = 0
        start = (1 << u) | (1 << v)
        cand0 = full & ~adj[u] & ~adj[v] & ~start
        wt0 = w[u] + w[v]

        def rec(I, wt, cand, minw):
            nonlocal cnt
            if wt > cap:
                if wt - minw <= cap:
                    cnt += 1
                return
            if wt == cap and bin(I & Sm).count("1") % 2 == 1:
                cnt += 1
            # extend with vertices of index > max in I outside {u,v} to avoid double counting
            c = cand
            while c:
                b = c & -c; x = b.bit_length() - 1; c ^= b
                rec(I | b, wt + w[x], cand & ~adj[x] & ~((b << 1) - 1), min(minw, w[x]))

        rec(start, wt0, cand0, min(w[u], w[v]))
        return cnt

    def full_energy(self):
        n, w, cap, Sm = self.n, self.w, self.cap, self.Smask
        full = (1 << n) - 1
        cnt = 0

        def rec(I, wt, cand, minw):
            nonlocal cnt
            if wt > cap:
                if wt - minw <= cap:
                    cnt += 1
                return
            if wt == cap and bin(I & Sm).count("1") % 2 == 1:
                cnt += 1
            c = cand
            while c:
                b = c & -c; x = b.bit_length() - 1; c ^= b
                rec(I | b, wt + w[x], cand & ~self.adj[x] & ~((b << 1) - 1), min(minw, w[x]))

        for v in range(n):
            b = 1 << v
            rec(b, w[v], full & ~self.adj[v] & ~((b << 1) - 1), w[v])
        return cnt

    def propose(self):
        li = self.rng.randrange(2)
        t = self.T[li]
        e = self.rng.choice(list(t.opp))
        f = t.flip_target(e)
        if f is None:
            return None
        d = 0
        removed = self.mult[e] == 1
        added = f not in self.mult
        if removed:
            # G1 = G0 - e: new independent sets contain both ends of e; then G2 = G1 + f kills the
            # independent sets of G1 containing both ends of f.
            x, y = e
            G1 = list(self.adj); G1[x] &= ~(1 << y); G1[y] &= ~(1 << x)
            d += self.bad_containing(x, y, G1)
            if added:
                a, b = f
                d -= self.bad_containing(a, b, G1)
        elif added:
            a, b = f
            d -= self.bad_containing(a, b, self.adj)
        if removed and e in self.protect:
            d -= self.lam
        if added and f in self.protect:
            d += self.lam
        return li, e, f, d, removed, added

    def apply(self, mv):
        li, e, f, d, removed, added = mv
        self.T[li].flip(e)
        self.mult[e] -= 1
        if self.mult[e] == 0:
            del self.mult[e]; x, y = e
            self.adj[x] &= ~(1 << y); self.adj[y] &= ~(1 << x)
        self.mult[f] = self.mult.get(f, 0) + 1
        a, b = f
        self.adj[a] |= 1 << b; self.adj[b] |= 1 << a
        self.E += d

    def layers(self):
        E0 = sorted(self.T[0].opp)
        E1 = sorted(set(self.T[1].opp) - set(E0))
        return E0, E1


def run(n, w, A, S, seed, seconds, T0=1.0, T1=0.05, period=20.0, log=None, protect=(), lam=1):
    st = State(n, w, A, S, seed, protect, lam)
    t0 = time.time(); it = 0; best = st.E; best_layers = st.layers()
    while time.time() - t0 < seconds:
        it += 1
        phase = ((time.time() - t0) % period) / period
        temp = T0 * (T1 / T0) ** phase
        mv = st.propose()
        if mv is None:
            continue
        if mv[3] <= 0 or st.rng.random() < math.exp(-mv[3] / temp):
            st.apply(mv)
            if st.E < best:
                best = st.E; best_layers = st.layers()
                if log:
                    log(f"  it {it} t {time.time()-t0:.1f}s E {st.E}")
                if st.E == 0:
                    break
    assert st.E == st.full_energy() + st.lam * sum(1 for e in st.mult if e in st.protect), "incremental energy drift"
    return best, best_layers, it


def template(H, L, Ssize=5, spec=None):
    """Vertices 0..H-1 heavy (weight 2), H..H+L-1 light (weight 1); S = first Ssize lights.

    With spec = "w1:c1,w2:c2,..." the weights are c1 copies of w1, then c2 copies of w2, ...
    (heaviest first) and S is the first Ssize vertices of the last (lightest) class."""
    if spec:
        w = []
        for part in spec.split(","):
            a, c = part.split(":"); w += [int(a)] * int(c)
        last = len(w) - int(spec.split(",")[-1].split(":")[1])
        return len(w), w, list(range(last, last + Ssize))
    w = [2] * H + [1] * L
    S = list(range(H, H + Ssize))
    return H + L, w, S


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--H", type=int, default=0)
    ap.add_argument("--L", type=int, default=0)
    ap.add_argument("--spec", default=None, help='weight classes "w:count,...", overrides --H/--L')
    ap.add_argument("--A", type=int, default=4)
    ap.add_argument("--S", type=int, default=5)
    ap.add_argument("--seeds", type=int, default=2)
    ap.add_argument("--seed0", type=int, default=0, help="first seed (seeds seed0 .. seed0+seeds-1)")
    ap.add_argument("--seconds", type=float, default=60)
    ap.add_argument("--out", default=None)
    ap.add_argument("--skeleton", default=None, help="JSON with 'protect' pairs (fractional colouring)")
    ap.add_argument("--lam", type=int, default=2)
    a = ap.parse_args()
    protect = json.loads(Path(a.skeleton).read_text())["protect"] if a.skeleton else ()
    n, w, S = template(a.H, a.L, a.S, a.spec)
    tag_hl = a.spec.replace(":", "x").replace(",", "_") if a.spec else f"{a.H}-{a.L}"
    W = sum(w)
    print(f"template n={n} W={W} A={a.A} k=W/A={W/a.A} S={S}", flush=True)
    results = []
    for s in range(a.seed0, a.seed0 + a.seeds):
        best, (E0, E1), it = run(n, w, a.A, S, s, a.seconds, log=lambda m: print(m, flush=True),
                                 protect=protect, lam=a.lam)
        print(f"seed {s}: best E {best} after {it} proposals", flush=True)
        results.append({"seed": s, "best": best, "E0": E0, "E1": E1, "iterations": it})
        if a.out:
            Path(a.out).mkdir(parents=True, exist_ok=True)
            tag = "hit" if best == 0 else "best"
            Path(a.out, f"{tag}-{tag_hl}-{s}.json").write_text(json.dumps(
                {"n": n, "weights": w, "A": a.A, "S": S, "E1": E0, "E2": E1,
                 "protected_nonedges": [list(e) for e in protect], "energy": best}))
    if a.out:
        Path(a.out).mkdir(parents=True, exist_ok=True)
        Path(a.out, f"summary-{tag_hl}-s{a.seed0}.json").write_text(json.dumps(
            [{k: r[k] for k in ("seed", "best", "iterations")} for r in results]))
