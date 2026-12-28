// Moulding engine: keeps two labelled sphere triangulations (Earth and Moon) and flips borders,
// scoring a state by the exact number of partitions of its union into at most K independent sets.
// Zero partitions means the union needs K+1 colours. Biplanarity holds at every step by construction.
// Hits are reported as JSON lines; they are search output, not certificates (see earth_moon_mould.py).
// Run it without arguments for usage. Exact counting is practical up to about 24 vertices.
#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <map>
#include <random>
#include <string>
#include <vector>
#ifdef _MSC_VER
#include <intrin.h>
static inline int low_bit(unsigned x) { unsigned long i; _BitScanForward(&i, x); return int(i); }
static inline int bits(unsigned x) { return int(__popcnt(x)); }
#else
static inline int low_bit(unsigned x) { return __builtin_ctz(x); }
static inline int bits(unsigned x) { return __builtin_popcount(x); }
#endif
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
    void insert(int w) {  // put the new country w inside a random face
        int i = rnd(int(e.size())), a = e[i].first, b = e[i].second;
        if (rnd(2)) swap(a, b);
        int d = nx[a][b];
        face(a, b, w); face(b, d, w); face(d, a, w); list();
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
static const int MAXBITS = 22;  // at most 128 MB of memo
static double bound_, tally_;  // tally_: partitions met so far on the current search path order
static bool over_;             // the tally passed the bound: unwind without storing
static bool heavy_;            // the count ran past its time allowance; its value means nothing
static double allowance_ = 5;  // seconds for one count
static U nodes_;
static chrono::steady_clock::time_point began_;
static int alpha_;  // largest independent set, so k classes cover at most k * alpha_ vertices
static void widest(M cand, int size) {
    if (size > alpha_) alpha_ = size;
    while (cand && size + bits(cand) > alpha_) { int w = low_bit(cand); cand &= cand - 1; widest(cand & ~A[w], size + 1); }
}
static vector<uint32_t> layerstates[MAXN + 1];  // table slots by classes left, for the forward pass
static double rec(M left, int k, bool top) {
    if (over_) return 0;
    if (!(++nodes_ & 0x3FFF) && chrono::duration<double>(chrono::steady_clock::now() - began_).count() > allowance_) { heavy_ = over_ = true; return 0; }
    if (!left) { over_ = ++tally_ > bound_; return 1; }
    if (!k) return 0;
    if (k == 1) {
        for (M m = left; m; m &= m - 1) if (A[low_bit(m)] & left) return 0;
        over_ = ++tally_ > bound_;
        return 1;
    }
    int need = bits(left) - (k - 1) * alpha_;  // the next class must cover this many
    if (need > alpha_) return 0;
    U key = (U(left) << 5) | U(k);
    size_t h = 0;
    if (!top) {
        h = size_t((key * 0x9E3779B97F4A7C15ull) >> (64 - bits_));
        while (table_[h].gen == gen_) { if (table_[h].key == key) { tally_ += table_[h].val; over_ = tally_ > bound_; return table_[h].val; } h = (h + 1) & (CAP - 1); }
    }
    int v = low_bit(left);
    double total = 0;
    // every independent set containing v inside left
    M cand[MAXN], setm[MAXN]; int d = 0;
    cand[0] = left & ~A[v] & ~(1u << v); setm[0] = 1u << v;
    if (need <= 1) total += rec(left & ~setm[0], k - 1, false);
    while (d >= 0) {
        if (!cand[d]) { d--; continue; }
        if (d + 1 + bits(cand[d]) < need) { d--; continue; }
        int w = low_bit(cand[d]);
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
    // order: keep few unplaced vertices that miss an edge to a placed one, so few distinct subsets arise
    int pos[MAXN]; M placed = 0, open = 0;
    size_ = bits(alive);
    for (int i = 0; i < size_; i++) {
        int b = -1, bs = -100000;
        for (M m = alive & ~placed; m; m &= m - 1) {
            int v = low_bit(m);
            M non = alive & ~placed & ~g[v] & ~(1u << v);
            int x = -64 * bits((open | non) & ~(1u << v)) - bits(non);
            if (x > bs) bs = x, b = v;
        }
        ord_[i] = b; pos[b] = i; placed |= 1u << b; open = (open | (alive & ~g[b])) & ~placed;
    }
    for (int i = 0; i < size_; i++) { A[i] = 0; for (M m = g[ord_[i]] & alive; m; m &= m - 1) A[i] |= 1u << pos[low_bit(m)]; }
    gen_++; used_ = 0; bound_ = bound;
    for (auto& l : layerstates) l.clear();
    alpha_ = 0; widest((1u << size_) - 1, 0);
    tally_ = 0; over_ = heavy_ = false; nodes_ = 0; began_ = chrono::steady_clock::now();
    double total = rec((1u << size_) - 1, K, true);
    return heavy_ ? 1e300 : over_ ? tally_ : total;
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
    for (; s; s &= s - 1) { int a = ord_[low_bit(s)]; for (M m = s & (s - 1); m; m &= m - 1) { int b = ord_[low_bit(m)]; same_[a][b] += w; same_[b][a] += w; } }
}
static void expand(M left, int k, double g) {
    int v = low_bit(left), d = 0; M cand[MAXN], setm[MAXN];
    auto use = [&](M s) {
        M rest = left & ~s;
        if (!rest) { credit(s, g); return; }
        if (k == 1) return;
        if (k == 2) { for (M m = rest; m; m &= m - 1) if (A[low_bit(m)] & rest) return; credit(s, g); credit(rest, g); return; }
        Slot* t = find(rest, k - 1);
        if (t && t->val > 0) { credit(s, g * t->val); t->fwd += g; }
    };
    cand[0] = left & ~A[v] & ~(1u << v); setm[0] = 1u << v; use(setm[0]);
    while (d >= 0) {
        if (!cand[d]) { d--; continue; }
        int w = low_bit(cand[d]); cand[d] &= cand[d] - 1;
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
static void grow() { if (bits_ < MAXBITS) { bits_++; CAP *= 2; table_.assign(CAP, Slot()); gen_ = 0; } }
static double full(double bound) {
    for (;;) {
        double x = count(adj, (1u << n) - 1, bound);
        if (heavy_ || used_ < CAP / 2 || bits_ >= MAXBITS) return x;
        grow();
    }
}

// ---- fractional chromatic number (floating point, for steering only)
static vector<M> mis;
static void bk(M r, M p, M x) {
    if (!p && !x) { mis.push_back(r); return; }
    int best = -1; M cover = 0;
    for (M m = p | x; m; m &= m - 1) { int u = low_bit(m); M c = p & ~adj[u] & ~(1u << u); if (bits(c) > best) best = bits(c), cover = c; }
    for (M m = p & ~cover; m; m &= m - 1) {
        int v = low_bit(m); M nb = ~adj[v] & ~(1u << v);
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

static void out(const char* kind, double secs, U moves, double x, double count, const Layer* P) {
    printf("{\"kind\":\"%s\",\"n\":%d,\"k\":%d,\"seconds\":%.2f,\"moves\":%llu,\"chi_f\":%.6f,\"count\":%.0f,\"faces\":[", kind, n, K, secs, moves, x, count);
    for (int l = 0; l < 2; l++) {
        printf(l ? ",[" : "["); bool c = false;
        for (int u = 0; u < n; u++) for (int v = 0; v < n; v++) { int w = P[l].nx[u][v]; if (w > u && v > u) { printf(c ? ",[%d,%d,%d]" : "[%d,%d,%d]", u, v, w); c = true; } }
        printf("]");
    }
    printf("]}\n"); fflush(stdout);
}

static const char* USAGE =
    "earth_moon_mould run key=value ...\n"
    "  k        colours to defeat (8 is the control, 9 the real target)\n"
    "  n        vertices of a random start; or start=FILE: N, then 2N-4 oriented faces per layer\n"
    "  seed, seconds, temp (negative: accept every move), stall (moves without a new best before a restart)\n"
    "  wall=1   refuse unions whose fractional chromatic number exceeds k\n"
    "  hits     stop after this many\n"
    "  kicks    random flips made to the start before moulding; grow: vertices added to it first\n"
    "  chain=1  continue from each hit instead of the original start\n"
    "  allow    seconds allowed for one count\n"
    "earth_moon_mould count K FILE   (N M, then M edges: partition count, then same-class pair counts)\n";

int main(int c, char** v) {
    if (c == 4 && !strcmp(v[1], "count")) {
        K = atoi(v[2]); ifstream f(v[3]); int m; f >> n >> m;
        for (int i = 0; i < m; i++) { int a, b; f >> a >> b; adj[a] |= 1u << b; adj[b] |= 1u << a; }
        allowance_ = 60; double total = full(1e300);
        if (heavy_) { printf("heavy\n"); return 0; }
        printf("%.0f\n", total);
        if (!pairs()) return 6;
        for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) if (same_[a][b] > 0) printf("%d %d %.0f\n", a, b, same_[a][b]);
        return 0;
    }
    if (c < 3 || strcmp(v[1], "run")) { fputs(USAGE, stderr); return 2; }
    map<string, string> o = {{"k", "8"}, {"n", "0"}, {"start", ""}, {"seed", "1"}, {"seconds", "20"}, {"temp", "0.15"}, {"stall", "200000"},
                             {"wall", "0"}, {"hits", "1"}, {"kicks", "0"}, {"grow", "0"}, {"chain", "0"}, {"allow", "5"}};
    for (int i = 2; i < c; i++) {
        string a = v[i]; size_t q = a.find('=');
        if (q == string::npos || !o.count(a.substr(0, q))) { fprintf(stderr, "unknown option %s\n%s", v[i], USAGE); return 2; }
        o[a.substr(0, q)] = a.substr(q + 1);
    }
    auto num = [&](const char* key) { return atof(o[key].c_str()); };
    K = int(num("k")); n = int(num("n")); rng.seed(U(num("seed")));
    double limit = num("seconds"), T = num("temp"); allowance_ = num("allow");
    int wall = int(num("wall")), maxhits = int(num("hits")), kicks = int(num("kicks")), extra = int(num("grow")), chain = int(num("chain"));
    U stall = U(num("stall"));
    auto t0 = chrono::steady_clock::now();
    auto secs = [&] { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
    Layer S[2]; bool given = !o["start"].empty();
    if (given) {
        ifstream f(o["start"]);
        if (!(f >> n) || n < 5 || n + extra > 31) { fprintf(stderr, "bad start file\n"); return 3; }
        for (auto& l : S) {
            l.clear();
            for (int i = 0; i < 2 * n - 4; i++) { int a, b, d; if (!(f >> a >> b >> d) || min({a, b, d}) < 0 || max({a, b, d}) >= n) return 4; l.face(a, b, d); }
            l.list(); if (int(l.e.size()) != 3 * n - 6) { fprintf(stderr, "start is not a triangulation\n"); return 4; }
        }
        n += extra;
    }
    if (n < 5 || n > 31 || K < 2 || K > 31) { fprintf(stderr, "need 5 <= n <= 31 and 2 <= k <= 31\n"); return 2; }
    U accepted = 0, moves = 0, evals = 0, walls = 0, starts = 0, heavies = 0; int hits = 0; double best = 1e300; Layer B[2];
    while (secs() < limit && hits < maxhits) {
        starts++;
        if (given) {
            L[0] = S[0]; L[1] = S[1];
            if (!(chain && hits)) for (int w = n - extra; w < n; w++) for (auto& l : L) l.insert(w);
            for (int i = 0; i < kicks;) { Layer& l = L[rnd(2)]; int j = rnd(int(l.e.size())), a, b; if (l.target(j, a, b)) l.flip(j), i++; }
        } else { L[0].random(); L[1].random(); }
        unite();
        double cur = full(1e300);
        if (heavy_) { if (++heavies >= 5 && best == 1e300) break; continue; }
        if (cur == 0) {  // the start itself needs more than K colours
            double x = chi_f(1e9);
            if (wall && x > K + 1e-4) { walls++; continue; }
            out("hit", secs(), moves, x, 0, L); hits++;
            if (chain) { S[0] = L[0]; S[1] = L[1]; }
            continue;
        }
        double low = cur; U last = moves;
        if (cur < best) best = cur, B[0] = L[0], B[1] = L[1];
        bool known = pairs();
        while (secs() < limit && moves - last < stall) {
            moves++;
            int l = rnd(2), i = -1;
            double lim = T < 0 ? 1e299 : exp(log(1 + cur) - T * log(unif())) - 1, now;
            Layer keep;
            if (rnd(200) == 0 || !known) {  // swap two labels on one map, or a flip without pair data
                keep = L[l];
                if (known) { int x = rnd(n), y = rnd(n); if (x == y) continue; L[l].relabel(x, y); }
                else { int j = rnd(int(L[l].e.size())), a, b; if (!L[l].target(j, a, b)) continue; L[l].flip(j); }
                unite(); evals++; now = full(lim);
                if (now > lim || heavy_) { L[l] = keep; unite(); continue; }
            } else {
                i = rnd(int(L[l].e.size())); int a, b;
                if (!L[l].target(i, a, b)) continue;
                int u = L[l].e[i].first, w = L[l].e[i].second;
                now = cur - (adj[a] >> b & 1 ? 0 : same_[a][b]);
                if (now > lim) continue;            // the new border kills too few colourings
                if (L[1 - l].nx[u][w] < 0) {        // colourings let back in: u and w share a class
                    M g[MAXN]; copy(adj, adj + n, g);
                    g[a] |= 1u << b; g[b] |= 1u << a;
                    M nb = (g[u] | g[w]) & ~(1u << u | 1u << w);
                    for (int x = 0; x < n; x++) { g[x] &= ~(1u << w | 1u << u); if (nb >> x & 1) g[x] |= 1u << u; }
                    g[u] = nb; evals++;
                    now += count(g, ((1u << n) - 1) & ~(1u << w), lim - now);
                    if (used_ >= CAP / 2) grow();
                    if (now > lim) continue;
                }
                L[l].flip(i); unite();
            }
            auto undo = [&] { if (i >= 0) L[l].flip(i); else L[l] = keep; unite(); };
            if (now < 0.5) {
                double x = chi_f(wall ? K + 1e-4 : 1e9);
                if (wall && x > K + 1e-4) { walls++; undo(); if (i < 0) { full(1e300); known = pairs(); } continue; }
                double again = full(1e300);
                if (again != 0) { if (heavy_) { undo(); full(1e300); known = pairs(); continue; } fprintf(stderr, "count mismatch\n"); return 5; }
                out("hit", secs(), moves, x, 0, L); hits++; low = 0;
                if (chain) { S[0] = L[0]; S[1] = L[1]; }
                break;
            }
            double check = full(1e300);  // exact recount: also feeds pairs()
            if (heavy_) { heavies++; break; }
            if (fabs(check - now) > 1e-6 * check) { fprintf(stderr, "count mismatch %.0f %.0f\n", check, now); return 5; }
            cur = check; accepted++; known = pairs();
            if (cur < low) low = cur, last = moves;
            if (cur < best) best = cur, B[0] = L[0], B[1] = L[1];
        }
    }
    if (best < 1e300) { copy(B, B + 2, L); unite(); out("best", secs(), moves, chi_f(1e9), best, L); }
    printf("{\"kind\":\"end\",\"n\":%d,\"k\":%d,\"seconds\":%.1f,\"moves\":%llu,\"evals\":%llu,\"accepted\":%llu,\"starts\":%llu,\"hits\":%d,\"easy_refused\":%llu,\"heavy\":%llu,\"best_count\":%.0f}\n",
           n, K, secs(), moves, evals, accepted, starts, hits, walls, heavies, best < 1e300 ? best : -1);
}
