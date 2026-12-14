#pragma once
// Cross-check. Use the construction order. Partition by twins in decreasing
// label order and choose how many sites of each class to omit. The cost test
// uses the actual number of edges on retained sites, with a bound on the
// edges still available.
template <class Fn>
void retain(const G &g, Mask fixed, Mask required, Mask exclude, int k, int need, Fn fn) {
    if ((required & exclude) || popcount(required) > k)
        return;
    Mask pool = g.all() & ~(required | exclude);
    Mask parts[30];
    int n = 0;
    while (pool) {
        int i = hi(pool);
        Mask group = bit(i);
        if (!(fixed & bit(i)))
            EACH(j, pool & ~fixed)
        if (((g.a[i] ^ g.a[j]) & ~(bit(i) | bit(j))) == 0)
            group |= bit(j);
        pool ^= group;
        parts[n++] = group;
    }
    auto search = [&](auto &&self, int p, Mask keep, int omit, int edges) -> void {
        int used = popcount(keep), left = k - used;
        if (left < 0 || edges + left * used + left * (left - 1) / 2 < need)
            return;
        if (!left) {
            assert(edges == g.edges(keep));
            fn(keep);
            return;
        }
        if (p == n)
            return;
        Mask group = parts[p];
        if (omit >= popcount(group))
            self(self, p + 1, keep, omit - popcount(group), edges);
        while (group && left--) {
            int i = hi(group);
            group ^= bit(i);
            edges += popcount(keep & g.a[i]);
            keep |= bit(i);
            if (omit >= popcount(group))
                self(self, p + 1, keep, omit - popcount(group), edges);
        }
    };
    search(search, 0, required, g.n - popcount(exclude) - k, g.edges(required));
}
Mask tails(const G &g, Mask candidates, Mask fixed, int fresh) {
    Mask result = candidates;
    EACH(i, candidates & ~fixed)
    EACH(j, candidates & ~fixed)
    if (i < j && g.twins(i, j))
        result &= ~bit(i);
    if (fresh)
        result |= bit(g.n);
    return result;
}
bool keepSeals(const G &g, Seals &out, const Seals &ss) {
    for (auto [gap, W] : ss)
        if (edge(g, gap) || !insert(out, g, gap, W))
            return false;
    return true;
}
void forwardCheck(const G &L, int x, int b, int r, int a, Mask e, const Node &nd, const Seals &S,
                  bool) {
    const G &U = nd.g;
    int slack = L.slack();
    Mask f = pairSet(r, a), xb = pairSet(x, b), fixed = xb | f | e;
    prefixes++;
    for (int k = 10; k >= 6; k--) {
        int cost = 100;
        for (int h = 10; h >= 6; h--) {
            int N = U.n + 20 - k - h;
            if (domain(k, h) && lowN <= N && N <= highN)
                cost = min(cost, least(h));
        }
        if (least(k) + cost > slack)
            continue;
        for (bool both : {false, true}) {
            Mask required = bit(x) | (both ? f : e);
            int need = 44 - 6 * (10 - k) + cost - slack;
            retain(U, fixed, required, bit(b), k, need, [&](Mask old) {
                if (touches(f, old) != both)
                    return;
                Mask V = old | (rangeMask(U.n + 10 - k) ^ U.all());
                Mask poss = tails(U, old & ~(U.a[x] | bit(x)), fixed, 10 - k);
                EACH(c, poss) {
                    Mask bc = pairSet(b, c);
                    if (bc == f)
                        continue;
                    G A = U;
                    A.n += 10 - k;
                    A.cut(x, b);
                    A.clique(V);
                    A.cut(x, c);
                    A.add(b, c);
                    if (A.slack() + 2 < cost || restored(A, nd))
                        continue;
                    ++placed;
                    G T = A;
                    T.cut(r, a);
                    T.cut(lo(e), hi(e));
                    if (T.clique9(T.all()) || T.split())
                        continue;
                    Seals Tmarks;
                    if (!local(Tmarks, T) || !keepSeals(T, Tmarks, S) || k7trip(T))
                        continue;
                    if (!insert(Tmarks, T, f, T.all()) || !insert(Tmarks, T, e, T.all()))
                        continue;
                    ++viable;
                    Mask fix = fixed | bit(c);
                    for (int h = 10; h >= 6; h--) {
                        int N = A.n + 10 - h;
                        if (!domain(k, h) || N < lowN || N > highN || A.slack() + 2 < least(h))
                            continue;
                        int near = 44 - 6 * (10 - h) - (A.slack() + 2);
                        retain(A, fix, e | bit(r), bit(a), h, near, [&](Mask kept) {
                            Mask Z = kept | (rangeMask(N) ^ A.all());
                            Mask eligible = kept & ~(e | A.a[r] | bit(r));
                            EACH(s, tails(A, eligible, fix, 10 - h)) {
                                G H = A;
                                H.n = N;
                                H.cut(r, a);
                                H.clique(Z);
                                H.cut(r, s);
                                H.add(a, s);
                                if (H.slack() + 1 < 0)
                                    continue;
                                auto &cnt = stats[N][k][h];
                                ++cnt.priced;
                                cnt.bridgeLost += bc == e;
                                if (restored(H, nd) || H.has(x, b) || H.has(x, c) || H.has(r, a) ||
                                    H.has(r, s))
                                    continue;
                                ++cnt.formed;
                                G g = H;
                                g.cut(lo(e), hi(e));
                                if (g.clique9(g.all()) || g.split())
                                    continue;
                                ++cnt.basic;
                                Seals checks;
                                if (!local(checks, g) || !keepSeals(g, checks, Tmarks) || k7trip(g))
                                    continue;
                                Mask end = both ? V | Z : V;
                                Mask P = U.all() | Z;
                                if (!insert(checks, g, e, P) || !insert(checks, g, xb, P) ||
                                    !insert(checks, g, pairSet(x, c), end) ||
                                    !insert(checks, g, e, end))
                                    continue;
                                ++cnt.local;
                                if (H.clique9(H.all(), 10) || smaller(H) ||
                                    !coarsen(g, checks, true))
                                    continue;
                                ++cnt.remaining;
                                cout << g.code() << " " << x << " " << b << " " << r << " " << a
                                     << " " << e << " " << V << " " << Z << " " << c << " " << s
                                     << " " << k << " " << h << " " << nd.t << " " << nd.x << " "
                                     << nd.b << " " << nd.c << " " << nd.y << "\n";
                            }
                        });
                    }
                }
            });
        }
    }
}
