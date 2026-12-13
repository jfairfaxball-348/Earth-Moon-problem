// Enumerate necessary survivors for both three-join shapes. See README.md.
// stdout consists of graph6, the order of a witness F (zero if omitted),
// and its two missing edges. All diagnostic counts go to stderr.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <string>
#include <vector>
using namespace std;

using Mask = uint64_t;
using Edge = pair<int, int>;
constexpr Mask bit(int x) { return Mask(1) << x; }
constexpr Mask rangeMask(int n) { return bit(n) - 1; }
#define EACH(i, S)                                                                               \
    for (Mask mask_##i = (S); mask_##i; mask_##i &= mask_##i - 1)                                \
        if (int i = countr_zero(mask_##i); true)

struct G {
    int n = 0;
    Mask a[40] = {};
    Mask all() const { return rangeMask(n); }
    bool has(int i, int j) const { return a[i] & bit(j); }
    void add(int i, int j) {
        assert(i != j);
        a[i] |= bit(j);
        a[j] |= bit(i);
    }
    void cut(int i, int j) {
        a[i] &= ~bit(j);
        a[j] &= ~bit(i);
    }
    void clique(Mask s) { EACH(i, s) a[i] |= s ^ bit(i); }
    int edges(Mask s) const {
        int m = 0;
        EACH(i, s) m += popcount(a[i] & s);
        return m / 2;
    }
    int slack() const { return 6 * n - 12 - edges(all()); }
    vector<Edge> list() const {
        vector<Edge> out;
        EACH(i, all()) EACH(j, a[i] & rangeMask(i)) out.emplace_back(j, i);
        return out;
    }
    Mask nbr(Mask s) const {
        Mask m = 0;
        EACH(i, s) m |= a[i];
        return m;
    }
    bool twins(int x, int y) const { return !((a[x] ^ a[y]) & ~(bit(x) | bit(y))); }
    vector<Mask> groups(Mask s) const {
        vector<Mask> ret;
        while (s) {
            int i = countr_zero(s);
            Mask m = 0;
            EACH(j, s) if (twins(i, j)) m |= bit(j);
            ret.push_back(m);
            s ^= m;
        }
        return ret;
    }
    bool clique9(Mask s, int k = 9) const {
        while (popcount(s) >= k) {
            int i = countr_zero(s);
            s ^= bit(i);
            if (k == 1 || clique9(s & a[i], k - 1))
                return true;
        }
        return false;
    }
    bool frame(Mask s) const {
        // Vertices of s are common neighbours of a missing pair.
        EACH(x, s) EACH(y, s & ~a[x] & rangeMask(x)) {
            Mask cand = s & a[x] & a[y];
            if (popcount(cand) < 6)
                continue;
            auto rec = [&](auto &&self, Mask rem, Mask chosen, int need) -> bool {
                if (!need) {
                    Mask left = s & ~(chosen | bit(x) | bit(y)), seen = left & a[x];
                    for (;;) {
                        if (seen & a[y])
                            return true;
                        Mask more = nbr(seen) & left & ~seen;
                        if (!more)
                            return false;
                        seen |= more;
                    }
                }
                while (popcount(rem) >= need) {
                    int z = countr_zero(rem);
                    rem ^= bit(z);
                    if (self(self, rem & a[z], chosen | bit(z), need - 1))
                        return true;
                }
                return false;
            };
            if (rec(rec, cand, 0, 6))
                return true;
        }
        return false;
    }
    bool split() const {
        EACH(i, all()) EACH(j, rangeMask(i) & ~a[i]) {
            Mask s = a[i] & a[j];
            if (popcount(s) >= 9 && frame(s))
                return true;
        }
        return false;
    }
    template <class Func> bool sevens(Mask common, Mask chosen, int need, Func &visit) const {
        if (!need)
            return visit(chosen);
        while (popcount(common) >= need) {
            int k = countr_zero(common);
            common ^= bit(k);
            if (sevens(common & a[k], chosen | bit(k), need - 1, visit))
                return true;
        }
        return false;
    }
    // seal[x][y] = supports of K9 minus xy.
    bool shortcuts() const {
        vector<Mask> seal[40][40];
        EACH(x, all()) EACH(y, rangeMask(x) & ~a[x]) {
            auto hit = [&](Mask m) {
                m |= bit(x) | bit(y);
                for (Mask other : seal[x][y])
                    if (popcount(m & other) < 4)
                        return true;
                EACH(z, a[y])
                for (Mask other : seal[x][z]) if (popcount(m & other) < 3) return true;
                EACH(z, a[x])
                for (Mask other : seal[y][z]) if (popcount(m & other) < 3) return true;
                seal[x][y].push_back(m);
                seal[y][x].push_back(m);
                return false;
            };
            if (sevens(a[x] & a[y], 0, 7, hit))
                return true;
        }
        return false;
    }
    string code() const {
        string s(1, char(n + 63));
        int d = 0, k = 0;
        EACH(j, all()) EACH(i, rangeMask(j)) {
            d = 2 * d + has(i, j);
            if (++k == 6) {
                s += char(63 + d);
                k = d = 0;
            }
        }
        if (k)
            s += char(63 + (d << (6 - k)));
        return s;
    }
};
G first(int t) {
    G g;
    g.n = 19 - t;
    g.clique((rangeMask(11) & ~bit(2)));
    g.clique((rangeMask(3 + t) & ~bit(1)) | (g.all() & ~rangeMask(11)));
    g.cut(0, 1);
    g.cut(0, 2);
    g.add(1, 2);
    return g;
}
// Choose a subset up to permutations of twins outside fixed labels.
template <class Func> void subsets(const vector<Mask> &groups, int lim, Func visit) {
    auto rec = [&](auto &&self, int i, Mask chosen, int left) -> void {
        if (i == (int)groups.size() || !left) {
            visit(chosen);
            return;
        }
        Mask m = groups[i];
        for (;;) {
            self(self, i + 1, chosen, left);
            if (!left || !m)
                break;
            chosen |= m & -m;
            m &= m - 1;
            --left;
        }
    };
    rec(rec, 0, 0, lim);
}
// Prefix representative of each class of choices of the four labels.
bool rep(const G &g, initializer_list<int> labels) {
    Mask used = 0;
    for (int x : labels)
        if (!(bit(x) & used)) {
            EACH(y, rangeMask(x) & ~used) if (g.twins(x, y)) return false;
            used |= bit(x);
        }
    return true;
}
struct Arm {
    G g;
    int r, a, p, q, t;
};
vector<Arm> arms() {
    vector<Arm> result;
    for (int t = 0; t <= 7; t++) {
        G f = first(t);
        auto edges = f.list();
        for (auto [u, v] : edges)
            for (int r : {u, v}) {
                int a = u + v - r;
                for (auto [p, q] : edges) {
                    if ((p == u && q == v) || !rep(f, {r, a, p, q}))
                        continue;
                    G g = f;
                    g.cut(r, a);
                    g.cut(p, q);
                    if (g.clique9(g.all()) || g.split() || g.shortcuts())
                        continue;
                    assert(g.slack() <= 6);
                    result.push_back({g, r, a, p, q, t});
                }
            }
    }
    return result;
}
map<string, long long> countBy;

void record(const G &g, const G &full = {}) {
    countBy["residual"]++;
    cout << g.code() << " " << full.n;
    if (full.n) {
        for (auto [i, j] : full.list())
            if (!g.has(i, j))
                cout << " " << i << " " << j;
    }
    cout << "\n";
}
void report() {
    for (auto [k, c] : countBy)
        cerr << k << " " << c << "\n";
}
struct Partial {
    Arm side;
    Mask S;
    int slack, induced;
};
void match(const Partial &L, const Partial &R, bool flip) {
    const auto &[g, r, a, p, q, t] = L.side;
    const auto &[h, y, b, u, v, w] = R.side;
    Mask P = L.S, T = R.S;
    const int k = popcount(P);
    const int need = 6 * k - 12 - L.slack - R.slack;
    if (min(L.induced, R.induced) < need)
        return;
    if (L.induced - R.induced > R.slack || R.induced - L.induced > L.slack)
        return;
    int f[40], inv[40];
    fill_n(f, 40, -1);
    fill_n(inv, 40, -1);
    auto ok = [&](int i, int j) {
        if ((i == b && j == a) || (i == b && g.has(r, j)) || (j == a && h.has(y, i)))
            return false;
        if (f[i] >= 0 || inv[j] >= 0)
            return f[i] == j;
        f[i] = j;
        inv[j] = i;
        return true;
    };
    if (!ok(y, r) || !ok(u, flip ? q : p) || !ok(v, flip ? p : q))
        return;
    Mask lm = bit(r) | bit(p) | bit(q), rm = bit(y) | bit(u) | bit(v);
    auto dest = g.groups(P & ~lm & ~bit(a));
    if ((P & bit(a)) && !(lm & bit(a)))
        dest.push_back(bit(a));
    auto src = h.groups(T & ~rm & ~bit(b));
    if ((T & bit(b)) && !(rm & bit(b)))
        src.insert(src.begin(), bit(b));
    // Twins can be sorted by destination group. The first unused vertex
    // in that group always represents every still available destination.
    int prev[40];
    vector<int> order;
    for (auto s : src) {
        int last = -1;
        EACH(i, s) {
            prev[i] = last;
            order.push_back(i);
            last = i;
        }
    }
    // The cost is the number of right overlap edges missing on the left.
    // Bound it separately on the left, on the union and on the right.
    int mismatch = min({L.slack, R.induced - need, R.induced - L.induced + R.slack});
    Mask used = 0;
    EACH(i, rm) {
        EACH(j, used) if (h.has(i, j) && !g.has(f[i], f[j]))-- mismatch;
        used |= bit(i);
    }
    auto rec = [&](auto &&self, int pos, Mask assigned, Mask taken, int budget,
                   int minGroup) -> void {
        if (budget < 0)
            return;
        if (pos == (int)order.size()) {
            G out = g;
            EACH(i, h.all() & ~T) f[i] = out.n++;
            EACH(i, h.all()) EACH(j, h.a[i] & rangeMask(i)) out.add(f[i], f[j]);
            if ((bit(a) | bit(f[b])) != (bit(p) | bit(q)))
                out.add(a, f[b]);
            assert(!out.has(r, a) && !out.has(r, f[b]) && !out.has(p, q));
            countBy["mapped"]++;
            if (out.slack() < 0) {
                countBy["Euler"]++;
                return;
            }
            if (out.clique9(out.all())) {
                countBy["K9"]++;
                return;
            }
            if (out.split()) {
                countBy["frame"]++;
                return;
            }
            if (out.shortcuts()) {
                countBy["seals"]++;
                return;
            }
            record(out);
            return;
        }
        int i = order[pos];
        Mask adj = 0;
        EACH(x, assigned & h.a[i]) adj |= bit(f[x]);
        for (int z = prev[i] < 0 ? 0 : minGroup; z < (int)dest.size(); ++z) {
            Mask available = dest[z] & ~taken;
            if (!available)
                continue;
            int j = countr_zero(available);
            int cost = popcount(adj & ~g.a[j]);
            if (cost > budget || !ok(i, j))
                continue;
            self(self, pos + 1, assigned | bit(i), taken | bit(j), budget - cost, z);
            f[i] = inv[j] = -1;
        }
    };
    rec(rec, 0, rm, lm, mismatch, 0);
}
void balanced() {
    auto A = arms();
    countBy["arms"] = A.size();
    vector<Partial> subsetsBySize[20];
    for (auto side : A) {
        const auto &[g, r, a, p, q, t] = side;
        Mask base = bit(r) | bit(p) | bit(q);
        auto cells = g.groups(g.all() & ~base & ~bit(a));
        if (!(base & bit(a)))
            cells.push_back(bit(a));
        subsets(cells, g.n, [&](Mask add) {
            Mask s = base | add;
            int k = popcount(s);
            if (k < 4 || g.edges(s) < 6 * k - 12 - g.slack() - 6)
                return;
            subsetsBySize[k].push_back({side, s, g.slack(), g.edges(s)});
        });
    }
    for (int k = 4; k <= 19; k++) {
        auto &b = subsetsBySize[k];
        // Side exchange and the two orientations of the common gap.
        for (size_t i = 0; i < b.size(); i++)
            for (size_t j = 0; j <= i; j++) {
                match(b[i], b[j], false);
                match(b[i], b[j], true);
            }
    }
}
void outer(const G &base, int r, int a, int p, int q, const G &full) {
    Mask fixed = bit(r) | bit(a) | bit(p) | bit(q);
    int d = base.slack();
    for (int s = 0; s <= base.n; s++) {
        if ((bit(s) & fixed) || base.has(r, s))
            continue;
        if (s < base.n) {
            bool seen = false;
            EACH(i, rangeMask(s) & ~fixed) if (base.twins(i, s)) seen = true;
            if (seen)
                continue;
        }
        auto cells = base.groups(base.all() & ~fixed & ~bit(s));
        subsets(cells, 6, [&](Mask reuse) {
            int k = 3 + (s < base.n) + popcount(reuse);
            if (k < 5)
                return;
            // The bridge may already be present. Count that duplicate separately.
            int need = 6 * k - 16 - d - int(base.has(a, s));
            if (k * (k - 1) / 2 - 1 - (s < base.n) < need)
                return;
            Mask old = (bit(r) | bit(p) | bit(q) | bit(s) | reuse) & base.all();
            if (base.edges(old) < need)
                return;
            G out = base;
            out.n += 10 - k;
            Mask sites = old | (out.all() & ~base.all());
            out.clique(sites);
            out.cut(r, s);
            out.cut(p, q);
            out.add(a, s);
            assert(popcount(sites) == 10 && !(sites & bit(a)) && out.slack() >= 0);
            countBy["outer"]++;
            if (out.clique9(out.all())) {
                countBy["final K9"]++;
                return;
            }
            if (out.split()) {
                countBy["final frame"]++;
                return;
            }
            if (out.shortcuts()) {
                countBy["final seals"]++;
                return;
            }
            int gaps = 0;
            for (auto [i, j] : full.list())
                gaps += !out.has(i, j);
            if (gaps < 2) {
                countBy["restored F"]++;
                return;
            }
            record(out, gaps == 2 ? full : G{});
        });
    }
}
void chain() {
    for (int t = 0; t <= 7; t++) {
        G f = first(t);
        for (auto [u, v] : f.list())
            for (int x : {u, v}) {
                int b = u + v - x;
                if (!rep(f, {x, b}))
                    continue;
                for (int c = 0; c <= f.n; c++) {
                    if (c == x || c == b || f.has(x, c) || (c < f.n && !rep(f, {x, b, c})))
                        continue;
                    auto cells = f.groups(f.all() & ~(bit(x) | bit(b) | bit(c)));
                    subsets(cells, 8, [&](Mask reuse) {
                        G h = f;
                        h.n += 9 - (c < f.n) - popcount(reuse);
                        Mask y = bit(x) | bit(c) | reuse | (h.all() & ~f.all());
                        h.cut(x, b);
                        h.clique(y);
                        h.cut(x, c);
                        h.add(b, c);
                        assert(popcount(y) == 10 && !h.has(x, b) && !(y & bit(b)));
                        countBy["two join"]++;
                        if (h.slack() + 2 < 0)
                            return;
                        if (h.clique9(h.all(), 10))
                            return;
                        // Mark disjoint cuts in the projected full two-join graph.
                        auto edges = h.list();
                        for (auto [i, j] : edges)
                            for (int r : {i, j}) {
                                int a = i + j - r;
                                if (!rep(h, {r, a}))
                                    continue;
                                for (auto [p, q] : edges) {
                                    if ((bit(i) | bit(j)) & (bit(p) | bit(q)))
                                        continue;
                                    if (!rep(h, {r, a, p, q}))
                                        continue;
                                    Mask e = bit(p) | bit(q), mark = bit(i) | bit(j);
                                    // Each of the two K9s of Y must be hit.
                                    Mask w1 = y ^ bit(x), w2 = y ^ bit(c);
                                    if (((e & ~w1) && (mark & ~w1)) ||
                                        ((e & ~w2) && (mark & ~w2)))
                                        continue;
                                    G z = h;
                                    z.cut(r, a);
                                    z.cut(p, q);
                                    if (z.clique9(z.all()))
                                        continue;
                                    countBy["hit"]++;
                                    if (z.split() || z.shortcuts())
                                        continue;
                                    countBy["inner"]++;
                                    outer(z, r, a, p, q, f);
                                }
                            }
                    });
                }
            }
        cerr << "finished t=" << t << "\n";
    }
}
#ifndef HAJOS_NO_MAIN
int main(int argc, char **argv) {
    if (argc != 2)
        return 1;
    if (string(argv[1]) == "balanced")
        balanced();
    else if (string(argv[1]) == "chain")
        chain();
    else
        return 1;
    report();
}
#endif
