#define HAJOS_FOUR_NO_MAIN
#include "wide.hpp"
#undef HAJOS_FOUR_NO_MAIN
#include <set>
#include <tuple>
using Count = long long;

struct Side {
    int id, d, r, a, p, q;
    Mask e, mark;
    G g, forbidden;
    Seals seals;
    vector<Mask> frames;
};
struct Part {
    int id, edges;
    Mask W;
};
struct Counts {
    Count pairs = 0, tried = 0, mapped = 0, budget = 0, local = 0, kept = 0;
};
Counts total[25][46];
int lowK = 4, highK = 24, lowN = 10, highN = 44;
vector<Side> sides;
vector<Part> choices[25][9][18][2];
map<string, pair<int, vector<int>>> seen;
string encode(const Arm &A, int u, int v, vector<int> &V) {
    auto &[g, r, a, p, q, t] = A;
    int n = g.n;
    vector<int> c(n, 4);
    c[v] = 3;
    c[u] = 2;
    c[a] = 1;
    c[r] = 0;
    V.resize(n);
    iota(V.begin(), V.end(), 0);
    for (int z = 0; z < 6; z++) {
        array<array<int, 27>, 26> P{};
        for (int i : V) {
            P[i][0] = c[i];
            EACH(j, g.a[i])++ P[i][1 + c[j]];
        }
        stable_sort(V.begin(), V.end(), [&](int i, int j) { return P[i] < P[j]; });
        int k = 0;
        for (int i = 0; i < n; i++) {
            if (i && P[V[i]] != P[V[i - 1]])
                ++k;
            c[V[i]] = k;
        }
    }
    G h;
    h.n = n;
    string s;
    for (int j : {r, a, u, v})
        s += char(find(V.begin(), V.end(), j) - V.begin());
    for (int i = 0; i < n; i++)
        for (int j = 0; j < i; j++)
            if (g.has(V[i], V[j]))
                h.add(i, j);
    return s + h.code();
}
bool repeated(int id) {
    auto &A = lefts[id].a;
    vector<int> v, w;
    string k = encode(A, A.p, A.q, v), l = encode(A, A.q, A.p, w);
    if (l < k) {
        swap(v, w);
        swap(k, l);
    }
    auto [it, fresh] = seen.try_emplace(k, make_pair(id, v));
    if (fresh)
        return false;
    auto &[j, V] = it->second;
    auto &B = lefts[j].a;
    int f[25];
    assert(A.g.n == B.g.n);
    Mask used = 0;
    for (int x = 0; x < A.g.n; x++) {
        f[v[x]] = V[x];
        used |= bit(V[x]);
    }
    assert(used == B.g.all() && f[A.r] == B.r && f[A.a] == B.a);
    assert(pairSet(f[A.p], f[A.q]) == pairSet(B.p, B.q));
    EACH(x, A.g.all()) EACH(y, A.g.all()) assert(A.g.has(x, y) == B.g.has(f[x], f[y]));
#ifdef AUDIT
    cerr << "skip " << id << " " << j << "\n";
#endif
    return true;
}
bool pinch(const G &g, const Seals &S) {
    if (g.clique9(g.all()) || g.split() || k7trip(g))
        return true;
    Seals s;
    if (!local(s, g))
        return true;
    for (auto [gap, W] : S)
        if (edge(g, gap) || !insert(s, g, gap, W))
            return true;
    return false;
}
Mask mapped(Mask W, const int *f);
#ifdef AUDIT
#include "audit.hpp"
#endif
void init(int id) {
    auto &L = lefts[id];
    auto &[g, r, a, p, q, t] = L.a;
    int d = g.slack();
    assert(0 <= d && d <= 8 && g.n <= 24);
    Mask e = pairSet(p, q), mark = pairSet(r, a);
    Side X{id, d, r, a, p, q, e, mark, g, {}, L.S, {}};
    auto &B = X.forbidden;
    B.n = g.n;
    set<Mask> frames;
    for (auto [gap, W] : L.S) {
        B.add(lo(gap), hi(gap));
        if (gap == e && popcount(W) == 9)
            for (auto [z, T] : L.S)
                if (z == e && popcount(T) == 9 && popcount(T | W) == 10)
                    frames.insert(T | W);
    }
    for (auto T : frames) {
        assert(g.edges(T) == 43);
        X.frames.push_back(T);
    }
    for (Mask m : {pairSet(0, 1), pairSet(0, 2), pairSet(L.x, L.b), pairSet(L.x, L.c)}) {
        assert(!edge(g, m) && m != e);
        B.add(lo(m), hi(m));
    }
    int idx = sides.size();
    Mask base = bit(r) | e;
    auto cells = g.groups(g.all() & ~base & ~bit(a));
    if (!(base & bit(a)))
        cells.push_back(bit(a));
    bool active = false;
#ifdef AUDIT
    omissions(g, base, a, [&](Mask add) {
#else
    subsets(cells, highK - popcount(base), [&](Mask add) {
#endif
        Mask W = base | add;
        int k = popcount(W);
        if (k < lowK || g.n + 24 - k < lowN || g.n > highN)
            return;
        int l = g.edges(W), debt = 6 * k - 12 - l - d;
        if (debt > 8 || !allow(L, W))
            return;
        choices[k][d][max(0, debt)][bool(bit(r) & e)].push_back({idx, l, W});
        active = true;
    });
    if (!active)
        return;
#ifndef SIMPLE
    EACH(i, g.all()) EACH(j, rangeMask(i) & ~g.a[i] & ~B.a[i]) {
        if (d == 0) {
            B.add(i, j);
            continue;
        }
        G h = g;
        h.add(i, j);
        if (pinch(h, L.S))
            B.add(i, j);
    }
#endif
    sides.push_back(move(X));
}
Mask mapped(Mask W, const int *f) {
    Mask h = 0;
    EACH(i, W) h |= bit(f[i]);
    return h;
}
void complete(const Side &L, const Side &R, int *f, Mask T, int k, Counts &cnt) {
    const auto &g = L.g, &h = R.g;
    G z = g;
    EACH(i, h.all() & ~T) f[i] = z.n++;
    assert(z.n <= 44);
    EACH(i, h.all()) EACH(j, h.a[i] & rangeMask(i)) z.add(f[i], f[j]);
    if (pairSet(L.a, f[R.a]) != L.e)
        z.add(L.a, f[R.a]);
    if (z.slack() < 0)
        return;
    Mask right = mapped(h.all(), f);
    if (z.edges(g.all()) > 6 * g.n - 12 || z.edges(right) > 6 * h.n - 12)
        return;
    cnt.budget++;
    if (z.clique9(z.all()) || z.split() || k7trip(z))
        return;
    G full = z;
    full.add(L.p, L.q);
    if (full.clique9(full.all(), 10) || smaller(full))
        return;
    Seals S;
    if (!local(S, z))
        return;
    for (auto [gap, W] : L.seals)
        if (edge(z, gap) || !insert(S, z, gap, W))
            return;
    for (auto [gap, W] : R.seals) {
        Mask gap2 = mapped(gap, f);
        if (edge(z, gap2) || !insert(S, z, gap2, mapped(W, f)))
            return;
    }
    cnt.local++;
    if (!coarsen(z, S, true))
        return;
    cnt.kept++;
    cout << z.code() << " " << L.id << " " << R.id << " " << k;
    EACH(i, h.all()) cout << " " << f[i];
    cout << "\n";
}
void align(const Part &A, const Part &B, int k, bool flip, Counts &cnt) {
    auto &L = sides[A.id], &R = sides[B.id];
    auto &g = L.g, &h = R.g;
    Mask U = A.W, T = B.W;
    const int l = A.edges, j = B.edges;
    int need = 6 * k - 12 - L.d - R.d;
    bool privateTails = !(bit(L.a) & U) && !(bit(R.a) & T);
    need += privateTails;
    if (min(l, j) < need)
        return;
    int right = min({j - need, L.d, j - l + R.d}), left = right + l - j;
    if (min(left, right) < 0)
        return;
    if (!L.frames.empty() && !R.frames.empty()) {
        for (Mask M : L.frames)
            if (popcount(M & U) < 8)
                return;
        for (Mask M : R.frames)
            if (popcount(M & T) < 8)
                return;
    }
    int f[25], inv[25];
    fill_n(f, h.n, -1);
    fill_n(inv, g.n, -1);
    Mask src = 0, dst = 0;
    auto bridgeOK = [&](int i, int x) {
        if (i == R.a && x == L.a)
            return false;
        if (i == R.a && L.forbidden.has(x, L.a) && pairSet(x, L.a) != L.e)
            return false;
        if (x == L.a && R.forbidden.has(i, R.a) && pairSet(i, R.a) != R.e)
            return false;
        return true;
    };
    auto setpair = [&](int i, int x) {
        if (f[i] >= 0 || inv[x] >= 0)
            return f[i] == x;
        if (!bridgeOK(i, x))
            return false;
        EACH(y, src) {
            bool a = h.has(i, y), b = g.has(x, f[y]);
            if (a && !b) {
                if (L.forbidden.has(x, f[y]) || --right < 0)
                    return false;
            }
            if (b && !a) {
                if (R.forbidden.has(i, y) || --left < 0)
                    return false;
            }
        }
        f[i] = x;
        inv[x] = i;
        src |= bit(i);
        dst |= bit(x);
        return true;
    };
    if (!setpair(R.r, L.r) || !setpair(R.p, flip ? L.q : L.p) || !setpair(R.q, flip ? L.p : L.q))
        return;
    cnt.tried++;
    Mask dest[25], avail[25] = {};
    int n = 0;
    if ((U & ~dst) & bit(L.a))
        dest[n++] = bit(L.a);
    Mask free = U & ~dst & ~bit(L.a);
    while (free) {
        Mask C = 0;
        int x = lo(free);
        EACH(y, free) if (g.twins(x, y)) C |= bit(y);
        dest[n++] = C;
        free ^= C;
    }
    struct Group {
        Mask W;
        int choices;
    };
    Group groups[25];
    int num = 0;
    free = T & ~src;
    while (free) {
        Mask C = 0;
        int i = lo(free);
        EACH(y, free) if (h.twins(i, y) && (i == R.a) == (y == R.a)) C |= bit(y);
        free ^= C;
        int di = popcount(h.a[i] & T & ~src);
        Mask req = mapped(h.a[i] & src, f), ban = mapped(R.forbidden.a[i] & src, f);
        Mask possible = 0;
        for (int t = 0; t < n; t++) {
            int x = lo(dest[t]);
            if (!bridgeOK(i, x))
                continue;
            if ((req & L.forbidden.a[x]) || (ban & g.a[x]))
                continue;
            int dx = popcount(g.a[x] & U & ~dst);
            if (popcount(req & ~g.a[x]) + max(0, di - dx) > right ||
                popcount(g.a[x] & dst & ~req) + max(0, dx - di) > left)
                continue;
            possible |= bit(t);
        }
        if (!possible)
            return;
        EACH(y, C) avail[y] = possible;
        int score = popcount(possible) * 40 - popcount(C);
        int m = num++;
        while (m && groups[m - 1].choices > score) {
            groups[m] = groups[m - 1];
            --m;
        }
        groups[m] = {C, score};
    }
    int order[25], numSites = 0;
    bool next[25] = {};
    for (int i = 0; i < num; i++) {
        next[numSites] = true;
        EACH(y, groups[i].W) order[numSites++] = y;
    }
    auto rec = [&](auto &&self, int m, Mask used, Mask taken, int bl, int br, int from) -> void {
        if (m == numSites) {
            cnt.mapped++;
            complete(L, R, f, T, k, cnt);
            return;
        }
        int i = order[m];
        Mask req = mapped(h.a[i] & used, f), ban = mapped(R.forbidden.a[i] & used, f);
        EACH(t, avail[i] & ~rangeMask(next[m] ? 0 : from)) {
            Mask X = dest[t] & ~taken;
            if (!X)
                continue;
            int x = lo(X);
            if ((req & L.forbidden.a[x]) || (ban & g.a[x]))
                continue;
            int b = br - popcount(req & ~g.a[x]), a = bl - popcount(g.a[x] & taken & ~req);
            if (min(a, b) < 0)
                continue;
            f[i] = x;
            self(self, m + 1, used | bit(i), taken | bit(x), a, b, t);
        }
    };
    rec(rec, 0, src, dst, left, right, 0);
}
int main(int argc, char **argv) {
    if (argc > 2) {
        lowK = stoi(argv[1]);
        highK = stoi(argv[2]);
    }
    if (argc > 4) {
        lowN = stoi(argv[3]);
        highN = stoi(argv[4]);
    }
    assert(lowK >= 4 && highK <= 24);
    prepare();
    assert(lefts.size() == 11190);
    for (int i = 0; i < (int)lefts.size(); ++i)
        if (!repeated(i))
            init(i);
    cerr << "unique " << seen.size() << " active " << sides.size() << "\n";
    for (int k = lowK; k <= highK; k++) {
        for (int eq = 0; eq < 2; eq++)
            for (int d = 0; d <= 8; d++)
                for (int D = 0; D <= d; D++)
                    for (int x = 0; x <= D; x++)
                        for (int y = 0; y <= d; y++)
                            for (auto A : choices[k][d][x][eq])
                                for (auto B : choices[k][D][y][eq]) {
                                    if (d == D && A.id > B.id)
                                        continue;
                                    int n = sides[A.id].g.n + sides[B.id].g.n - k;
                                    if (n < lowN || n > highN)
                                        continue;
                                    auto &cnt = total[k][n];
                                    cnt.pairs++;
#ifdef AUDIT
                                    reverseMatch(B, A, k, false, cnt);
                                    reverseMatch(B, A, k, true, cnt);
#else
                                    align(A, B, k, false, cnt);
                                    align(A, B, k, true, cnt);
#endif
                                }
        cout.flush();
        for (int n = lowN; n <= highN; n++) {
            auto c = total[k][n];
            if (c.pairs)
                cerr << k << " " << n << " " << c.pairs << " " << c.tried << " " << c.mapped << " "
                     << c.budget << " " << c.local << " " << c.kept << "\n";
        }
        cerr << "end " << k << "\n";
    }
}
