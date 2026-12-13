// The (two joins) + (one join) case. Keep assertions enabled.
#ifdef NDEBUG
#error "Enable assertions"
#endif
#define HAJOS_NO_MAIN
#include "../2026-12-13-hajos-parents/three.cpp"
#undef HAJOS_NO_MAIN

Mask pairSet(int i, int j) {
    assert(i != j);
    return bit(i) | bit(j);
}
int lo(Mask e) { return countr_zero(e); }
int hi(Mask e) { return 63 - countl_zero(e); }
bool edge(const G &g, Mask e) { return g.has(lo(e), hi(e)); }
struct Seal {
    Mask gap, sites;
};
using Seals = vector<Seal>;
bool insert(Seals &list, const G &g, Mask gap, Mask sites) {
    for (auto [other, T] : list) {
        int intersection = popcount(T & sites);
        if (gap == other) {
            if (intersection < 4)
                return false;
            if (T == sites)
                return true;
        } else if (intersection < 3 && (gap & other) && edge(g, gap ^ other))
            return false;
    }
    list.push_back({gap, sites});
    return true;
}
struct Frame {
    Mask e, f, V;
};
bool local(Seals &seals, const G &g) {
    vector<Frame> frames;
    EACH(x, g.all()) EACH(y, rangeMask(x) & ~g.a[x]) {
        Mask gap = pairSet(x, y), common = g.a[x] & g.a[y];
        auto visit = [&](Mask W) {
            if (!insert(seals, g, gap, W | gap))
                return true;
            EACH(v, common & ~W) {
                Mask hole = W & ~g.a[v];
                if (popcount(hole) != 1 || lo(hole) > v)
                    continue;
                Mask f = hole | bit(v);
                Mask M = W | gap | bit(v);
                for (auto [e, h, T] : frames)
                    if (e == gap) {
                        int k = popcount(T & M);
                        if (k < 8 || (f & h) || popcount(f & T) != 1 || popcount(h & M) != 1)
                            return true;
                        if (g.edges(T | M) != (k == 8 ? 59 : 51))
                            return true;
                    }
                frames.push_back({gap, f, M});
            }
            return false;
        };
        if (g.sevens(common, 0, 7, visit))
            return false;
    }
    for (auto [e, h, T] : frames) {
        for (auto [f, W] : seals)
            if (f == e && popcount(W) == 9 && popcount(T & W) < 5)
                return false;
        for (auto [f, k, V] : frames)
            if (e == f && T < V) {
                Mask core = T | V;
                for (auto [q, l, U] : frames) {
                    if (q == h && U != T)
                        return false;
                    if (q == k && U != V)
                        return false;
                    if (q == e && popcount(core | U) > 12)
                        return false;
                }
            }
    }
    return true;
}
// The one-hinge lemma allows this contraction in each layer at once.
G mergeXY(const G &g, int x, int y, Mask sites) {
    G m = g;
    m.a[x] |= m.a[y];
    EACH(i, m.a[y]) m.a[i] |= bit(x);
    EACH(i, g.all()) {
        if (sites & bit(i))
            m.a[i] &= sites;
        else
            m.a[i] = 0;
    }
    return m;
}
bool coarsen(const G &g, const Seals &S, bool detailed) {
    for (auto [gap, T] : S) {
        int x = lo(gap), y = hi(gap);
        Mask outside = g.all() & ~T;
        if (popcount(outside) < 7)
            continue;
        G m = mergeXY(g, x, y, outside | bit(x));
        EACH(z, T ^ gap) {
            Mask kept = outside | bit(x) | bit(z);
            m.a[z] = g.a[z] & outside;
            if (g.a[z] & gap)
                m.a[z] |= bit(x);
            EACH(i, m.a[z]) m.a[i] |= bit(z);
            if (m.edges(kept) > 6 * popcount(kept) - 12 || m.clique9(kept))
                return false;
            if (detailed) {
                Seals extra;
                if (m.split() || !local(extra, m))
                    return false;
            }
            EACH(i, m.a[z]) m.a[i] ^= bit(z);
            m.a[z] = 0;
        }
    }
    return true;
}
struct Node {
    G g;
    int x, b, c, t;
    Mask y;
};
template <class Func> void twoParents(Func consume) {
    for (int t = 0; t <= 7; t++) {
        G f = first(t);
        for (auto [u, v] : f.list())
            for (int x : {u, v}) {
                int b = u + v - x;
                if (!rep(f, {x, b}))
                    continue;
                for (int c = 0; c <= f.n; c++) {
                    if (c == x || c == b || f.has(x, c) || (c < f.n && !rep(f, {x, b, c})))
                        continue;
                    auto cells = f.groups(f.all() & ~(bit(x) | bit(b) | bit(c)));
                    subsets(cells, 8, [&](Mask reuse) {
                        G h = f;
                        h.n += 9 - (c < f.n) - popcount(reuse);
                        Mask y = bit(x) | bit(c) | reuse | (h.all() & ~f.all());
                        h.cut(x, b);
                        h.clique(y);
                        h.cut(x, c);
                        h.add(b, c);
                        assert(popcount(y) == 10 && !h.has(x, b) && !(y & bit(b)));
                        if (h.slack() + 3 < 0 || h.clique9(h.all(), 10))
                            return;
                        consume(Node{h, x, b, c, t, y});
                    });
                }
            }
    }
}
bool inner(const Node &nd, G &g, Mask mark, Mask e, Seals &S) {
    const auto &[h, x, b, c, t, y] = nd;
    auto f = first(t);
    vector<Mask> holes{pairSet(x, b)};
    for (Mask z : {mark, e})
        if (edge(f, z))
            holes.push_back(z);
    if (holes.size() <= 1)
        return false;
    if (holes.size() == 2) {
        for (Mask z : holes)
            if (!insert(S, g, z, f.all()))
                return false;
    }
    for (Mask v : {y, f.all()})
        if (g.edges(v) > 6 * popcount(v) - 12)
            return false;
    return local(S, g);
}
template <class Func> void twoArms(Func consume) {
    twoParents([&](const Node &nd) {
        const auto &h = nd.g;
        if (h.slack() + 2 < 0)
            return;
        auto edges = h.list();
        for (auto [i, j] : edges)
            for (int r : {i, j}) {
                int a = i + j - r;
                if (!rep(h, {r, a}))
                    continue;
                for (auto [p, q] : edges) {
                    Mask e = pairSet(p, q), mark = pairSet(i, j);
                    if (mark == e || !rep(h, {r, a, p, q}))
                        continue;
                    Mask w1 = nd.y ^ bit(nd.x), w2 = nd.y ^ bit(nd.c);
                    if (((e & ~w1) && (mark & ~w1)) || ((e & ~w2) && (mark & ~w2)))
                        continue;
                    G g = h;
                    g.cut(r, a);
                    g.cut(p, q);
                    if (g.clique9(g.all()))
                        continue;
                    countBy["hit"]++;
                    if (g.split())
                        continue;
                    countBy["split passed"]++;
                    Seals S;
                    if (!inner(nd, g, mark, e, S))
                        continue;
                    countBy["local passed"]++;
                    if (!coarsen(g, S, false))
                        continue;
                    countBy["fold"]++;
                    consume(Arm{g, r, a, p, q, nd.t}, nd, S);
                }
            }
    });
}
bool smaller(const G &g) {
    // A one-join subgraph consists of two K10 minus an edge
    // on incident gaps and the bridge closing their two tails.
    EACH(i, g.all()) {
        Mask seen = 0;
        EACH(j, g.all() & ~g.a[i] & ~bit(i)) {
            if (g.clique9(g.a[i] & g.a[j], 8)) {
                if (g.a[j] & seen)
                    return true;
                seen |= bit(j);
            }
        }
    }
    return false;
}
bool k7trip(const G &g) {
    auto hit = [&](Mask k) {
        Mask m = g.all();
        EACH(x, k) m &= g.a[x];
        return popcount(m) >= 3;
    };
    return g.sevens(g.all(), 0, 7, hit);
}
struct Pick {
    Arm a;
    Seals S;
    int x = -1, b = -1, c = -1;
    Mask y = 0;
};
vector<Pick> lefts, rights;
bool good(const Arm &side, Seals &s) {
    auto [g, r, a, p, q, t] = side;
    return insert(s, g, pairSet(r, a), g.all()) && insert(s, g, pairSet(p, q), g.all()) &&
           !k7trip(g) && coarsen(g, s, true);
}
void prepare() {
    for (auto arm : arms()) {
        assert(arm.g.slack() <= 6);
        Seals S;
        if (local(S, arm.g) && good(arm, S))
            rights.push_back({arm, S});
    }
    twoArms([&](Arm side, const Node &nd, Seals &S) {
        if (smaller(nd.g) || !good(side, S))
            return;
        lefts.push_back({side, S, nd.x, nd.b, nd.c, nd.y});
    });
    report();
    cerr << "left " << lefts.size() << " right " << rights.size() << "\n";
}
bool allow(const Pick &A, Mask W) {
    auto &[g, r, a, p, q, t] = A.a;
    for (auto [z, V] : A.S) {
        if (z == pairSet(p, q) && popcount(W & V) < 4)
            return false;
        if (z == pairSet(r, a) && !(bit(a) & pairSet(p, q)) && popcount(W & V) < 3)
            return false;
    }
    return true;
}
template <class Func> void selectPart(const vector<Pick> &arms, int maxd, Func visit) {
    for (const auto &side : arms) {
        auto &[g, r, a, p, q, t] = side.a;
        Mask base = bit(r) | bit(p) | bit(q);
        auto cells = g.groups(g.all() & ~base & ~bit(a));
        if (!(base & bit(a)))
            cells.push_back(bit(a));
        int d = g.slack();
        subsets(cells, 19 - popcount(base), [&](Mask add) {
            Mask s = base | add;
            int k = popcount(s);
            if (k < 4 || g.edges(s) < 6 * k - 12 - d - maxd || !allow(side, s))
                return;
            visit(side, Partial{side.a, s, d, g.edges(s)});
        });
    }
}
void pairUp(const Pick &left, const Pick &right, const Partial &L, const Partial &R, bool flip) {
    const auto &[g, r, a, p, q, t] = L.side;
    const auto &[h, y, b, u, v, w] = R.side;
    Mask P = L.S, T = R.S;
    const int k = popcount(P);
    const int need = 6 * k - 12 - L.slack - R.slack;
    if (min(L.induced, R.induced) < need)
        return;
    if (L.induced - R.induced > R.slack || R.induced - L.induced > L.slack)
        return;
    if ((r == p || r == q) != (y == u || y == v))
        return;
    // If both tails are private the bridge costs one new edge.
    if (!(T & bit(b)) && !(P & bit(a)) && L.induced < need + 1)
        return;
    int f[40], inv[40];
    fill_n(f, 40, -1);
    fill_n(inv, 40, -1);
    auto ok = [&](int i, int j) {
        if ((i == b && j == a) || (i == b && g.has(r, j)) || (j == a && h.has(y, i)))
            return false;
        if (f[i] >= 0 || inv[j] >= 0)
            return f[i] == j;
        f[i] = j;
        inv[j] = i;
        return true;
    };
    if (!ok(y, r) || !ok(u, flip ? q : p) || !ok(v, flip ? p : q))
        return;
    Mask lm = bit(r) | bit(p) | bit(q), rm = bit(y) | bit(u) | bit(v);
    auto dest = g.groups(P & ~lm & ~bit(a));
    if ((P & bit(a)) && !(lm & bit(a)))
        dest.push_back(bit(a));
    auto src = h.groups(T & ~rm & ~bit(b));
    if ((T & bit(b)) && !(rm & bit(b)))
        src.insert(src.begin(), bit(b));
    // Twins can be sorted by destination group. The first unused vertex
    // in that group always represents every still available destination.
    int prev[40];
    vector<int> order;
    for (auto s : src) {
        int last = -1;
        EACH(i, s) {
            prev[i] = last;
            order.push_back(i);
            last = i;
        }
    }
    // The cost is the number of right overlap edges missing on the left.
    // Bound it separately on the left, on the union and on the right.
#ifdef HAJOS_AUDIT
    int mismatch = R.induced - need;
#else
    int mismatch = min({L.slack, R.induced - need, R.induced - L.induced + R.slack});
#endif
    Mask used = 0;
    EACH(i, rm) {
        EACH(j, used) if (h.has(i, j) && !g.has(f[i], f[j]))-- mismatch;
        used |= bit(i);
    }
    auto rec = [&](auto &&self, int pos, Mask assigned, Mask taken, int budget,
                   int minGroup) -> void {
        if (budget < 0)
            return;
        if (pos == (int)order.size()) {
            assert(g.n + h.n - k <= 40);
            G out = g;
            EACH(i, h.all() & ~T) f[i] = out.n++;
            EACH(i, h.all()) EACH(j, h.a[i] & rangeMask(i)) out.add(f[i], f[j]);
#ifdef HAJOS_AUDIT
            // Compare both actual induced subgraphs before charging the bridge.
            Mask rightSites = P | (out.all() & ~g.all());
            if (out.edges(g.all()) > 6 * g.n - 12 || out.edges(rightSites) > 6 * h.n - 12)
                return;
#endif
            if ((bit(a) | bit(f[b])) != (bit(p) | bit(q)))
                out.add(a, f[b]);
            assert(!out.has(r, a) && !out.has(r, f[b]) && !out.has(p, q));
            countBy["mapped"]++;
            if (out.slack() < 0) {
                countBy["Euler"]++;
                return;
            }
            if (out.clique9(out.all())) {
                countBy["K9"]++;
                return;
            }
            if (out.split()) {
                countBy["frame"]++;
                return;
            }
            G full = out;
            full.add(p, q);
            if (full.clique9(full.all(), 10) || smaller(full)) {
                countBy["small"]++;
                return;
            }
            Seals S = left.S;
            for (auto [gap, U] : right.S) {
                Mask w = 0;
                EACH(i, U) w |= bit(f[i]);
                if (!insert(S, out, pairSet(f[lo(gap)], f[hi(gap)]), w)) {
                    countBy["seals"]++;
                    return;
                }
            }
            for (auto [gap, V] : S)
                if (edge(out, gap)) {
                    countBy["restored"]++;
                    return;
                }
            if (!local(S, out) || k7trip(out)) {
                countBy["seals"]++;
                return;
            }
            if (!coarsen(out, S, true)) {
                countBy["coarse"]++;
                return;
            }
            countBy["res"]++;
            cout << out.code() << " " << p << " " << q << " " << t << " " << w << " " << k;
            cout << " " << left.x << " " << left.b << " " << left.c << " " << left.y << " " << r
                 << " " << a << " " << f[b];
            EACH(i, h.all()) cout << " " << f[i];
            cout << "\n";
            return;
        }
        int i = order[pos];
        Mask adj = 0;
        EACH(x, assigned & h.a[i]) adj |= bit(f[x]);
        for (int z = prev[i] < 0 ? 0 : minGroup; z < (int)dest.size(); ++z) {
            Mask available = dest[z] & ~taken;
            if (!available)
                continue;
            int j = countr_zero(available);
            int cost = popcount(adj & ~g.a[j]);
            if (cost > budget || !ok(i, j))
                continue;
            self(self, pos + 1, assigned | bit(i), taken | bit(j), budget - cost, z);
            f[i] = inv[j] = -1;
        }
    };
    rec(rec, 0, rm, lm, mismatch, 0);
}
#ifndef HAJOS_FOUR_NO_MAIN
int main() {
    prepare();
    countBy.clear();
    vector<pair<const Pick *, Partial>> allR[20];
    selectPart(rights, 8, [&](const Pick &R, auto P) { allR[popcount(P.S)].push_back({&R, P}); });
    selectPart(lefts, 6, [&](const Pick &L, auto P) {
        assert(P.slack <= 8);
        for (auto &[R, Q] : allR[popcount(P.S)]) {
            pairUp(L, *R, P, Q, false);
            pairUp(L, *R, P, Q, true);
        }
    });
    report();
}
#endif
