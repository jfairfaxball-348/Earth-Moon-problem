// Moulding engine: keeps two labelled sphere triangulations (Earth and Moon) and flips borders,
// scoring a state by the exact number of partitions of its union into at most K independent sets.
// Zero partitions means the union needs K+1 colours. Biplanarity holds at every step by construction.
// Hits are reported as JSON lines; they are search output, not certificates (see earth_moon_mould.py).
//
// Usage: earth_moon_mould N K SEED SECONDS TEMPERATURE WALL MAXHITS [START_FILE KICKS [STALL]]
//        earth_moon_mould count K GRAPH_FILE   (partition and same-class counts, for testing)
//   TEMPERATURE < 0: accept every move (unguided control). WALL 1: refuse unions with chi_f > K.
//   STALL: moves without a new best before a restart. KICKS 0 ignores START_FILE.
//   START_FILE: "N" then 2N-4 oriented faces for each layer (three integers per face).
#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <random>
#include <string>
#include <vector>
using namespace std;
typedef uint32_t M;
typedef unsigned long long U;
static const int MAXN = 32;
static int n, K;
static mt19937_64 rng;
static int rnd(int k) { return int(rng() % U(k)); }
static double unif() { return (double(rng() >> 11) + 0.5) / 9007199254740992.0; }

struct Layer {
    int8_t nx[MAXN][MAXN];  // nx[u][v]: third corner of the face left of u->v, or -1
    vector<pair<int, int>> e;
    void clear() { for (auto& r : nx) for (auto& x : r) x = -1; e.clear(); }
    void face(int a, int b, int c) { nx[a][b] = c; nx[b][c] = a; nx[c][a] = b; }
    void list() { e.clear(); for (int u = 0; u < n; u++) for (int v = u + 1; v < n; v++) if (nx[u][v] >= 0) e.push_back({u, v}); }
    void random() {
        clear();
        vector<int> p(n);
        for (int i = 0; i < n; i++) p[i] = i;
        shuffle(p.begin(), p.end(), rng);
        vector<array<int, 3>> f = {{p[0], p[1], p[2]}, {p[1], p[0], p[2]}};
        for (int i = 3; i < n; i++) {
            int j = rnd(int(f.size()));
            auto t = f[j];
            f[j] = {t[0], t[1], p[i]};
            f.push_back({t[1], t[2], p[i]});
            f.push_back({t[2], t[0], p[i]});
        }
        for (auto& t : f) face(t[0], t[1], t[2]);
        list();
    }
    bool target(int i, int& a, int& b) const {
        int u = e[i].first, v = e[i].second;
        a = nx[u][v]; b = nx[v][u];
        return a != b && nx[a][b] < 0;
    }
    void flip(int i) {
        int u = e[i].first, v = e[i].second, a = nx[u][v], b = nx[v][u];
        nx[u][v] = nx[v][u] = -1;
        face(a, u, b); face(b, v, a);
        e[i] = {min(a, b), max(a, b)};
    }
    void relabel(int x, int y) {
        auto s = [&](int z) { return z == x ? y : z == y ? x : z; };
        Layer o = *this;
        for (int u = 0; u < n; u++) for (int v = 0; v < n; v++) nx[s(u)][s(v)] = o.nx[u][v] < 0 ? -1 : s(o.nx[u][v]);
        list();
    }
};

static Layer L[2];
static M adj[MAXN];
static void unite() {
    for (int u = 0; u < n; u++) adj[u] = 0;
    for (auto& l : L) for (auto& p : l.e) { adj[p.first] |= 1u << p.second; adj[p.second] |= 1u << p.first; }
}

// ---- exact partition count, memoised on (uncovered set, classes left)
struct Slot { U key; double val, fwd; uint32_t gen; };
static int bits_ = 15;  // memo table size, doubled on overflow
static size_t CAP = size_t(1) << bits_;
static vector<Slot> table_(CAP);
static uint32_t gen_ = 0;
static M A[MAXN];  // adjacency in counting order
static size_t used_;
static double bound_, tally_;  // tally_: partitions met so far on the current search path order
static bool over_;             // the tally passed the bound: unwind without storing
static int alpha_;  // largest independent set, so k classes cover at most k * alpha_ vertices
static void widest(M cand, int size) {
    if (size > alpha_) alpha_ = size;
    while (cand && size + __builtin_popcount(cand) > alpha_) { int w = __builtin_ctz(cand); cand &= cand - 1; widest(cand & ~A[w], size + 1); }
}
static vector<uint32_t> layerstates[MAXN + 1];  // table slots by classes left, for the forward pass
static double rec(M left, int k, bool top) {
    if (over_) return 0;
    if (!left) { over_ = ++tally_ > bound_; return 1; }
    if (!k) return 0;
    if (k == 1) {
        for (M m = left; m; m &= m - 1) if (A[__builtin_ctz(m)] & left) return 0;
        over_ = ++tally_ > bound_;
        return 1;
    }
    int need = __builtin_popcount(left) - (k - 1) * alpha_;  // the next class must cover this many
    if (need > alpha_) return 0;
    U key = (U(left) << 5) | U(k);
    size_t h = 0;
    if (!top) {
        h = size_t((key * 0x9E3779B97F4A7C15ull) >> (64 - bits_));
        while (table_[h].gen == gen_) { if (table_[h].key == key) { tally_ += table_[h].val; over_ = tally_ > bound_; return table_[h].val; } h = (h + 1) & (CAP - 1); }
    }
    int v = __builtin_ctz(left);
    double total = 0;
    // every independent set containing v inside left
    M cand[MAXN], setm[MAXN]; int d = 0;
    cand[0] = left & ~A[v] & ~(1u << v); setm[0] = 1u << v;
    if (need <= 1) total += rec(left & ~setm[0], k - 1, false);
    while (d >= 0) {
        if (!cand[d]) { d--; continue; }
        if (d + 1 + __builtin_popcount(cand[d]) < need) { d--; continue; }
        int w = __builtin_ctz(cand[d]);
        cand[d] &= cand[d] - 1;
        cand[d + 1] = cand[d] & ~A[w]; setm[d + 1] = setm[d] | 1u << w;
        d++;
        if (d + 1 >= need) total += rec(left & ~setm[d], k - 1, false);
        if (over_) return total;
    }
    if (!top && !over_ && used_ < CAP / 2) {
        h = size_t((key * 0x9E3779B97F4A7C15ull) >> (64 - bits_));
        while (table_[h].gen == gen_) h = (h + 1) & (CAP - 1);
        table_[h] = {key, total, 0, gen_}; used_++;
        if (total > 0) layerstates[k].push_back(uint32_t(h));
    }
    return total;
}
static int ord_[MAXN], size_;
// Partitions of the graph g on the vertex set `alive` into at most K independent sets.
// Exact when the result is at most `bound`; otherwise some value above `bound`.
static double count(const M* g, M alive, double bound) {
    // order: most neighbours already placed first, then degree
    int pos[MAXN]; M placed = 0;
    size_ = __builtin_popcount(alive);
    for (int i = 0; i < size_; i++) {
        int b = -1, bs = -1;
        for (M m = alive & ~placed; m; m &= m - 1) {
            int v = __builtin_ctz(m), s = 64 * __builtin_popcount(g[v] & placed) + __builtin_popcount(g[v] & alive);
            if (s > bs) bs = s, b = v;
        }
        ord_[i] = b; pos[b] = i; placed |= 1u << b;
    }
    for (int i = 0; i < size_; i++) { A[i] = 0; for (M m = g[ord_[i]] & alive; m; m &= m - 1) A[i] |= 1u << pos[__builtin_ctz(m)]; }
    gen_++; used_ = 0; bound_ = bound;
    for (auto& l : layerstates) l.clear();
    alpha_ = 0; widest((1u << size_) - 1, 0);
    tally_ = 0; over_ = false;
    double total = rec((1u << size_) - 1, K, true);
    return over_ ? tally_ : total;
}

// same_[u][v]: in how many partitions u and v share a class. Call straight after an exact count.
// Returns false when the memo table overflowed.
static double same_[MAXN][MAXN];
static Slot* find(M left, int k) {
    U key = (U(left) << 5) | U(k); size_t h = size_t((key * 0x9E3779B97F4A7C15ull) >> (64 - bits_));
    while (table_[h].gen == gen_) { if (table_[h].key == key) return &table_[h]; h = (h + 1) & (CAP - 1); }
    return nullptr;
}
static void credit(M s, double w) {
    for (; s; s &= s - 1) { int a = ord_[__builtin_ctz(s)]; for (M m = s & (s - 1); m; m &= m - 1) { int b = ord_[__builtin_ctz(m)]; same_[a][b] += w; same_[b][a] += w; } }
}
static void expand(M left, int k, double g) {
    int v = __builtin_ctz(left), d = 0; M cand[MAXN], setm[MAXN];
    auto use = [&](M s) {
        M rest = left & ~s;
        if (!rest) { credit(s, g); return; }
        if (k == 1) return;
        if (k == 2) { for (M m = rest; m; m &= m - 1) if (A[__builtin_ctz(m)] & rest) return; credit(s, g); credit(rest, g); return; }
        Slot* t = find(rest, k - 1);
        if (t && t->val > 0) { credit(s, g * t->val); t->fwd += g; }
    };
    cand[0] = left & ~A[v] & ~(1u << v); setm[0] = 1u << v; use(setm[0]);
    while (d >= 0) {
        if (!cand[d]) { d--; continue; }
        int w = __builtin_ctz(cand[d]); cand[d] &= cand[d] - 1;
        cand[d + 1] = cand[d] & ~A[w]; setm[d + 1] = setm[d] | 1u << w; d++; use(setm[d]);
    }
}
static bool pairs() {
    for (auto& r : same_) for (auto& x : r) x = 0;
    if (used_ >= CAP / 2) return false;
    expand((1u << size_) - 1, K, 1);
    for (int k = K - 1; k >= 2; k--) for (uint32_t h : layerstates[k]) if (table_[h].fwd > 0) expand(M(table_[h].key >> 5), k, table_[h].fwd);
    return true;
}
static void grow() { if (bits_ < 24) { bits_++; CAP *= 2; table_.assign(CAP, Slot()); gen_ = 0; } }
static double full(double bound) {
    for (;;) {
        double x = count(adj, (1u << n) - 1, bound);
        if (used_ < CAP / 2 || bits_ >= 24) return x;
        grow();
    }
}

// ---- fractional chromatic number (floating point, for steering only)
static vector<M> mis;
static void bk(M r, M p, M x) {
    if (!p && !x) { mis.push_back(r); return; }
    int best = -1; M cover = 0;
    for (M m = p | x; m; m &= m - 1) { int u = __builtin_ctz(m); M c = p & ~adj[u] & ~(1u << u); if (__builtin_popcount(c) > best) best = __builtin_popcount(c), cover = c; }
    for (M m = p & ~cover; m; m &= m - 1) {
        int v = __builtin_ctz(m); M nb = ~adj[v] & ~(1u << v);
        bk(r | 1u << v, p & nb, x & nb); p &= ~(1u << v); x |= 1u << v;
    }
}
static double chi_f(double stop) {
    mis.clear(); bk(0, (1u << n) - 1, 0);
    int m = int(mis.size()), w = n + 1;
    // max sum y, y(S) <= 1: tableau over nonbasic columns
    vector<double> t(size_t(m + 1) * w);
    for (int i = 0; i < m; i++) { for (int j = 0; j < n; j++) t[i * w + j] = mis[i] >> j & 1; t[i * w + n] = 1 + 1e-7 * unif(); }
    for (int j = 0; j < n; j++) t[m * w + j] = -1;
    for (int it = 0; it < 5000; it++) {
        int c = -1; double lo = -1e-9;
        for (int j = 0; j < n; j++) if (t[m * w + j] < lo) lo = t[m * w + j], c = j;
        if (c < 0) break;
        int r = -1; double q = 1e300;
        for (int i = 0; i < m; i++) if (t[i * w + c] > 1e-9) { double z = t[i * w + n] / t[i * w + c]; if (z < q) q = z, r = i; }
        double p = t[r * w + c]; t[r * w + c] = 1;
        for (int j = 0; j < w; j++) t[r * w + j] /= p;
        for (int i = 0; i <= m; i++) if (i != r) {
            double f = t[i * w + c]; if (f == 0) continue;
            t[i * w + c] = 0;
            for (int j = 0; j < w; j++) t[i * w + j] -= f * t[r * w + j];
        }
        if (t[m * w + n] > stop) break;
    }
    return t[m * w + n];
}

static void out(const char* kind, double secs, U moves, double x) {
    printf("{\"kind\":\"%s\",\"n\":%d,\"k\":%d,\"seconds\":%.2f,\"moves\":%llu,\"chi_f\":%.6f,\"faces\":[", kind, n, K, secs, moves, x);
    for (int l = 0; l < 2; l++) {
        printf(l ? ",[" : "["); bool c = false;
        for (int u = 0; u < n; u++) for (int v = 0; v < n; v++) { int w = L[l].nx[u][v]; if (w > u && v > u) { printf(c ? ",[%d,%d,%d]" : "[%d,%d,%d]", u, v, w); c = true; } }
        printf("]");
    }
    printf("]}\n"); fflush(stdout);
}

int main(int c, char** v) {
    if (c == 4 && string(v[1]) == "count") {  // count K FILE ("N M" then M edges): total, then same-class pairs
        K = atoi(v[2]); ifstream f(v[3]); int m; f >> n >> m;
        for (int i = 0; i < m; i++) { int a, b; f >> a >> b; adj[a] |= 1u << b; adj[b] |= 1u << a; }
        printf("%.0f\n", full(1e300));
        if (!pairs()) return 6;
        for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) if (same_[a][b] > 0) printf("%d %d %.0f\n", a, b, same_[a][b]);
        return 0;
    }
    if (c < 8) { fprintf(stderr, "usage: N K SEED SECONDS TEMPERATURE WALL MAXHITS [START KICKS [STALL]]\n"); return 2; }
    n = atoi(v[1]); K = atoi(v[2]); rng.seed(strtoull(v[3], 0, 10));
    double limit = atof(v[4]), T = atof(v[5]); int wall = atoi(v[6]), maxhits = atoi(v[7]);
    if (n < 5 || n > 31 || K < 2 || K > 31) { fprintf(stderr, "need 5 <= N <= 31 and 2 <= K <= 31\n"); return 2; }
    auto t0 = chrono::steady_clock::now();
    auto secs = [&] { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
    Layer S[2]; int kicks = 0;
    if (c > 9 && atoi(v[9]) > 0) {
        ifstream f(v[8]); int m; f >> m; if (m != n) return 3;
        for (auto& l : S) { l.clear(); for (int i = 0; i < 2 * n - 4; i++) { int a, b, d; f >> a >> b >> d; l.face(a, b, d); } l.list(); if (int(l.e.size()) != 3 * n - 6) return 4; }
        kicks = atoi(v[9]);
    }
    U stall = c > 10 ? strtoull(v[10], 0, 10) : 200000, accepted = 0, moves = 0, evals = 0, walls = 0, starts = 0; int hits = 0; double best = 1e300, sumbest = 0;
    while (secs() < limit && hits < maxhits) {
        starts++;
        if (kicks) {
            L[0] = S[0]; L[1] = S[1];
            for (int i = 0; i < kicks;) { Layer& l = L[rnd(2)]; int j = rnd(int(l.e.size())), a, b; if (l.target(j, a, b)) l.flip(j), i++; }
        } else { L[0].random(); L[1].random(); }
        unite();
        double cur = full(1e300), low = cur; U last = moves;
        if (cur == 0) continue;  // the start is itself a hit: draw another
        bool known = pairs();
        while (secs() < limit && moves - last < stall) {
            moves++;
            int l = rnd(2);
            double lim = T < 0 ? 1e300 : exp(log(1 + cur) - T * log(unif())) - 1, now;
            if (rnd(200) == 0 || !known) {  // swap two labels on one map, or a flip without pair data
                Layer keep = L[l];
                if (known) { int x = rnd(n), y = rnd(n); if (x == y) continue; L[l].relabel(x, y); }
                else { int i = rnd(int(L[l].e.size())), a, b; if (!L[l].target(i, a, b)) continue; L[l].flip(i); }
                unite(); evals++; now = full(lim);
                if (now > lim || (now == 0 && wall && chi_f(K + 1e-4) > K + 1e-4)) { if (now == 0) walls++; L[l] = keep; unite(); continue; }
            } else {
                int i = rnd(int(L[l].e.size())), a, b;
                if (!L[l].target(i, a, b)) continue;
                int u = L[l].e[i].first, v = L[l].e[i].second;
                bool lost = L[1 - l].nx[u][v] < 0;  // the old border exists on this map only
                now = cur - (adj[a] >> b & 1 ? 0 : same_[a][b]);
                if (now > lim) continue;            // the new border kills too few colourings
                if (lost) {                         // colourings let back in: u and v share a class
                    M g[MAXN]; copy(adj, adj + n, g);
                    g[a] |= 1u << b; g[b] |= 1u << a;
                    M nb = (g[u] | g[v]) & ~(1u << u | 1u << v);
                    for (int x = 0; x < n; x++) { g[x] &= ~(1u << v | 1u << u); if (nb >> x & 1) g[x] |= 1u << u; }
                    g[u] = nb; evals++;
                    now += count(g, ((1u << n) - 1) & ~(1u << v), lim - now);
                    if (used_ >= CAP / 2) grow();
                    if (now > lim) continue;
                }
                L[l].flip(i); unite();
                if (now < 0.5 && wall && chi_f(K + 1e-4) > K + 1e-4) { walls++; int j = i; L[l].flip(j); unite(); continue; }
            }
            if (now < 0.5) {
                if (full(1e300) != 0) { fprintf(stderr, "count mismatch\n"); return 5; }
                out("hit", secs(), moves, chi_f(1e9)); hits++; low = 0; break;
            }
            double check = full(1e300);  // exact recount: also feeds pairs()
            if (fabs(check - now) > 1e-6 * check) { fprintf(stderr, "count mismatch %.0f %.0f\n", check, now); return 5; }
            cur = check; accepted++; known = pairs();
            if (cur < low) low = cur, last = moves;
        }
        best = min(best, low); sumbest += log10(1 + low);
    }
    printf("{\"kind\":\"end\",\"n\":%d,\"k\":%d,\"seconds\":%.1f,\"moves\":%llu,\"evals\":%llu,\"accepted\":%llu,\"starts\":%llu,\"hits\":%d,\"easy_refused\":%llu,\"best_count\":%.0f,\"mean_log10_best\":%.2f}\n",
           n, K, secs(), moves, evals, accepted, starts, hits, walls, best, sumbest / max<U>(1, starts));
}
