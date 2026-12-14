#pragma once
#define HAJOS_FOUR_NO_MAIN
#include "../2026-12-13-hajos-four/four.cpp"
#undef HAJOS_FOUR_NO_MAIN
#include <tuple>
#include <fstream>
// The right piece is the two cliques after cuts and the two bridges.
// Keep the four sites x,b,r,a even if either outer tail would be isolated.
struct Tail {
    G g;
    int x, b, r, a, c, s;
    Mask V, Z, e;
};
vector<Tail> rightCases;
bool repFixed(const G &g, initializer_list<int> sites) {
    Mask seen = 15;
    for (int x : sites) {
        if (x >= g.n || seen & bit(x))
            continue;
        Mask cls = x < 10 ? rangeMask(10) : ~rangeMask(10);
        EACH(i, rangeMask(x) & ~seen & cls) if (g.twins(i, x)) return false;
        seen |= bit(x);
    }
    return true;
}
enum class Case { Absent, TenIdentifications };
void buildR(Case mode) {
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
                        if (mode == Case::Absent) {
                            if ((e & ~V) && bc != e)
                                continue;
                        } else {
                            // At cost ten, f has to occur again in V and h=5.
                            if (!(V & bit(r)) || !(V & bit(a)) || popcount(V & Z) > 5)
                                continue;
                        }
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
