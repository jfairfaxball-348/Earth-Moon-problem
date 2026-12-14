// Eliminate the two residual possibilities in COST.md.
#include "ending.hpp"
template <class Fn> void trio(Fn fn) {
    // Cost two. The three omitted edges are all sealed.
    twoParents([&](const Node &nd) {
        auto &[h, y, d, l, t, Y] = nd;
        if (h.n != 26 || h.has(0, 1) || h.has(0, 2) || smaller(h))
            return;
        auto F = first(t);
        auto edges = h.list();
        Mask L = F.all(), A = Y ^ bit(y), B = Y ^ bit(l);
        for (auto [v, w] : edges)
            for (int x : {v, w}) {
                int b = v + w - x;
                Mask xb = pairSet(x, b);
                if (!F.has(x, b) && !(x == d && b == l))
                    continue;
                if (!rep(h, {x, b}))
                    continue;
                for (auto [z, i] : edges)
                    for (int r : {z, i}) {
                        int a = z + i - r;
                        Mask f = pairSet(r, a);
                        if ((bit(b) & f) || !rep(h, {x, b, r, a}))
                            continue;
                        for (auto [p, q] : edges) {
                            Mask e = pairSet(p, q);
                            if (e == xb || (e & f) || !rep(h, {x, b, r, a, p, q}))
                                continue;
                            if (((e & ~A) && (f & ~A) && (xb & ~A)) ||
                                ((e & ~B) && (f & ~B) && (xb & ~B)))
                                continue;
                            if (!edge(F, e) && !edge(F, f) && !edge(F, xb))
                                continue;
                            countBy["test"]++;
                            G g = h;
                            g.cut(x, b);
                            g.cut(r, a);
                            g.cut(p, q);
                            if (g.clique9(g.all()))
                                continue;
                            countBy["clique"]++;
                            if (g.split())
                                continue;
                            Seals S;
                            for (auto m : {xb, f, e})
                                insert(S, g, m, g.all());
                            if (!local(S, g) || k7trip(g))
                                continue;
                            int gaps = edge(F, e) + edge(F, f) + edge(F, xb);
                            if (gaps == 1) {
                                if (!insert(S, g, pairSet(y, d), L))
                                    continue;
                                if (!insert(S, g, edge(F, e) ? e : (edge(F, f) ? f : xb), L))
                                    continue;
                            }
                            if (!coarsen(g, S, true))
                                continue;
                            countBy["cost2"]++;
                            fn(g, x, b, r, a, e, nd);
                        }
                    }
            }
    });
}
template <class Fn> void big(Fn fn) {
    // U minus xb and e must be biplanar by restoration of f.
    prepare();
    countBy.clear();
    for (const auto &P : lefts) {
        const auto &[h, x, b, p, q, t] = P.a;
        if (h.n != 24)
            continue;
        if (h.has(0, 1) || h.has(0, 2))
            continue;
        auto F = first(t);
        if (!F.has(x, b) && !(x == P.b && b == P.c))
            continue;
        Mask e = pairSet(p, q);
        G full = h;
        full.add(x, b);
        full.add(p, q);
        Node nd = {full, P.x, P.b, P.c, t, P.y};
        countBy["big"]++;
        for (auto [v, w] : h.list())
            for (int r : {v, w}) {
                int a = v + w - r;
                if (!rep(h, {x, b, p, q, r, a}))
                    continue;
                Mask f = pairSet(r, a);
                if (f & (e | bit(b) | bit(x)))
                    continue;
                G g = h;
                g.cut(r, a);
#ifndef HAJOS_COST_AUDIT
                Seals S;
                if (!local(S, g))
                    continue;
#endif
                countBy["second mark"]++;
                fn(g, x, b, r, a, e, nd);
            }
    }
}
Mask lifted(Mask a, int *phi) {
    Mask m = 0;
    EACH(i, a) m |= bit(phi[i]);
    return m;
}
void matchcheap(const G &g, int x, int b, int r, int a, Mask e, const Node &nd) {
    // The total order is 36 and the last join has five common sites.
    int k = g.n - 21;
    assert(k == 3 || k == 5);
    for (auto &R : rightCases) {
        auto &[h, y, j, u, v, c, s, V, Z, m] = R;
        if (pairSet(y, c) == pairSet(u, v))
            continue;

        int n = popcount(V & Z);
        Mask spec = bit(y) | bit(j) | bit(u) | bit(v) | m;
        Mask must = spec | (k == 5 ? (V & Z) : 0);
        if (popcount(must & V) > k || popcount(must & Z & ~V) > 5 - n)
            continue;
        for (int turn : {0, 1}) {
            int f[40], back[40];
            fill_n(f, 40, -1);
            fill_n(back, 40, -1);
            auto bind = [&](int i, int d) {
                if (f[i] >= 0 || back[d] >= 0)
                    return f[i] == d;
                f[i] = d;
                back[d] = i;
                return true;
            };
            if (!bind(y, x) || !bind(j, b) || !bind(u, r) || !bind(v, a) ||
                !bind(2, turn ? lo(e) : hi(e)) || !bind(3, turn ? hi(e) : lo(e)))
                continue;
            auto fill = [&](Mask O) {
                if (popcount(O & V) != k || popcount(O & Z & ~V) != 5 - n)
                    return;
                assert(g.n + h.n - popcount(O) == 36);
#ifndef HAJOS_COST_AUDIT
                if (h.edges(O) < 6 * popcount(O) - 12 - g.slack() - h.slack())
                    return;
#endif
                Mask dest = lifted(spec, f);
                auto rec = [&](auto &&self, Mask rem, Mask free) -> void {
                    if (rem) {
                        int i = lo(rem);
                        EACH(d, free) {
                            f[i] = d;
                            self(self, rem ^ bit(i), free ^ bit(d));
                        }
                        return;
                    }
                    countBy["reached"]++;
                    int N = g.n;
                    EACH(i, h.all() & ~O) f[i] = N++;
                    if (g.has(x, f[c]) || g.has(r, f[s]))
                        return;
                    G z = g;
                    z.n = N;
                    EACH(i, h.all()) EACH(t, h.a[i] & rangeMask(i)) z.add(f[i], f[t]);
                    if (z.slack() < 0 || z.has(0, 1) || z.has(0, 2) || z.has(nd.x, nd.b) ||
                        z.has(nd.x, nd.c))
                        return;
                    if (z.clique9(z.all()) || z.split())
                        return;
                    countBy["basic"]++;
                    Seals T;
                    if (!local(T, z) || k7trip(z))
                        return;
                    countBy["unresolved"]++;
                    cout << z.code() << " " << x << " " << b << " " << r << " " << a << " " << e
                         << " " << lifted(V, f) << " " << lifted(Z, f) << " " << f[c] << " " << f[s]
                         << "\n";
                };
                rec(rec, O & ~spec, g.all() & ~dest);
            };
#ifdef HAJOS_COST_AUDIT
            // Enumerate every submask of the unfixed sites without recursion.
            Mask avail = h.all() & ~must;
            for (Mask part = avail;; part = (part - 1) & avail) {
                if (popcount(part | must) == g.n + h.n - 36)
                    fill(part | must);
                if (!part)
                    break;
            }
#else
            auto choose = [&](auto &&self, Mask rem, Mask O) -> void {
                if (popcount(O) == g.n + h.n - 36) {
                    fill(O);
                    return;
                }
                while (rem) {
                    int i = lo(rem);
                    rem ^= bit(i);
                    self(self, rem, O | bit(i));
                }
            };
            choose(choose, h.all() & ~must, must);
#endif
        }
    }
}
int main() {
    buildR(Case::TenIdentifications);
    assert(rightCases.size() == 79);
    trio(matchcheap);
    report();
    assert(countBy["cost2"] == 1020 && !countBy["unresolved"]);
    countBy.clear();
    big(matchcheap);
    report();
    assert(countBy["second mark"] > 0 && !countBy["unresolved"]);
    cerr << "No surviving cost-ten chains.\n";
}
