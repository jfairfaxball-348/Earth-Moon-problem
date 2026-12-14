// Local cases for the identification bound. See README.md.
#include "../2026-12-14-hajos-chain/ending.hpp"

long long double24 = 0, triple26 = 0, triple18 = 0;

// A one-join graph with cost one. Check the small-support statement
// for every labelled triple of deletions.
void costOne() {
    G h = first(1);
    auto edges = h.list();
    int n = edges.size();
    for (int i = 0; i < n; ++i) {
        auto [a, b] = edges[i];
        for (int j = i + 1; j < n; ++j) {
            auto [c, d] = edges[j];
            for (int k = j + 1; k < n; ++k) {
                auto [p, q] = edges[k];
                G g = h;
                g.cut(a, b);
                g.cut(c, d);
                g.cut(p, q);
                if (g.clique9(g.all()) || g.split())
                    continue;
                Mask gaps[] = {pairSet(a, b), pairSet(c, d), pairSet(p, q)};
                Seals S;
                for (Mask gap : gaps)
                    insert(S, g, gap, g.all());
                if (!local(S, g) || !coarsen(g, S, true))
                    continue;
                ++triple18;
                assert(popcount(gaps[0] | gaps[1] | gaps[2]) >= 5);
                bool found = false;
                for (auto [hole, W] : S)
                    if (popcount(W) == 9) {
                        for (int t = 0; t < 3; ++t) {
                            Mask others = gaps[(t + 1) % 3] | gaps[(t + 2) % 3];
                            if (hole == gaps[t] && popcount(W & others) <= 1)
                                found = true;
                        }
                    }
                assert(found);
            }
        }
    }
    assert(triple18 == 33705);
    cerr << "Cost-one triples (labelled): " << triple18 << "\n";
}

// A two-join graph with cost four, after two deletions.
void costFour() {
    twoArms([](Arm side, const Node &, Seals &S) {
        auto &[g, x, b, p, q, t] = side;
        if (g.n != 24 || !good(side, S))
            return;
        ++double24;
        assert(!(pairSet(x, b) & pairSet(p, q)));
        // Four contacts with a second arm sealing pq and its own
        // mark, joined to b by the surviving bridge.
        Mask base = bit(x) | pairSet(p, q);
        Pick P{side, S};
        EACH(z, g.all() & ~base) assert(!allow(P, base | bit(z)));
    });
    assert(double24 == 44);
    cerr << "Cost-four two-join double deletions: " << double24 << "\n";
}

// A two-join graph with cost two, after three deletions.
// Distinguish and orient both of the first two losses. No ordering
// constraint between losses. The assertions need no stored catalogue.
void costTwo() {
    twoParents([](const Node &node) {
        auto &[h, u, v, w, t, Y] = node;
        if (h.n != 26)
            return;
        auto E = h.list();
        G F = first(t);
        for (auto [j, k] : E)
            for (int x : {j, k}) {
                int b = j + k - x;
                if (!rep(h, {x, b}))
                    continue;
                Mask m = pairSet(x, b);
                for (auto [l, z] : E)
                    for (int r : {l, z}) {
                        int a = l + z - r;
                        Mask f = pairSet(r, a);
                        if (f == m || !rep(h, {x, b, r, a}))
                            continue;
                        for (auto [p, q] : E) {
                            Mask e = pairSet(p, q);
                            if (e == m || e == f || !rep(h, {x, b, r, a, p, q}))
                                continue;
                            G g = h;
                            g.cut(x, b);
                            g.cut(r, a);
                            g.cut(p, q);
                            if (g.clique9(g.all()) || g.split())
                                continue;
                            Seals S;
                            for (Mask gap : {m, f, e})
                                insert(S, g, gap, g.all());
                            if (!local(S, g) || k7trip(g))
                                continue;
                            int lost = edge(F, m) + edge(F, f) + edge(F, e);
                            if (!lost)
                                continue;
                            if (lost == 1) {
                                Mask other = edge(F, m) ? m : (edge(F, f) ? f : e);
                                if (!insert(S, g, pairSet(u, v), F.all()) ||
                                    !insert(S, g, other, F.all()))
                                    continue;
                            }
                            if (!coarsen(g, S, true))
                                continue;
                            ++triple26;
                            assert(popcount(f | m | e) == 6);
                        }
                    }
            }
    });
    assert(triple26 == 1510);
    cerr << "Cost-two two-join triple deletions: " << triple26 << "\n";
}

// Cost three at a join of two pure one-join parents. Both lose
// their mark and two extras. The shared extra is pq, the third
// loss is vw, and the four-site intersection contains x,p,q.
struct R3 {
    G g;
    int x, b, p, q;
    Mask k;
    Seals S;
};
void pairing() {
    G F = first(0);
    auto E = F.list();
    vector<R3> rec;
    for (auto [i, j] : E)
        for (int x : {i, j}) {
            int b = i + j - x;
            if (!rep(F, {x, b}))
                continue;
            Mask m = pairSet(x, b);
            for (auto [p, q] : E) {
                Mask e = pairSet(p, q);
                if (!rep(F, {x, b, p, q}) || (m & e))
                    continue;
                for (auto [v, w] : E) {
                    Mask d = pairSet(v, w);
                    if (!rep(F, {x, b, p, q, v, w}) || ((m | e) & d))
                        continue;
                    G g = F;
                    g.cut(x, b);
                    g.cut(p, q);
                    g.cut(v, w);
                    if (g.clique9(g.all()) || g.split())
                        continue;
                    Seals S;
                    for (auto t : {m, e, d})
                        insert(S, g, t, g.all());
                    if (!local(S, g) || !coarsen(g, S, true))
                        continue;
                    Mask T = bit(x) | e;
                    EACH(a, g.all() & ~T) {
                        Mask t = T | bit(a);
                        bool ok = true;
                        for (auto [gap, ns] : S) {
                            if (gap == m && popcount(ns & t) < 3)
                                ok = false;
                            if (gap == e && (t & ~ns))
                                ok = false;
                        }
                        if (ok)
                            rec.push_back({g, x, b, p, q, t, S});
                    }
                }
            }
        }
    assert(rec.size() == 108);
    cerr << "Paired arms: " << rec.size() << "\n";
    countBy.clear();
    for (auto &A : rec)
        for (auto &B : rec)
            for (int z = 0; z < 2; z++) {
                int f[40];
                f[B.x] = A.x;
                f[B.p] = z ? A.p : A.q;
                f[B.q] = z ? A.q : A.p;
                f[lo(B.k & ~(bit(B.x) | pairSet(B.p, B.q)))] =
                    lo(A.k & ~(bit(A.x) | pairSet(A.p, A.q)));
                // Lift the entire second arm and identify the four common sites.
                G g = A.g;
                EACH(i, B.g.all() & ~B.k) f[i] = g.n++;
                for (auto [x, y] : B.g.list())
                    g.add(f[x], f[y]);
                if (A.b == f[B.b])
                    continue;
                g.add(A.b, f[B.b]);
                if (g.has(A.x, A.b) || g.has(A.x, f[B.b]) || g.has(A.p, A.q))
                    continue;
                countBy["joined"]++;
                if (g.clique9(g.all()) || g.split())
                    continue;
                Seals S = A.S;
                bool ok = true;
                for (auto [gap, W] : B.S) {
                    Mask Y = 0;
                    EACH(i, W) Y |= bit(f[i]);
                    if (!insert(S, g, pairSet(f[lo(gap)], f[hi(gap)]), Y))
                        ok = false;
                }
                if (!ok || !local(S, g))
                    continue;
                countBy["local"]++;
                if (!coarsen(g, S, true))
                    continue;
                assert(false && "unresolved paired arms");
            }
    assert(countBy["joined"] == 21240);
    report();
}

// Cost three with a pure two-join child that loses four edges.
// Its sibling is a leaf whose losses are xc, pq, pr.

void pureChain() {
    countBy.clear();
    twoParents([&](const Node &nd) {
        auto &F = nd.g;
        if (F.n != 28)
            return;
        auto E = F.list();
        for (auto [i, j] : E)
            for (int x : {i, j}) {
                int b = i + j - x;
                if (!rep(F, {x, b}))
                    continue;
                Mask m = pairSet(x, b);
                EACH(p, F.all() & ~bit(x)) {
                    if (!rep(F, {x, b, p}))
                        continue;
                    EACH(q, F.a[p] & ~bit(x)) {
                        if (!rep(F, {x, b, p, q}))
                            continue;
                        EACH(r, F.a[p] & ~(bit(x) | rangeMask(q + 1))) {
                            if (!rep(F, {x, b, p, q, r}))
                                continue;
                            Mask e = pairSet(p, q), f = pairSet(p, r), K = e | f | bit(x);
                            if (bit(b) & K)
                                continue;
                            for (auto [v, w] : E) {
                                Mask d = pairSet(v, w);
                                if (!rep(F, {x, b, p, q, r, v, w}) || d == m || d == e || d == f)
                                    continue;
                                if (popcount(e | f | m | d) < 6)
                                    continue;
                                G g = F;
                                g.cut(x, b);
                                g.cut(p, q);
                                g.cut(p, r);
                                g.cut(v, w);
                                if (g.clique9(g.all()) || g.split())
                                    continue;
                                countBy["try"]++;
                                Seals S;
                                for (auto t : {m, e, f, d})
                                    insert(S, g, t, g.all());
                                if (!local(S, g) || !coarsen(g, S, true))
                                    continue;
                                assert(false && "unresolved pure two-join prefix");
                            }
                        }
                    }
                }
            }
    });
    assert(countBy["try"] == 2340);
    report();
}
int main() {
    costOne();
    costFour();
    costTwo();
    pairing();
    pureChain();
    cerr << "All local tests passed.\n";
}
