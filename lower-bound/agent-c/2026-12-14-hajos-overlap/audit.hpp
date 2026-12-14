#pragma once
// Audit the two levels of prefix symmetry independently of a split verdict.
#include <set>
using Seed = tuple<int, int, int, int, Mask>;
Count labelledSeeds = 0, labelledTriples = 0, orbits = 0;
Mask cellOf(const G &g, int v) {
    Mask C = 0;
    EACH(w, g.all()) if (g.twins(v, w)) {
        // Directly verify each transposition as an automorphism.
        auto sw = [=](int j) { return j == v ? w : j == w ? v : j; };
        EACH(i, g.all()) EACH(j, g.all()) assert(g.has(i, j) == g.has(sw(i), sw(j)));
        C |= bit(w);
    }
    return C;
}
void auditSeeds() {
    set<Seed> actual, expected;
    twoParents([&](const Node &nd) {
        auto &[U, u, d, l, t, Y] = nd;
        actual.insert({t, u, d, l, Y});
    });
    for (int t = 0; t <= 7; t++) {
        G F = first(t);
        Mask cell[30];
        EACH(v, F.all()) cell[v] = cellOf(F, v);
        cell[F.n] = bit(F.n);
        set<array<int, 3>> fixed;
        // Try every labelled ordered mark and additional terminal, even
        // those removed by symmetry. Map them to the first free twins.
        EACH(x, F.all()) EACH(b, F.a[x]) EACH(c, rangeMask(F.n + 1) & ~(F.a[x] | bit(x))) {
            int u = lo(cell[x]), d = lo(cell[b] & ~bit(u)), l = lo(cell[c] & ~(bit(u) | bit(d)));
            fixed.insert({u, d, l});
        }
        for (auto [u, d, l] : fixed) {
            Mask avail = F.all() & ~(bit(u) | bit(d) | bit(l));
            set<Mask> reduced;
            for (Mask old = avail;; old = (old - 1) & avail) {
                if (popcount(old) <= 8) {
                    ++labelledSeeds;
                    Mask normal = 0;
                    EACH(i, old) normal |= bit(lo(cell[i] & avail & ~normal));
                    reduced.insert(normal);
                }
                if (!old)
                    break;
            }
            for (Mask old : reduced) {
                G h = F;
                h.n += 8 - popcount(old) + (l == F.n);
                Mask Y = old | bit(u) | bit(l) | (h.all() ^ F.all());
                h.cut(u, d);
                EACH(i, Y)
                EACH(j, Y & rangeMask(i)) if (pairSet(i, j) != pairSet(u, l)) h.add(i, j);
                h.add(d, l);
                if (h.slack() >= -3 && !h.clique9(h.all(), 10))
                    expected.insert({t, u, d, l, Y});
            }
        }
    }
    assert(actual == expected);
    cerr << "subsets " << labelledSeeds << " admissible seeds " << actual.size() << "\n";
}
struct OrbitAudit {
    using Key = array<int, 6>;
    set<Key> seen;
    Mask classes[30] = {};
    Count mass = 0;
    OrbitAudit(const G &U) { EACH(v, U.all()) classes[v] = cellOf(U, v); }
    // Record the class and incidence pattern of each used vertex, up to
    // permuting the three edges. Equal patterns within a class are twins.
    void visit(const Mask (&E)[3]) {
        int used[30] = {};
        Mask sites = E[0] | E[1] | E[2];
        Count size = 1;
        EACH(v, sites) size *= popcount(classes[v]) - used[lo(classes[v])]++;
        Key best;
        best.fill(1000);
        array<int, 3> p = {0, 1, 2};
        int mult = 0;
        do {
            Key key{};
            int n = 0;
            EACH(i, sites) {
                int z = 8 * lo(classes[i]);
                for (int j = 0; j < 3; j++)
                    if (E[p[j]] & bit(i))
                        z += 1 << j;
                key[n++] = z;
            }
            sort(key.begin(), key.end());
            if (key < best) {
                best = key;
                mult = 0;
            }
            mult += key == best;
        } while (next_permutation(p.begin(), p.end()));
        if (!seen.insert(best).second)
            return;
        int divisor = mult;
        for (int j = 1; j < 6; j++)
            if (best[j] && best[j] == best[j - 1])
                divisor *= 2;
        assert(size % divisor == 0);
        mass += size / divisor;
        ++orbits;
    }
    void finish(const G &U) {
        // No symmetry at all. Test each labelled triple for covering
        // all 9-cliques and having at least one disjoint pair.
        vector<Mask> edges;
        for (auto [u, v] : U.list())
            edges.push_back(pairSet(u, v));
        vector<Mask> bodies;
        auto walk = [&](auto &&self, Mask used, Mask more) -> void {
            if (popcount(used) == 9) {
                bodies.push_back(used);
                return;
            }
            while (popcount(used) + popcount(more) >= 9) {
                int v = hi(more);
                more ^= bit(v);
                self(self, used | bit(v), more & U.a[v]);
            }
        };
        walk(walk, 0, U.all());
        Count raw = 0;
        for (int i = 0; i < (int)edges.size(); i++)
            for (int j = 0; j < i; j++)
                for (int k = 0; k < j; k++) {
                    Mask a = edges[i], b = edges[j], c = edges[k];
                    if ((a & b) && (a & c) && (b & c))
                        continue;
                    bool ok = true;
                    for (Mask T : bodies)
                        if ((a & ~T) && (b & ~T) && (c & ~T)) {
                            ok = false;
                            break;
                        }
                    raw += ok;
                }
        assert(raw == mass);
        labelledTriples += raw;
    }
};
