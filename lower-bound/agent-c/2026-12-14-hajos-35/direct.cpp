// Extra audit for the two-join local bounds. No symmetry reduction
// on the lost edges and no assumption on which clique supplies them.
#include "../2026-12-14-hajos-chain/ending.hpp"

vector<Mask> nines(const G &g) {
    vector<Mask> result;
    auto walk = [&](auto &&self, Mask rest, Mask sites, int need) -> void {
        if (!need) {
            result.push_back(sites);
            return;
        }
        while (popcount(rest) >= need) {
            Mask z = rest & -rest;
            rest ^= z;
            self(self, rest & g.a[lo(z)], sites | z, need - 1);
        }
    };
    walk(walk, g.all(), 0, 9);
    return result;
}

void cut(G &g, Mask e) { g.cut(lo(e), hi(e)); }

int main() {
    long long tested24 = 0, passed24 = 0, tested26 = 0;
    twoParents([&](const Node &P) {
        const G &h = P.g;
        if (h.n != 24 && h.n != 26)
            return;
        auto cliques = nines(h);
        vector<Mask> E;
        for (auto [i, j] : h.list())
            E.push_back(pairSet(i, j));
        if (h.n == 24) {
            for (Mask a : E)
                for (Mask b : E) {
                    if (a >= b)
                        continue;
                    bool hit = true;
                    for (Mask S : cliques)
                        if ((a & ~S) && (b & ~S)) {
                            hit = false;
                            break;
                        }
                    if (!hit)
                        continue;
                    ++tested24;
                    G g = h;
                    cut(g, a);
                    cut(g, b);
                    assert(!g.clique9(g.all()));
                    if (g.split() || k7trip(g))
                        continue;
                    Seals S;
                    if (!inner(P, g, a, b, S))
                        continue;
                    if (!insert(S, g, a, g.all()) || !insert(S, g, b, g.all()) ||
                        !coarsen(g, S, true))
                        continue;
                    ++passed24;
                    assert(!(a & b));
                    for (Mask extra : {a, b}) {
                        Mask mark = a ^ b ^ extra;
                        EACH(root, mark) EACH(v, g.all() & ~(extra | bit(root))) {
                            Mask four = extra | bit(root) | bit(v);
                            bool possible = true;
                            for (auto [gap, W] : S) {
                                if (gap == extra && (four & ~W))
                                    possible = false;
                                if (gap == mark && popcount(W & four) < 3)
                                    possible = false;
                            }
                            assert(!possible);
                        }
                    }
                }
        } else {
            // Every nonmatching triple contains two edges incident to x.
            // Any unhit nine-clique must contain both ends of the third.
            G F = first(P.t);
            EACH(x, h.all()) EACH(y, h.a[x]) EACH(z, h.a[x] & rangeMask(y)) {
                Mask a = pairSet(x, y), b = pairSet(x, z), avail = h.all();
                for (Mask S : cliques)
                    if ((a & ~S) && (b & ~S))
                        avail &= S;
                EACH(v, avail) EACH(w, avail & h.a[v] & rangeMask(v)) {
                    Mask c = pairSet(v, w);
                    if (c == a || c == b)
                        continue;
                    ++tested26;
                    G g = h;
                    cut(g, a);
                    cut(g, b);
                    cut(g, c);
                    assert(!g.clique9(g.all()));
                    if (g.split() || k7trip(g))
                        continue;
                    Seals S;
                    for (Mask loss : {a, b, c})
                        insert(S, g, loss, g.all());
                    if (!local(S, g))
                        continue;
                    vector<Mask> losses;
                    for (Mask gap : {a, b, c})
                        if (edge(F, gap))
                            losses.push_back(gap);
                    if (losses.empty())
                        continue;
                    if (losses.size() == 1 && (!insert(S, g, pairSet(P.x, P.b), F.all()) ||
                                               !insert(S, g, losses.front(), F.all())))
                        continue;
                    assert(!coarsen(g, S, true));
                }
            }
        }
    });
    assert(tested24 == 478714 && passed24 == 1578 && tested26 == 2379136);
    cerr << "Order 24 pairs hitting all nine-cliques: " << tested24
         << ", after filters: " << passed24 << "\n";
    cerr << "Order 26 nonmatching triple tests hitting all nine-cliques: " << tested26 << "\n";
}
