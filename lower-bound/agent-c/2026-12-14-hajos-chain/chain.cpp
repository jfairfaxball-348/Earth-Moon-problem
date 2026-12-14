// Four-join chain with e absent from U. See README.md.
#include "ending.hpp"

struct Prefix {
    G g;
    int x, b, r, a, d, l;
    Mask Y;
    int root, t;
};
vector<Prefix> Ls;
struct Opt {
    int i;
    Mask W;
};
using B = tuple<int, int, int, int>;
using List = map<B, vector<Opt>>;
List LC, RC;
// prepare() supplies all double-deleted two-join prefixes up to twins.
// Its first deletion is oriented. Try both orientations of the second.
void buildL() {
    prepare();
    for (auto &P : lefts) {
        auto &[g, x, b, p, q, t] = P.a;
        assert(g.slack() <= 8);
        for (int r : {p, q}) {
            int a = p + q - r;
            G F = first(t);
            if (g.has(0, 1) || g.has(0, 2))
                continue;
            if (!F.has(x, b) && !(x == P.b && b == P.c))
                continue;
            Ls.push_back({g, x, b, r, a, P.b, P.c, P.y, P.x, t});
        }
    }
    countBy.clear();
}
void writeTable(ostream &out) {
    for (const auto &[g, x, b, r, a, d, l, Y, root, t] : Ls)
        out << g.code() << " " << x << " " << b << " " << r << " " << a << " " << d << " " << l
            << " " << Y << " " << root << " " << t << "\n";
    for (const auto &[g, x, b, r, a, c, s, V, Z, e] : rightCases)
        out << g.code() << " " << x << " " << b << " " << r << " " << a << " " << c << " " << s
            << " " << V << " " << Z << " " << e << "\n";
}
// Equality pattern of the four marked sites. Each of the two marks
// has different ends, and the two unordered marks are distinct.
int kind(int x, int b, int r, int a) {
    return (x == r) + 2 * (x == a) + 4 * (b == r) + 8 * (b == a);
}
void prep() {
    int maxD[16] = {}, maxN[16] = {};
    for (int i = 0; i < (int)rightCases.size(); i++) {
        auto &[g, x, b, r, a, c, s, V, Z, e] = rightCases[i];
        if (pairSet(x, c) == pairSet(r, a))
            continue;
        int j = kind(x, b, r, a);
        int d = g.slack();
        maxD[j] = max(maxD[j], d);
        maxN[j] = max(maxN[j], g.n);
        Mask fixed = bit(x) | bit(b) | bit(r) | bit(a);
        auto cells = g.groups(g.all() & ~fixed);
        subsets(cells, g.n, [&](Mask O) {
            O |= fixed;
            int k = popcount(O), m = 6 * k - 12 - g.edges(O);
            if (m < 0 || m > d + 8)
                return;
            RC[{j, k, d, m}].push_back({i, O});
        });
    }
    for (int i = 0; i < (int)Ls.size(); i++) {
        auto &[g, x, b, r, a, c, s, V, Z, e] = Ls[i];
        int j = kind(x, b, r, a), d = g.slack();
        if (!maxN[j])
            continue;
        Mask fixed = bit(x) | bit(b) | bit(r) | bit(a);
        auto cells = g.groups(g.all() & ~fixed);
        subsets(cells, maxN[j] - popcount(fixed), [&](Mask O) {
            O |= fixed;
            int k = popcount(O), m = 6 * k - 12 - g.edges(O);
            if (m < 0 || m > d + maxD[j])
                return;
            LC[{j, k, d, m}].push_back({i, O});
        });
    }
}
Mask moveSet(Mask s, const int *f) {
    Mask v = 0;
    EACH(i, s) v |= bit(f[i]);
    return v;
}
long long N = 0, hit = 0;
void join(const Opt &l, const Opt &rgt, int budget, int invBudget) {
    const auto &[g, x, b, r, a, tail, other, Y, root, t] = Ls[l.i];
    const auto &[h, y, b1, r1, a1, c, s, V, Z, e] = rightCases[rgt.i];
    Mask L = l.W, R = rgt.W, fix = bit(x) | bit(b) | bit(r) | bit(a),
         z = bit(y) | bit(b1) | bit(r1) | bit(a1);
    int f[40];
    f[y] = x;
    f[b1] = b;
    f[r1] = r;
    f[a1] = a;
    if (popcount(R & Z) < 3)
        return;
    bool shared = !(pairSet(r1, a1) & ~V);
    if (!shared && popcount(R & V) < 3)
        return;
    if (!shared && !first(t).has(r, a) && !(r == tail && a == other))
        return;
    Mask used = 0;
    EACH(i, z) {
        int d = f[i];
#ifndef HAJOS_CHAIN_AUDIT
        if (popcount(h.a[i] & R) > popcount(g.a[d] & L) + budget ||
            popcount(g.a[d] & L) > popcount(h.a[i] & R) + invBudget)
            return;
#endif
        budget -= popcount(moveSet(h.a[i] & used, f) & ~g.a[d]);
        invBudget -= popcount(g.a[d] & moveSet(used & ~h.a[i], f));
        used |= bit(i);
    }
    if (budget < 0 || invBudget < 0)
        return;
    // Match the remaining twin classes in sorted order. Both marked
    // edges are already fixed. left and il pay for the two directions.
    auto src = h.groups(R & ~z), dst = g.groups(L & ~fix);
    int order[40], p = 0;
    bool same[40];
    for (auto M : src) {
        bool group = false;
        EACH(i, M) {
            order[p] = i;
            same[p++] = group;
            group = true;
        }
    }
    auto rec = [&](auto &&self, int at, Mask used, Mask taken, int left, int il, int ming) -> void {
        if (at == p) {
            N++;
            assert(g.n + h.n - popcount(R) <= 40);
            int n = g.n;
            EACH(i, h.all() & ~R) f[i] = n++;
            Mask ee = moveSet(e, f);
            if (g.has(x, f[c]) || g.has(r, f[s]) || edge(g, ee))
                return;
            G out = g;
            out.n = n;
            EACH(i, h.all()) EACH(jj, h.a[i] & rangeMask(i)) out.add(f[i], f[jj]);
#ifdef HAJOS_CHAIN_AUDIT
            if (out.edges(g.all()) > 6 * g.n - 12 || out.edges(moveSet(h.all(), f)) > 6 * h.n - 12)
                return;
#endif
            assert(out.slack() >= 0);
            if (out.has(0, 1) || out.has(0, 2) || out.has(root, tail) || out.has(root, other))
                return;
            if (out.clique9(out.all()) || out.split())
                return;
            hit++;
            Seals S;
            insert(S, out, pairSet(x, b), g.all());
            insert(S, out, pairSet(r, a), g.all());
            if (!insert(S, out, pairSet(x, f[c]), moveSet(V | (shared ? Z : 0), f)))
                return;
            if (!local(S, out) || k7trip(out))
                return;
            G full = out;
            full.add(lo(ee), hi(ee));
            if (full.clique9(full.all(), 10) || smaller(full))
                return;
            if (!coarsen(out, S, true))
                return;
            countBy["residual"]++;
            cout << out.code() << " " << l.i << " " << rgt.i;
            EACH(i, h.all()) { cout << " " << f[i]; }
            cout << "\n";
            return;
        }
        int i = order[at];
        Mask adj = moveSet(h.a[i] & used, f);
        [[maybe_unused]] int need = popcount(h.a[i] & R & ~used);
        for (int q = same[at] ? ming : 0; q < (int)dst.size(); q++) {
            Mask can = dst[q] & ~taken;
            if (!can)
                continue;
            int d = lo(can);
            int k = left - popcount(adj & ~g.a[d]);
            int w = il - popcount(g.a[d] & taken & ~adj);
            if (k < 0 || w < 0)
                continue;
#ifndef HAJOS_CHAIN_AUDIT
            int free = popcount(g.a[d] & L & ~taken);
            if (need > free + k || free > need + w)
                continue;
#endif
            f[i] = d;
            self(self, at + 1, used | bit(i), taken | bit(d), k, w, q);
        }
    };
    rec(rec, 0, z, fix, budget, invBudget, 0);
}
int main(int argc, char **argv) {
    if (argc != 2)
        return 1;
    buildL();
    buildR(Case::Absent);
    cerr << Ls.size() << " prefixes, " << rightCases.size() << " endings\n";
    ofstream table(argv[1]);
    if (!table)
        return 1;
    writeTable(table);
    table.close();
    if (!table)
        return 1;
    prep();
    map<int, long long> sum;
    long long n = 0, l = 0;
    for (auto &[K, ls] : LC) {
        auto [j, k, d, m] = K;
        l += ls.size();
        for (auto &[T, rs] : RC) {
            auto [i, z, h, u] = T;
            if (i != j || z != k || m > d + h || u > d + h || m - u > d || u - m > h)
                continue;
            sum[k] += ls.size() * rs.size();
            n += ls.size() * rs.size();
#ifdef HAJOS_CHAIN_AUDIT
            int left = d + h - u;
#else
            int left = min({d, d + h - u, h + m - u});
#endif
            for (auto &L : ls)
                for (auto &R : rs)
                    join(L, R, left, left + u - m);
        }
    }
    cerr << "reached " << N << " hit " << hit << "\n";
    report();
    cerr << "subsets " << l << " pairs " << n << "\n";
    for (auto [k, s] : sum)
        cerr << k << " " << s << "\n";
}
