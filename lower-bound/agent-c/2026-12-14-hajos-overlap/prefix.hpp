#pragma once
#ifdef AUDIT_ORBITS
#include "audit.hpp"
#endif
// Enumerate unordered losses before assigning the roles xb, f, e.
// Use an explicit relabelling of U for the cache. Colour refinement is just
// an ordering heuristic. Acceptance compares all adjacencies and the marks.
struct Marked {
    G graph;
    vector<int> order;
};
map<string, Marked> seenU;
bool repeat(const G &g, int x, int b) {
    vector<int> order(g.n), color(g.n);
    iota(order.begin(), order.end(), 0);
    for (int v : order)
        color[v] = v == x ? 0 : v == b ? 1 : 2;
    for (int step = 0; step < 4; ++step) {
        array<array<int, 30>, 30> pattern{};
        for (int v : order) {
            pattern[v][0] = color[v];
            EACH(w, g.a[v])++ pattern[v][1 + color[w]];
        }
        stable_sort(order.begin(), order.end(),
                    [&](int i, int j) { return pattern[i] < pattern[j]; });
        int c = 0;
        for (int i = 0; i < g.n; ++i) {
            if (i && pattern[order[i]] != pattern[order[i - 1]])
                ++c;
            color[order[i]] = c;
        }
    }
    assert(x < 0 || (order[0] == x && order[1] == b));
    G sorted;
    sorted.n = g.n;
    for (int i = 0; i < g.n; i++)
        for (int j = 0; j < i; j++)
            if (g.has(order[i], order[j]))
                sorted.add(i, j);
    auto [it, fresh] = seenU.try_emplace(char(x < 0) + sorted.code(), Marked{g, order});
    if (fresh)
        return false;
    auto &[h, P] = it->second;
    assert(h.n == g.n);
    Mask used = 0;
    for (int i = 0; i < g.n; i++) {
        used |= bit(P[i]);
        for (int j = 0; j < g.n; j++)
            assert(g.has(order[i], order[j]) == h.has(P[i], P[j]));
    }
    assert(used == h.all());
    return true;
}
// For unordered deletions take edges in lexicographic order. All nine-cliques
// missed by the first two losses must contain both ends of the third.
vector<Mask> nineSets(const G &g) {
    vector<Mask> out;
    auto add = [&](Mask S) {
        out.push_back(S);
        return false;
    };
    g.sevens(g.all(), 0, 9, add);
    return out;
}
template <class Fn> void lost(Fn run) {
    twoParents([&](const Node &nd) {
        auto &[U, u, d, l, t, Y] = nd;
        if (U.n < minPrefix || U.n > maxPrefix || t < minT || t > maxT || U.has(0, 1) ||
            U.has(0, 2) || smaller(U))
            return;
        int minCost = 100;
        for (int j = 6; j <= 10; j++)
            for (int w = 6; w <= 10; w++) {
                int N = U.n + 20 - j - w;
                if (N >= lowN && N <= highN && j + w >= 16)
                    minCost = min(minCost, least(j) + least(w));
            }
        if (U.slack() + 3 < minCost)
            return;
        ++countBy["nodes"];
        if (repeat(U, -1, -1))
            return;
        ++countBy["different"];
        auto F = first(t);
        Mask before[30] = {}, group[30] = {};
        for (Mask cell : U.groups(U.all()))
            EACH(v, cell) {
                before[v] = rangeMask(v) & cell;
                group[v] = cell;
            }
        auto nines = nineSets(U);
        // Cache only the distinct labelled representatives of each directed
        // first loss. An equivalent marked U supplies all continuations.
        bool allowFirst[30][30] = {};
        EACH(x, U.all()) EACH(b, U.a[x]) {
            if (!F.has(x, b) && !(x == d && b == l))
                continue;
            if (!rep(U, {x, b}))
                continue;
            allowFirst[x][b] = !repeat(U, x, b);
            countBy["marked"]++;
            countBy["unique"] += allowFirst[x][b];
        }
        Mask cut[3];
#ifdef AUDIT_ORBITS
        OrbitAudit oa(U);
#endif
        auto assign = [&](const G &L, const Seals &seals) {
            // Try every role and orientation. Query the marked graph
            // cache at the earliest pair in the same two twin classes.
            for (int i = 0; i < 3; ++i)
                EACH(x, cut[i]) {
                    int b = lo(cut[i] ^ bit(x));
                    if (!F.has(x, b) && !(x == d && b == l))
                        continue;
                    for (int j = 0; j < 3; ++j)
                        if (i != j) {
                            Mask f = cut[j], e = cut[3 - i - j];
                            if (e & f)
                                continue;
                            EACH(r, f) {
                                int a = lo(f ^ bit(r));
                                int X = lo(group[x]);
                                int B = lo(group[b] & ~bit(X));
                                if (!allowFirst[X][B])
                                    continue;
                                run(L, x, b, r, a, e, nd, seals, true);
                            }
                        }
                }
        };
        auto rec = [&](auto &&self, int index, int from, int after, Mask used, Mask avail) -> void {
            EACH(p, avail & ~rangeMask(from)) {
                if (before[p] & ~used)
                    continue;
                EACH(q, U.a[p] & avail & ~rangeMask(p == from ? after : p + 1)) {
                    if (before[q] & ~(used | bit(p)))
                        continue;
                    Mask z = pairSet(p, q);
                    cut[index] = z;
                    if (index < 2) {
                        Mask next = avail;
                        if (index == 1)
                            for (Mask C : nines)
                                if (!touches(cut[0], C) && !touches(z, C))
                                    next &= C;
                        self(self, index + 1, p, q + 1, used | z, next);
                        continue;
                    }
                    if ((cut[0] & cut[1]) && (cut[1] & z) && (cut[0] & z))
                        continue;
#ifdef AUDIT_ORBITS
                    oa.visit(cut);
                    continue;
#endif
                    int gaps = 0;
                    Mask hole = 0;
                    for (Mask m : cut)
                        if (edge(F, m)) {
                            ++gaps;
                            hole = m;
                        }
                    if (!gaps)
                        continue;
                    ++countBy["triples"];
                    G L = U;
                    for (Mask m : cut)
                        L.cut(lo(m), hi(m));
                    if (L.split())
                        continue;
                    Seals S;
                    if (L.n >= 25)
                        for (Mask m : cut)
                            insert(S, L, m, L.all());
                    if (!local(S, L) || k7trip(L))
                        continue;
                    if (gaps == 1 &&
                        (!insert(S, L, pairSet(u, d), F.all()) || !insert(S, L, hole, F.all())))
                        continue;
                    if (!coarsen(L, S, true))
                        continue;
                    ++countBy["left"];
                    assign(L, S);
                }
            }
        };
        rec(rec, 0, 0, 1, 0, U.all());
#ifdef AUDIT_ORBITS
        oa.finish(U);
#endif
    });
}
