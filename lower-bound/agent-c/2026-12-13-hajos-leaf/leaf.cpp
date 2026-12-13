// Shared outer leaf on the two one-join sides. See README.md for coverage.
#define HAJOS_FOUR_NO_MAIN
#include "../2026-12-13-hajos-four/four.cpp"
#undef HAJOS_FOUR_NO_MAIN
#include <fstream>
#include <tuple>

void add(G &g, Mask e) { g.add(lo(e), hi(e)); }
int pos(int i, int a, int r, int s, Mask e, Mask Z) {
    return i == a ? 0 : i == r ? 1 : i == s ? 2 : (e & bit(i)) ? 3 : (Z & bit(i)) ? 4 : 5;
}
struct Part {
    G g;
    int t, x, b, r, a, s;
    Mask e, Z;
};
template <class Func> void halves(Func accept) {
    for (int t = 0; t <= 7; t++) {
        G f = first(t);
        if (f.slack() + 3 < 0)
            continue;
        auto edges = f.list();
        for (auto [i, j] : edges)
            for (int r : {i, j}) {
                int a = i + j - r;
                if (!rep(f, {r, a}))
                    continue;
                for (int s = 0; s <= f.n; s++) {
                    if (s == a || s == r || (s < f.n && !rep(f, {r, a, s})))
                        continue;
                    Mask main = bit(a) | bit(r) | bit(s);
                    auto groups = f.groups(f.all() & ~main);
                    subsets(groups, 8, [&](Mask reuse) {
                        G h = f;
                        h.n += 9 - (s < f.n) - popcount(reuse);
                        Mask Z = bit(r) | bit(s) | reuse | (h.all() & ~f.all());
                        h.cut(r, a);
                        h.clique(Z);
                        h.cut(r, s);
                        h.add(a, s);
                        if (h.slack() + 2 < 0 || h.has(0, 1) || h.has(0, 2))
                            return;
                        auto oldrep = [&](Mask used, int v) {
                            Mask scope = v < f.n ? f.all() : (h.all() & ~f.all());
                            scope &= (bit(v) & Z) ? Z : ~Z;
                            EACH(z, scope & rangeMask(v) & ~used)
                            if (v >= f.n || f.twins(v, z)) return false;
                            return true;
                        };
                        for (auto [l, k] : edges)
                            for (int x : {l, k}) {
                                int b = l + k - x;
                                Mask mark = pairSet(x, b);
                                if (mark == pairSet(r, a) || mark == pairSet(a, s))
                                    continue;
                                if (f.has(r, s) ? mark != pairSet(r, s) : !(mark & ~Z))
                                    continue;
                                if (!(main & bit(x)) && !oldrep(main, x))
                                    continue;
                                if (!(main & bit(b)) && !oldrep(main | bit(x), b))
                                    continue;
                                G w = h;
                                w.cut(x, b);
                                if (w.slack() + 1 < 0)
                                    continue;
                                Mask P = Z & ~main;
                                EACH(q, P) EACH(p, P & rangeMask(q)) {
                                    if (!(mark & bit(p)) && !oldrep(main | mark, p))
                                        continue;
                                    if (!(mark & bit(q)) && !oldrep(main | mark | bit(p), q))
                                        continue;
                                    Mask e = pairSet(p, q);
                                    G g = w;
                                    g.cut(p, q);
                                    if (g.clique9(g.all()))
                                        continue;
                                    countBy["hit"]++;
                                    if (g.split())
                                        continue;
                                    Seals S;
                                    if (!local(S, g) || k7trip(g))
                                        continue;
                                    if (!edge(f, e)) {
                                        if (!insert(S, g, mark, f.all()) ||
                                            !insert(S, g, pairSet(r, a), f.all()))
                                            continue;
                                    }
                                    if (!insert(S, g, mark, g.all()) || !insert(S, g, e, g.all()))
                                        continue;
                                    if (!coarsen(g, S, false))
                                        continue;
                                    accept(Part{g, t, x, b, r, a, s, e, Z});
                                }
                            }
                    });
                }
            }
    }
}

using Cases = vector<Part>;
Cases A;
vector<bool> small, holds;
vector<Seals> facts;
void keep(const Part &p) {
    auto [g, t, x, b, r, a, s, e, Z] = p;
    G full = g;
    full.add(x, b);
    add(full, e);
    // When the inner bridge survives the outer cut, both duplicated sides
    // must resist shortening. When it is cut, the tail must belong to f.
    bool sm = full.clique9(full.all(), 10) || smaller(full);
    if (sm && !(pairSet(r, a) & bit(b)))
        return;
    countBy["large"]++;
    Seals S;
    auto f = first(t);
    if (!edge(f, e)) {
        insert(S, g, pairSet(x, b), f.all());
        insert(S, g, pairSet(r, a), f.all());
    }
    bool ok = local(S, g);
    assert(ok);
    if (!coarsen(g, S, true))
        return;
    small.push_back(sm);
    holds.push_back(edge(f, e));
    S.push_back({e, g.all()});
    S.push_back({pairSet(x, b), g.all()});
    facts.push_back(S);
    countBy["detailed"]++;
    assert(g.slack() >= 0 && g.slack() <= 11);
    A.push_back(p);
}
struct Set {
    int i;
    Mask O;
    int k, d, miss;
};
template <class Func> void pieces(const Cases &L, Func cb) {
    for (int i = 0; i < (int)L.size(); i++) {
        auto [g, t, x, b, r, a, s, e, Z] = L[i];
        Mask B = Z | bit(a) | bit(x);
        auto cells = g.groups(g.all() & ~B & ~bit(b));
        if (!(B & bit(b)))
            cells.push_back(bit(b));
        subsets(cells, 30, [&](Mask M) {
            Mask O = M | B;
            int k = popcount(O), slack = g.slack();
            int miss = 6 * k - 12 - g.edges(O);
            if (miss < 0 || miss > slack + 11)
                return;
            cb(Set{i, O, k, slack, miss});
        });
    }
}

Mask moveSet(Mask z, const int *f) {
    Mask m = 0;
    EACH(i, z) m |= bit(f[i]);
    return m;
}
struct Cell {
    int i;
    bool zone, tail;
    int prev;
};
long long tries = 0;
bool pruned(const Set &L, const Set &R) {
    return L.miss > L.d + R.d || R.miss > L.d + R.d || R.miss - L.miss > R.d ||
           L.miss - R.miss > L.d;
}
template <class Func>
void glue(const Part &u, const Part &v, const Set &L, const Set &R, bool flip, bool single,
          Func done) {
    const auto &[g, t, x, b, r, a, s, e, Z] = u;
    const auto &[h, w, y, c, j, l, m, o, Y] = v;
    // Right labels map injectively to left labels on the proposed intersection.
    Mask fgap = pairSet(r, a);
    bool special = single || ((fgap & bit(b)) && (pairSet(j, l) & bit(c)));
    int f[40], inv[40];
    fill_n(f, 40, -1);
    fill_n(inv, 40, -1);
    Mask destset = 0, srcset = 0;
    auto bind = [&](int i, int d) {
        if ((i == c && d == b) || (i == c && g.has(x, d)) || (d == b && h.has(y, i)))
            return false;
        if (f[i] >= 0 || inv[d] >= 0)
            return f[i] == d;
        f[i] = d;
        inv[d] = i;
        destset |= bit(d);
        srcset |= bit(i);
        return true;
    };
    if (single) {
        if (!bind(c, lo(fgap ^ bit(b))))
            return;
    } else {
        if (!bind(j, r) || !bind(l, a) || !bind(m, s))
            return;
    }
    if (!bind(y, x) || !bind(lo(o), flip ? hi(e) : lo(e)) || !bind(hi(o), flip ? lo(e) : hi(e)))
        return;
#ifdef HAJOS_LEAF_AUDIT
    int budget = L.d + R.d - R.miss;
#else
    // Pay for edges present only on the right. Count both induced sides and the union.
    int budget = min({L.d, L.d + R.d - R.miss, R.d + L.miss - R.miss});
#endif
    Mask assigned = 0;
    EACH(i, srcset) {
        int d = f[i];
#ifndef HAJOS_LEAF_AUDIT
        if (popcount(h.a[i] & R.O) > popcount(g.a[d] & L.O) + budget)
            return;
#endif
        EACH(jj, h.a[i] & assigned) if (!g.has(d, f[jj])) budget--;
        assigned |= bit(i);
    }
    if (budget < 0)
        return;
    Mask T = L.O & ~destset, P = R.O & ~srcset;
    if (!single && popcount(T & Z) != popcount(P & Y))
        return;
    Mask zL = single ? 0 : Z, zR = single ? 0 : Y;
    vector<Mask> out, src;
    auto parts = [](vector<Mask> &C, const G &m, Mask sub, Mask zone, int tail) {
        if (sub & bit(tail))
            C.push_back(bit(tail));
        for (auto K : {sub & ~zone, sub & zone}) {
            for (auto W : m.groups(K & ~bit(tail)))
                C.push_back(W);
        }
    };
    parts(out, g, T, zL, b);
    parts(src, h, P, zR, c);
    Cell order[40];
    int n = 0;
    for (Mask M : src) {
        int prev = -1;
        EACH(i, M) {
            order[n++] = {i, bool(bit(i) & zR), i == c, prev};
            prev = i;
        }
    }
    auto rec = [&](auto &&self, int at, Mask used, Mask taken, int left, int ming) -> void {
        if (at == n) {
            tries++;
            assert(g.n + h.n - R.k <= 40);
            int N = g.n;
            EACH(i, h.all() & ~R.O) f[i] = N++;
            done(u, v, L, R, f, N, special);
            return;
        }
        auto [i, zone, tail, prev] = order[at];
        Mask adj = moveSet(h.a[i] & used, f);
#ifndef HAJOS_LEAF_AUDIT
        int need = popcount(h.a[i] & R.O & ~used);
#endif
        for (int q = (prev < 0 ? 0 : ming); q < (int)out.size(); q++) {
            Mask can = out[q] & ~taken;
            if (!can || bool(can & zL) != zone)
                continue;
            int j = lo(can);
            int k = left - popcount(adj & ~g.a[j]);
            if (k < 0)
                continue;
#ifndef HAJOS_LEAF_AUDIT
            if (need > popcount(g.a[j] & L.O & ~taken) + k)
                continue;
#endif
            if ((tail && j == b) || (tail && g.has(x, j)) || (j == b && h.has(y, i)))
                continue;
            f[i] = j;
            self(self, at + 1, used | bit(i), taken | bit(j), k, q);
        }
    };
    rec(rec, 0, srcset, destset, budget, 0);
}

void finish(const Part &u, const Part &v, const Set &L, const Set &R, const int *f, int N,
            bool special) {
    const auto &[g, t, x, b, r, a, s, e, Z] = u;
    const auto &[h, w, y, c, j, l, m, o, Y] = v;
    Mask bc = pairSet(b, f[c]), fgap = pairSet(r, a);
    if (!holds[L.i] && !holds[R.i] && bc != e)
        return;
    assert(special == (bc == fgap));
    G z = g;
    z.n = N;
    EACH(i, h.all()) EACH(jj, h.a[i] & rangeMask(i)) z.add(f[i], f[jj]);
#ifdef HAJOS_LEAF_AUDIT
    if (z.edges(g.all()) > 6 * g.n - 12 || z.edges(moveSet(h.all(), f)) > 6 * h.n - 12)
        return;
#endif
    if (!special && bc != e)
        add(z, bc);
    if (z.slack() < 0) {
        countBy["bound"]++;
        return;
    }
    for (Mask a0 : {pairSet(0, 1), pairSet(0, 2), pairSet(f[0], f[1]), pairSet(f[0], f[2]),
                    pairSet(x, b), pairSet(x, f[c]), fgap, pairSet(r, s)})
        if (edge(z, a0) || a0 == e) {
            countBy["restored"]++;
            return;
        }
    if (z.clique9(z.all()) || z.split()) {
        countBy["basic"]++;
        return;
    }
    Seals S = facts[L.i];
    for (auto [p, M] : facts[R.i])
        if (!insert(S, z, moveSet(p, f), moveSet(M, f))) {
            countBy["meet"]++;
            return;
        }
    if (!local(S, z) || k7trip(z)) {
        countBy["local"]++;
        return;
    }
    G full = z;
    add(full, e);
    if (full.clique9(full.all(), 10) || smaller(full)) {
        countBy["short"]++;
        return;
    }
    if (!special) {
        G H = full;
        H.add(x, b);
        if (smaller(H) || H.clique9(H.all(), 10)) {
            countBy["left"]++;
            return;
        }
        H = full;
        H.add(x, f[c]);
        if (smaller(H) || H.clique9(H.all(), 10)) {
            countBy["right"]++;
            return;
        }
    }
    if (!coarsen(z, S, true)) {
        countBy["fold"]++;
        return;
    }
    countBy[special ? "special" : "normal"]++;
    cout << z.code() << " " << L.i << " " << R.i;
    EACH(i, h.all()) { cout << " " << f[i]; }
    cout << "\n";
}
using Bucket = tuple<int, int, int, int>;
void paired() {
    map<Bucket, vector<Set>> groups;
    pieces(A, [&](auto item) {
        const auto &[g, t, x, b, r, a, s, e, Z] = A[item.i];
        groups[{pos(x, a, r, s, e, Z), item.k, item.d, item.miss}].push_back(item);
    });
    for (auto &[K, left] : groups) {
        auto [i, k, d, m] = K;
        for (auto &[T, right] : groups) {
            if (K < T)
                continue;
            auto [j, l, h, n] = T;
            if (i != j || k != l || pruned(left[0], right[0]))
                continue;
            for (auto L : left)
                for (auto R : right) {
                    if (K == T && L.i < R.i)
                        continue;
                    const Part &u = A[L.i];
                    const Part &v = A[R.i];
                    auto posL = pos(u.b, u.a, u.r, u.s, u.e, u.Z),
                         posR = pos(v.b, v.a, v.r, v.s, v.e, v.Z);
                    if (posL == posR && posL < 3)
                        continue;
                    if ((small[L.i] || small[R.i]) && !(posL + posR == 1))
                        continue;
                    if (!holds[L.i] && !holds[R.i] && !(posL == 3 && posR == 3))
                        continue;
                    glue(u, v, L, R, false, false, finish);
                    glue(u, v, L, R, true, false, finish);
                }
        }
    }
    cerr << "tries " << tries << "\n";
    report();
}

void singles() {
    int stop = A.size();
    for (auto arm : arms()) {
        auto [g, x, b, p, q, t] = arm;
        assert(g.slack() <= 6);
        if (pairSet(p, q) & bit(b))
            continue;
        Seals S;
        if (!local(S, g) || !good(arm, S))
            continue;
        facts.push_back(S);
        holds.push_back(true);
        small.push_back(false);
        A.push_back(Part{g, t, x, b, 0, 0, 0, pairSet(p, q), 0});
    }
    map<Bucket, vector<Set>> left, right;
    for (int i = 0; i < (int)A.size(); i++) {
        bool L = i < stop;
        auto &[g, t, x, b, r, a, s, e, Z] = A[i];
        if (L && (!(bit(b) & pairSet(r, a)) || (bit(x) & pairSet(r, a)) || x == s))
            continue;
        Mask base = e | bit(x) | (L ? (pairSet(r, a) ^ bit(b)) : bit(b));
        auto cells = g.groups(g.all() & ~base & ~bit(b));
        if (L)
            cells.push_back(bit(b));
        int d = g.slack();
        int pos = bool(bit(x) & e);
        subsets(cells, 19 - popcount(base), [&](Mask M) {
            Mask O = base | M;
            int k = popcount(O);
            if (k < 4)
                return;
            int miss = 6 * k - 12 - g.edges(O);
            if (miss < 0 || miss > d + (L ? 6 : 11))
                return;
#ifndef HAJOS_LEAF_AUDIT
            for (auto [h, S] : facts[i])
                if (h == e && popcount(O & S) < 4)
                    return;
#endif
            (L ? left : right)[{pos, k, d, miss}].push_back(Set{i, O, k, d, miss});
        });
    }
    for (auto &[K, ls] : left) {
        auto [i, k, d, m] = K;
        for (auto &[T, rs] : right) {
            auto [j, n, h, z] = T;
            if (i != j || k != n || pruned(ls[0], rs[0]))
                continue;
            for (auto L : ls)
                for (auto R : rs) {
                    countBy["compatible subsets"]++;
                    glue(A[L.i], A[R.i], L, R, false, true, finish);
                    glue(A[L.i], A[R.i], L, R, true, true, finish);
                }
        }
    }
    cerr << "single overlap buckets " << left.size() << " " << right.size() << "\n";
    cerr << "tries " << tries << "\n";
    report();
}
int main(int argc, char **argv) {
    if (argc != 2)
        return 1;
    halves([](const Part &p) {
        countBy["preliminary"]++;
        keep(p);
    });
    report();
    countBy.clear();
    int n = A.size();
    paired();
    countBy.clear();
    tries = 0;
    singles();
    ofstream O(argv[1]);
    if (!O)
        return 1;
    cerr << n << " " << A.size() << "\n";
    for (const auto &[g, t, x, b, r, a, s, e, Z] : A)
        O << g.code() << " " << t << " " << x << " " << b << " " << r << " " << a << " " << s
          << " " << e << " " << Z << "\n";
}
