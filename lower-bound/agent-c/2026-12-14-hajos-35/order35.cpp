// Four binary joins and a biplanar edge deletion at order 35.
// Inherit the graph routines and fixed-site conventions of the earlier chain census.
#include "../2026-12-14-hajos-chain/ending.hpp"

void endings() {
    int r = 0, s = 1;
    Mask Z = rangeMask(10), e = pairSet(2, 3);
    for (Mask core = 0; core < 16; core++)
        for (int k = 0; k <= 6; k++) {
            int n = 20 - popcount(core) - k;
            Mask V = core | (rangeMask(k) << 4) | (rangeMask(n) ^ Z);
            assert(popcount(V) == 10);
            G m;
            m.n = n;
            m.clique(Z);
            m.clique(V);
            EACH(x, V) EACH(c, V ^ bit(x)) {
                if (!repFixed(m, {x, c}))
                    continue;
                Mask xc = pairSet(x, c), rs = pairSet(r, s);
                if (xc == e || (!(xc & ~Z) && xc != rs) || (!(rs & ~V) && rs != xc))
                    continue;
                for (int a = 10; a <= n; a++)
                    for (int b = 0; b <= n + (a == n); b++) {
                        if ((V & bit(b)) || !repFixed(m, {x, c, a, b}))
                            continue;
                        Mask xb = pairSet(x, b), f = pairSet(r, a), bc = pairSet(b, c);
                        if (xb == f || f == bc)
                            continue;
                        if ((f & ~V) || popcount(V & Z) > 6 || xc == f)
                            continue;
                        G g = m;
                        g.n = max({n, a + 1, b + 1});
                        g.cut(x, c);
                        g.cut(r, s);
                        g.cut(2, 3);
                        g.cut(r, a);
                        g.add(a, s);
                        if (bc != e)
                            g.add(b, c);
                        if (g.has(x, b) || g.has(x, c) || g.has(r, s) || g.has(r, a) || xb == e)
                            continue;
                        if (g.slack() < 0 || g.clique9(g.all()) || g.split() || k7trip(g))
                            continue;
                        Seals S;
                        if (!local(S, g) || !coarsen(g, S, true))
                            continue;
                        rightCases.push_back({g, x, b, r, a, c, s, V, Z, e});
                    }
            }
        }
}
template <class Fn> void trio(Fn fn) {
    // Costs two and three.
    twoParents([&](const Node &nd) {
        auto &[h, y, d, l, t, Y] = nd;
        if ((h.n != 26 && h.n != 25) || h.has(0, 1) || h.has(0, 2) || smaller(h))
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
                            countBy["large"]++;
                            fn(g, x, b, r, a, e, nd, S);
                        }
                    }
            }
    });
}
template <class Fn> void smallerPrefixes(Fn fn) {
    // U minus xb and e must be biplanar by restoration of f.
    prepare();
    countBy.clear();
    for (const auto &P : lefts) {
        const auto &[h, x, b, p, q, t] = P.a;
        if (h.n != 24 && h.n != 23)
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
                if (f & (e | bit(b)))
                    continue;
                G g = h;
                g.cut(r, a);
#ifndef AUDIT35
                Seals S;
                if (!local(S, g))
                    continue;
#endif
                countBy["small"]++;
                fn(g, x, b, r, a, e, nd, Seals{});
            }
    }
}
Mask lifted(Mask a, int *phi) {
    Mask m = 0;
    EACH(i, a) m |= bit(phi[i]);
    return m;
}
long long nmatch = 0, nbasic = 0;
void matchcheap(const G &g, int x, int b, int r, int a, Mask e, const Node &nd, const Seals &left) {
    for (int hlast = 5; hlast <= 6; hlast++) {
        int k = g.n - 15 - hlast;
        if (k < 3 || k > 6 || (g.n > 24 && k < 5))
            continue;
        for (auto &R : rightCases) {
            auto &[h, y, j, u, v, c, s, V, Z, m] = R;
            if (pairSet(y, c) == pairSet(u, v))
                continue;

            int n = popcount(V & Z);
            Mask spec = bit(y) | bit(j) | bit(u) | bit(v) | m;
            Mask must = spec;
            if (g.n >= 25 && hlast == 5)
                must |= V & Z;
            if (n > hlast)
                continue;
            if (popcount(must & V) > k || popcount(must & Z & ~V) > hlast - n)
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
                    if (popcount(O & V) != k || popcount(O & Z & ~V) != hlast - n)
                        return;
                    assert(g.n + h.n - popcount(O) == 35);
                    if (g.n >= 25 && popcount(O & Z) < 5)
                        return;
#ifndef AUDIT35
                    if (h.edges(O) < 6 * popcount(O) - 12 - g.slack() - h.slack())
                        return;
#endif
                    Mask dest = lifted(spec, f);
                    auto rec = [&](auto &&self, Mask rem, Mask free) -> void {
                        // Each remaining label can add at most one contact. Only
                        // apply a bridge test when the bridge actually survives.
                        Mask bound = O & ~rem;
                        for (auto [gap, W] : left) {
                            auto enough = [&](Mask K, int need) {
                                Mask on = K & O;
                                return popcount(lifted(on & bound, f) & W) + popcount(on & rem) >=
                                       need;
                            };
                            if (gap == e) {
                                if (!enough(Z ^ bit(u), 4) || !enough(Z ^ bit(s), 4))
                                    return;
                                if (popcount(W) == 9 && !enough(Z, 5))
                                    return;
                            }
                            if (gap == pairSet(r, a)) {
                                if (!enough(Z, 3))
                                    return;
                                if (m & ~V) {
                                    if (!enough(V ^ bit(y), 4) || !enough(V ^ bit(c), 4))
                                        return;
                                    if (popcount(W) == 9 && !enough(V, 5))
                                        return;
                                }
                            }
                            if (pairSet(j, c) != m && gap == pairSet(x, b) &&
                                !enough((m & ~V) ? V : (V | Z), 3))
                                return;
                        }
                        if (rem) {
#ifdef AUDIT35
                            int i = hi(rem);
#else
                            int i = lo(rem);
#endif
                            EACH(d, free) {
#ifndef AUDIT35
                                Mask unused = free & rangeMask(d);
                                bool seen = false;
                                EACH(vv, unused) if (g.twins(vv, d)) {
                                    seen = true;
                                    break;
                                }
                                if (seen)
                                    continue;
#endif
                                f[i] = d;
                                self(self, rem ^ bit(i), free ^ bit(d));
                            }
                            return;
                        }
                        ++nmatch;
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
                        ++nbasic;
                        assert(false && "unresolved order-35 candidate");
                    };
                    rec(rec, O & ~spec, g.all() & ~dest);
                };
#ifdef AUDIT35
                Mask available = h.all() & ~must;
                for (Mask p = available;; p = (p - 1) & available) {
                    if (popcount(p | must) == g.n + h.n - 35)
                        fill(p | must);
                    if (!p)
                        break;
                }
#else
                auto cells = h.groups((h.all() & ~must) & V & Z);
                for (Mask K : {V & ~Z, Z & ~V}) {
                    auto more = h.groups(K & ~must);
                    cells.insert(cells.end(), more.begin(), more.end());
                }
                if (g.n + h.n - 35 < popcount(must))
                    continue;
                subsets(cells, g.n + h.n - 35 - popcount(must), [&](Mask O) {
                    if (popcount(O | must) == g.n + h.n - 35)
                        fill(O | must);
                });
#endif
            }
        }
    }
}
int main() {
    endings();
    assert(rightCases.size() == 114);
    cerr << rightCases.size() << " right\n";
    smallerPrefixes(matchcheap);
    cerr << "Smaller prefixes, completed matches " << nmatch << "\n";
    assert(!nbasic && countBy["big"] == 628 && countBy["small"] == 37084);
#ifdef AUDIT35
    assert(nmatch == 709520);
#else
    assert(nmatch == 328);
#endif
    nmatch = 0;
    report();
    countBy.clear();
    trio(matchcheap);
    cerr << "Larger prefixes, completed matches " << nmatch << "\n";
    assert(!nbasic && countBy["large"] == 25264);
#ifdef AUDIT35
    assert(nmatch == 12851840);
#else
    assert(nmatch == 201208);
#endif
    report();
    cerr << "Order 35 excluded.\n";
}
