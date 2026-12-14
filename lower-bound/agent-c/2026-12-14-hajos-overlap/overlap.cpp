// Choose cliques by their old sites. All graphs use the final projected labels.
// The optional OLD_PREFIX mode uses the previous ordered triple generator.
#ifdef OLD_PREFIX
#define main previous_main
#include "../2026-12-14-hajos-last-two/check.cpp"
#undef main
#else
#include "../2026-12-14-hajos-chain/ending.hpp"
int minPrefix, maxPrefix;
#endif
using Count = long long;
struct Counts {
    Count priced = 0, formed = 0, basic = 0, local = 0, remaining = 0, bridgeLost = 0;
};
Counts stats[28][11][11];
int lowN, highN;
int minT = 0, maxT = 7;
int charge(int j) { return 44 - j * (j - 1) / 2 - 6 * (10 - j); }
int least(int j) { return max(0, charge(j)); }
bool domain(int k, int h) { return min(k, h) >= 6 && max(k, h) >= 9 && k + h >= 16; }
bool touches(Mask p, Mask X) { return !(p & ~X); }
Count prefixes = 0, placed = 0, viable = 0;
bool restored(const G &g, const Node &nd) {
    return g.has(0, 1) || g.has(0, 2) || g.has(nd.x, nd.b) || g.has(nd.x, nd.c);
}
// Extend a compulsory set by choosing the retained members of each twin class.
// The order of vertices carrying separate marks is fixed. Charge nonedges
// within the old sites once, as the second endpoint enters the set.
template <class Fn>
void choose(const G &g, Mask fixed, Mask must, Mask avoid, int want, int budget, Fn visit) {
    if ((must & avoid) || popcount(must) > want || g.n - popcount(avoid) < want)
        return;
    int m = popcount(must);
    budget -= m * (m - 1) / 2 - g.edges(must);
    if (budget < 0)
        return;
    Mask cells[32], rem = g.all() & ~(must | avoid);
    int total = 0;
    EACH(i, rem) {
        if (!(rem & bit(i)))
            continue;
        Mask c = bit(i);
        if (!(fixed & bit(i)))
            EACH(j, rem & ~fixed) if (g.twins(i, j)) c |= bit(j);
        rem ^= c;
        cells[total++] = c;
    }
    auto rec = [&](auto &&self, int i, Mask sites, int take, int left) -> void {
        if (!take) {
            visit(sites, left);
            return;
        }
        for (; i < total; i++) {
            Mask p = sites;
            int available = left, n = take;
            EACH(v, cells[i]) {
                available -= popcount(p & ~g.a[v]);
                if (available < 0)
                    break;
                p |= bit(v);
                self(self, i + 1, p, --n, available);
                if (!n)
                    break;
            }
        }
    };
    rec(rec, 0, must, want - m, budget);
}
Mask choices(const G &g, Mask fixed, Mask P) {
    Mask take = 0;
    EACH(v, P) {
        bool skip = false;
        if (!(fixed & bit(v)))
            EACH(i, take & ~fixed) if (g.twins(i, v)) {
                skip = true;
                break;
            }
        if (!skip)
            take |= bit(v);
    }
    return take;
}
void extend(const G &L, int x, int b, int r, int a, Mask e, const Node &nd, const Seals &left,
            bool) {
    const auto &U = nd.g;
    if (nd.t < minT || nd.t > maxT)
        return;
    ++prefixes;
    Mask xb = pairSet(x, b), f = pairSet(r, a), fixed = xb | f | e;
    G B = U;
    B.cut(x, b);
    int slack = L.slack();
    for (int j = 6; j <= 10; ++j) {
        int next = 100;
        for (int w = 6; w <= 10; ++w) {
            int N = L.n + 20 - j - w;
            if (N < lowN || N > highN || j + w < 16)
                continue;
            for (int k = 6; k <= w; ++k)
                if (j + w - k <= 10 && domain(k, j + w - k))
                    next = min(next, least(w));
        }
        if (slack < least(j) + next)
            continue;
        // Place Z first on j sites of U. Keep the two known losses f,e
        // temporarily present for the edge count, and remove them for tests.
        choose(B, fixed, e | bit(r), bit(a), j, slack - charge(j) - next, [&](Mask old, int extra) {
            Mask news = rangeMask(B.n + 10 - j) ^ B.all();
            Mask Z = old | news;
            Mask available = (old & ~(B.a[r] | e | bit(r)));
            Mask poss = choices(B, fixed, available);
            if (news)
                poss |= bit(B.n);
            for (auto [gap, T] : left) {
                if (gap == e) {
                    if (popcount(T & old & ~bit(r)) < 4 ||
                        (popcount(T) == 9 && popcount(T & old) < 5))
                        return;
                    if (popcount(T & old) == 4)
                        poss &= ~T;
                }
                if (gap == f && popcount(T & old) < 3)
                    return;
                if (gap != e && touches(gap, old))
                    poss &= (gap & bit(r)) ? gap : 0;
            }
            for (Mask gap :
                 {xb, pairSet(0, 1), pairSet(0, 2), pairSet(nd.x, nd.b), pairSet(nd.x, nd.c)})
                if (touches(gap, old))
                    poss &= (gap & bit(r)) ? gap : 0;
            EACH(s, poss) {
                int rem = next + extra - !B.has(a, s);
                if (rem < next)
                    continue;
                G R = B;
                R.n += 10 - j;
                R.clique(Z);
                R.cut(r, s);
                R.add(a, s);
                assert(R.slack() + 2 == rem);
                ++placed;
                G T = R;
                T.cut(r, a);
                T.cut(lo(e), hi(e));
                if (T.clique9(T.all()) || T.split() || k7trip(T))
                    continue;
                Seals seals;
                if (!local(seals, T))
                    continue;
                bool good = true;
                for (auto [gap, W] : left)
                    if (edge(T, gap) || !insert(seals, T, gap, W)) {
                        good = false;
                        break;
                    }
                if (!good || !insert(seals, T, xb, T.all()) || !insert(seals, T, e, T.all()))
                    continue;
                ++viable;
                Mask fixed2 = fixed | bit(s);
                for (int w = 6; w <= 10; w++) {
                    int N = R.n + 10 - w;
                    if (N < lowN || N > highN || j + w < 16 || rem < least(w))
                        continue;
                    // Either f is in V (possibly e too) or only e is.
                    // Old labels w.r.t. R include the sites just added by Z.
                    for (bool fv : {true, false}) {
                        Mask must = bit(x) | (fv ? f : e);
                        choose(R, fixed2 | news, must, bit(b), w, rem - charge(w),
                               [&](Mask oldV, int money) {
                                   if (fv != touches(f, oldV))
                                       return;
                                   int k = popcount(oldV & U.all()), h = w + j - k;
                                   if (!domain(k, h) || h > 10)
                                       return;
                                   Mask V = oldV | (rangeMask(N) ^ R.all());
                                   if (!fv && popcount(V & Z) < 8)
                                       return;
                                   Mask possible =
                                       choices(R, fixed2 | news, oldV & ~(R.a[x] | bit(x)));
                                   if (w < 10)
                                       possible |= bit(R.n);
                                   if (!fv)
                                       possible &= (x == lo(e) || x == hi(e)) ? 0 : ~e;
                                   if (!touches(e, V))
                                       possible &= (f & bit(x)) ? 0 : ~f;
                                   for (auto [gap, W] : seals)
                                       if (gap != f && gap != e && touches(gap, V))
                                           possible &= (gap & bit(x)) ? gap : 0;
                                   for (Mask gap : {pairSet(r, s), pairSet(0, 1), pairSet(0, 2),
                                                    pairSet(nd.x, nd.b), pairSet(nd.x, nd.c)})
                                       if (touches(gap, oldV))
                                           possible &= (gap & bit(x)) ? gap : 0;
                                   EACH(c, possible) {
                                       Mask bc = pairSet(b, c);
                                       if (money < !R.has(b, c) || bc == f)
                                           continue;
                                       auto &cnt = stats[N][k][h];
                                       ++cnt.priced;
                                       cnt.bridgeLost += bc == e;
                                       G z = T;
                                       z.n = N;
                                       z.clique(V);
                                       z.cut(x, c);
                                       z.cut(r, a);
                                       z.add(b, c);
                                       z.cut(lo(e), hi(e));
                                       assert(z.slack() == money - !R.has(b, c));
                                       if (restored(z, nd) || z.has(r, s) || z.has(x, b) ||
                                           z.has(x, c))
                                           continue;
                                       ++cnt.formed;
                                       if (z.clique9(z.all()) || z.split())
                                           continue;
                                       ++cnt.basic;
                                       Seals more;
                                       if (!local(more, z) || k7trip(z))
                                           continue;
                                       bool compatible = true;
                                       for (auto [gap, W] : seals)
                                           if (edge(z, gap) || !insert(more, z, gap, W)) {
                                               compatible = false;
                                               break;
                                           }
                                       if (!compatible)
                                           continue;
                                       Mask end = fv ? (V | Z) : V;
                                       if (!insert(more, z, pairSet(x, c), end) ||
                                           !insert(more, z, e, end))
                                           continue;
                                       if (!insert(more, z, f, U.all() | V) ||
                                           !insert(more, z, e, U.all() | V))
                                           continue;
                                       ++cnt.local;
                                       G H = z;
                                       H.add(lo(e), hi(e));
                                       if (H.clique9(H.all(), 10) || smaller(H) ||
                                           !coarsen(z, more, true))
                                           continue;
                                       ++cnt.remaining;
                                       cout << z.code() << " " << x << " " << b << " " << r << " "
                                            << a << " " << e << " " << V << " " << Z << " " << c
                                            << " " << s << " " << k << " " << h << " " << nd.t
                                            << " " << nd.x << " " << nd.b << " " << nd.c << " "
                                            << nd.y << "\n";
                                   }
                               });
                    }
                }
            }
        });
    }
}
#include "prefix.hpp"
#include "forward.hpp"
int main(int argc, char **argv) {
    assert(argc == 3 || argc == 5 || argc == 7);
    lowN = stoi(argv[1]);
    highN = stoi(argv[2]);
    assert(10 <= lowN && lowN <= highN && highN <= 27);
#ifdef OLD_PREFIX
    target = 10;
    high = 27;
    maxOverlap = 10;
#endif
    minPrefix = max(10, lowN - 4);
    maxPrefix = min(26, highN);
    if (argc >= 5) {
        minPrefix = max(minPrefix, stoi(argv[3]));
        maxPrefix = min(maxPrefix, stoi(argv[4]));
    }
    if (argc == 7) {
        minT = stoi(argv[5]);
        maxT = stoi(argv[6]);
    }
#ifdef FORWARD
    auto callback = forwardCheck;
#else
    auto callback = extend;
#endif
#ifdef OLD_PREFIX
    triple(callback);
#else
#ifdef AUDIT_ORBITS
    auditSeeds();
#endif
    lost(callback);
#ifdef AUDIT_ORBITS
    cerr << "orbits " << orbits << " labelled " << labelledTriples << endl;
    return 0;
#endif
#endif
    report();
    cerr << "prefixes " << prefixes << " placed " << placed << " viable " << viable << "\n";
    for (int N = lowN; N <= highN; N++)
        for (int k = 6; k <= 10; k++)
            for (int h = 6; h <= 10; h++)
                if (domain(k, h)) {
                    auto c = stats[N][k][h];
                    cerr << N << " " << k << " " << h << " " << c.priced << " " << c.formed << " "
                         << c.basic << " " << c.local << " " << c.remaining << " " << c.bridgeLost
                         << "\n";
                }
}
