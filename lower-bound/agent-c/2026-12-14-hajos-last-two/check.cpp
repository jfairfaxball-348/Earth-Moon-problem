// An edge deletion in a four-join chain. Keep assertions enabled.
// Inherit the graph routines and fixed-site conventions of the earlier chain census.
#include "../2026-12-14-hajos-chain/ending.hpp"

int target, high;
int maxOverlap;
int maxK = 10;
bool shortSum = false;
bool wanted(int k, int h) { return !shortSum || (max(k, h) >= 9 && k + h <= 15); }
int minPrefix = 10, maxPrefix = 26;
// Minimum loss of Euler slack on adjoining a cut clique on k old sites.
int price(int k) {
    if (shortSum && k == 10)
        return 0;
    return 44 - k * (k - 1) / 2 - 6 * (10 - k);
}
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
                        if (popcount(V & Z) > maxOverlap || xc == f)
                            continue;
                        if ((f & ~V) && ((e & ~V) || popcount(V & Z) < 8))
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

template <class Fn> void triple(Fn fn) {
    // k >= 5. Compute the cheapest permitted pair of overlaps first.
    twoParents([&](const Node &nd) {
        auto &[h, y, d, l, t, Y] = nd;
        int need = 100;
        for (int m = 5; m <= maxOverlap; ++m) {
            for (int N = target; N <= high; N++) {
                int k = h.n + 20 - N - m;
                if (k >= 5 && k <= maxK && wanted(k, m))
                    need = min(need, price(m) + price(k));
            }
        }
        if (h.n > maxPrefix || h.n < minPrefix || h.n < target - 10 || h.slack() + 3 < need ||
            h.has(0, 1) || h.has(0, 2) || smaller(h))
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
                        if (xb == f || !rep(h, {x, b, r, a}))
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
                            // Every restoration is impossible at orders 25 and 26.
                            if (g.n >= 25)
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
                            fn(g, x, b, r, a, e, nd, S, true);
                        }
                    }
            }
    });
}

template <class Fn> void smallerPrefixes(Fn fn) {
    // k <= 4. At least one of f and e can be restored. Try both.
    prepare();
    countBy.clear();
    for (const auto &P : lefts) {
        const auto &[h, x, b, p, q, t] = P.a;
        if (h.n > 24 || h.n > maxPrefix || h.n < minPrefix || h.n < target - 12)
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
                if (f & e)
                    continue;
                G g = h;
                g.cut(r, a);

                Seals S;
                if (!local(S, g))
                    continue;
                countBy["small"]++;
                fn(g, x, b, r, a, e, nd, S, false);
                // Swap the two roles. The third loss is now unordered.
                if (r == v) {
                    fn(g, x, b, p, q, f, nd, S, false);
                    fn(g, x, b, q, p, f, nd, S, false);
                }
            }
    }
}
Mask lifted(Mask a, int *phi) {
    Mask m = 0;
    EACH(i, a) m |= bit(phi[i]);
    return m;
}

// Encode the equality pattern with respect to the four distinct ends of f,e.
int type(int x, int b, int r, int a, int p, int q) {
    auto index = [=](int i) { return i == r ? 1 : i == a ? 2 : i == p ? 3 : i == q ? 4 : 0; };
    return 5 * index(x) + index(b);
}
struct Entry {
    const Tail *tail;
    Mask O;
    int k, h, need, order;
};
vector<Entry> entries[27][25][2];

void assemble() {
    for (const Tail &R : rightCases) {
        auto &[D, x, b, r, a, c, s, V, Z, e] = R;
        int key = type(x, b, r, a, 2, 3);
        int t = popcount(V & Z);
        Mask spec = pairSet(x, b) | pairSet(r, a) | e;
        auto consider = [&](Mask part) {
            Mask O = part | spec;
            int k = popcount(O & V), h = t + popcount(O & Z & ~V);
            for (int order = target; order <= high; ++order) {
                int n = order - D.n + popcount(O);
                if (!wanted(k, h) || k < 3 || k > maxK || h < 5 || h > maxOverlap || n > 26 ||
                    (k < 5 && n > 24) || n < 10 || h > 41 - order)
                    continue;
                assert(n == order - 20 + k + h);
                if (n >= 25 && popcount(O & Z) < 5)
                    continue;
                int need = 6 * popcount(O) - 12 - D.slack() - D.edges(O);
                entries[n][key][k >= 5].push_back({&R, O, k, h, need, order});
            }
        };
#ifdef AUDIT
        Mask avail = D.all() & ~spec;
        for (Mask m = avail;; m = (m - 1) & avail) {
            consider(m);
            if (!m)
                break;
        }
#else
        vector<Mask> cells;
        for (Mask zone : {V & Z, V & ~Z, Z & ~V}) {
            auto more = D.groups(zone & ~spec);
            cells.insert(cells.end(), more.begin(), more.end());
        }
        subsets(cells, D.n, consider);
#endif
    }
}
long long nmatch = 0, nbasic = 0;
void alignPieces(const G &g, int x, int b, int r, int a, Mask e, const Node &nd, const Seals &left,
                 bool large) {
    int slack = g.slack();
    for (int p : {lo(e), hi(e)}) {
        int q = lo(e) + hi(e) - p;
        for (auto [tail, O, k, hlast, need, order] : entries[g.n][type(x, b, r, a, p, q)][large]) {
            // Sorted by the minimum slack required. Equality is allowed.
            if (slack < max(need, price(k) + price(hlast)))
                break;
            auto &[h, y, j, u, v, c, s, V, Z, m] = *tail;
            int f[40];
            f[y] = x;
            f[j] = b;
            f[u] = r;
            f[v] = a;
            f[2] = p;
            f[3] = q;
            Mask spec = pairSet(y, j) | pairSet(u, v) | m;
            Mask dest = pairSet(x, b) | pairSet(r, a) | e;
            bool fInV = !(pairSet(u, v) & ~V);
            auto rec = [&](auto &&self, Mask rem, Mask free, int budget) -> void {
                Mask bound = O & ~rem;
                for (auto [gap, W] : left) {
                    auto enough = [&](Mask K, int n) {
                        return popcount(lifted(K & bound, f) & W) + popcount(K & rem) >= n;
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
                        !enough(fInV && !(m & ~V) ? V | Z : V, 3))
                        return;
                }
                if (rem) {
#ifdef AUDIT
                    int i = hi(rem);
#else
                    int i = lo(rem);
                    Mask earlierRight = h.all() & ~rem & O & ~spec;
                    // For the denser orders also sort the images of interchangeable ending sites.
                    int after = -1;
                    if (order < 28)
                        EACH(other, earlierRight)
                    if (h.twins(i, other) && ((bit(i) & V) != 0) == ((bit(other) & V) != 0) &&
                        ((bit(i) & Z) != 0) == ((bit(other) & Z) != 0))
                        after = max(after, f[other]);
#endif
                    Mask links = h.a[i] & bound;
                    Mask sites = lifted(links, f);
                    EACH(d, free) {
                        int cost = popcount(sites & ~g.a[d]);
                        if (cost > budget)
                            continue;
#ifndef AUDIT
                        if (d <= after)
                            continue;
                        Mask earlier = free & rangeMask(d);
                        bool seen = false;
                        EACH(jj, earlier) if (g.twins(jj, d)) {
                            seen = true;
                            break;
                        }
                        if (seen)
                            continue;
#endif
                        f[i] = d;
                        self(self, rem ^ bit(i), free ^ bit(d), budget - cost);
                    }
                    return;
                }
                ++nmatch;
                int N = g.n;
                EACH(i, h.all() & ~O) f[i] = N++;
                assert(N == order);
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

                Seals T;
                if (!local(T, z))
                    return;
                countBy["local"]++;
                if (k7trip(z))
                    return;
                countBy["trip"]++;
                for (auto [gap, W] : left)
                    if (!insert(T, z, gap, W))
                        return;
                Mask vs = lifted(V, f), zs = lifted(Z, f);
                if (!insert(T, z, e, zs) || !insert(T, z, pairSet(r, f[s]), zs) ||
                    !insert(T, z, pairSet(r, a), g.all() | vs) || !insert(T, z, e, g.all() | vs))
                    return;
                Mask end = fInV ? vs | zs : vs;
                if (!insert(T, z, pairSet(x, f[c]), end) || !insert(T, z, e, end))
                    return;
                countBy["seal"]++;
                if (!coarsen(z, T, true))
                    return;
                countBy["coarse"]++;
                G full = z;
                full.add(p, q);
                if (full.clique9(full.all(), 10) || smaller(full))
                    return;
                countBy["unresolved"]++;
                cout << z.code() << " " << x << " " << b << " " << r << " " << a << " " << e << " "
                     << vs << " " << zs << " " << f[c] << " " << f[s] << " " << k << " " << hlast
                     << " " << nd.t << " " << nd.x << " " << nd.b << " " << nd.c << " " << nd.y
                     << endl;
            };
            // At most slack-need edges on O can fail to duplicate a prefix edge.
            int budget = slack - need;
            EACH(i, spec) budget -= popcount(lifted(h.a[i] & spec & rangeMask(i), f) & ~g.a[f[i]]);
            if (budget >= 0)
                rec(rec, O & ~spec, g.all() & ~dest, budget);
        }
    }
}

int minimum(const Entry &row) { return max(row.need, price(row.k) + price(row.h)); }

int main(int argc, char **argv) {
    if (argc != 4 && argc != 6) {
        cerr << "Usage: check small|large|bounded|sum FIRST LAST [FIRST_PREFIX LAST_PREFIX]\n";
        return 2;
    }
    string mode = argv[1];
    target = stoi(argv[2]);
    high = stoi(argv[3]);
    if (argc == 6) {
        minPrefix = stoi(argv[4]);
        maxPrefix = stoi(argv[5]);
    }
    assert(10 <= target && target <= high && high <= 34);
    assert(10 <= minPrefix && minPrefix <= maxPrefix && maxPrefix <= 26);
    assert(mode == "small" || mode == "large" || mode == "bounded" || mode == "sum");
    shortSum = mode == "sum";
    if (mode == "bounded")
        maxK = 8;
    maxOverlap = min(maxK, 41 - target);
    endings();
    assemble();
    for (auto &byOrder : entries)
        for (auto &byType : byOrder)
            for (auto &v : byType)
                sort(v.begin(), v.end(),
                     [](const Entry &a, const Entry &b) { return minimum(a) < minimum(b); });
    cerr << "Ending records " << rightCases.size() << "\n";
    if (mode == "small")
        smallerPrefixes(alignPieces);
    else
        triple(alignPieces);
    report();
    cerr << mode << " orders " << target << ".." << high << " prefixes " << minPrefix << ".."
         << maxPrefix << " matches " << nmatch << " after basic checks " << nbasic << " remaining "
         << countBy["unresolved"] << "\n";
    return countBy["unresolved"] ? 1 : 0;
}
