// apex_anneal: search for K2 v R with chi(R) > k - 2 that is biplanar up to J extra edges.
//
// State: two labelled triangulations T0, T1 of the sphere on n vertices and J extra edges. U is
// their union. Vertices n-2 and n-1 are the apices, and R is U on the other h = n - 2 vertices.
//   T    = number of partitions of V(R) into at most k - 2 independent sets
//   miss = number of the 2h + 1 join edges (apex to R, and between the apices) that U lacks
// The energy is log(1 + T) + LAMBDA * miss. A state with T = miss = 0 is a graph K2 v R with
// chi >= k + 1 whose edges lie in two triangulations plus the J extra edges.
//
// This differs from frac_anneal with apices = 2 in two ways. A move may break the join at a price,
// where frac_anneal rejects it. And partitions are counted on R alone, with pa2's explicit list:
// adding an edge filters the list, removing one enumerates the partitions that put its ends together.
//
// F asks for chi_f(K2 v R) <= F (use 99 for no test). The LP runs only when T = 0: for T >= 1 the
// graph R is (k-2)-colourable, so chi_f(R) <= k - 2. A move to T = 0 that breaks the bound is rejected.
// If the join is complete after such a move, the state is still a graph with chi >= k + 1. It is written
// to PREFIX-over-<i>.txt and counted before the move is rejected.
//
// usage: apex_anneal n k F W J LAMBDA Thi Tlo perRunSeconds runs seed PREFIX
//   W caps the clique number of K2 v R (99 for none). Each restart ends at T = miss = 0 or when its
//   processor time is up. Zeros are written to PREFIX-<run>.txt and the best other state to PREFIX-best.txt:
//   first line "n m T", then "layer u v", with layer 2 for the extra edges.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <string>
#include <vector>
using namespace std;
typedef uint64_t u64; typedef uint32_t u32; typedef uint8_t u8; typedef long long ll;
typedef pair<int, int> Edge;

struct Rng {
  u64 s;
  Rng(u64 x) : s(x * 0x9E3779B97F4A7C15ULL ^ 0xD1B54A32D192ED03ULL) { if (!s) s = 1; for (int i = 0; i < 8; i++) next(); }
  u64 next() { s ^= s << 13; s ^= s >> 7; s ^= s << 17; return s; }
  u32 below(u32 n) { return (u32)(((next() >> 32) * (u64)n) >> 32); }
  double unit() { return (next() >> 11) * (1.0 / 9007199254740992.0); }
};

static const int MAXN = 40, CAP = 600000;

// A triangulation: apex[a][b] is the third corner of the face on the left of a -> b, or -1.
struct Tri {
  int n, m, eu[3 * MAXN], ev[3 * MAXN]; int8_t apex[MAXN][MAXN];
  void clear(int n_) { n = n_; m = 0; memset(apex, -1, sizeof apex); }
  void addtri(int a, int b, int c) { apex[a][b] = c; apex[b][c] = a; apex[c][a] = b; }
  void edges() { m = 0; for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if (apex[i][j] >= 0) { eu[m] = i; ev[m++] = j; } }
  bool has(int a, int b) const { return apex[a][b] >= 0; }
  void flip(int e, int a, int b, int c, int d) {
    apex[a][b] = apex[b][a] = -1; apex[a][d] = c; apex[d][c] = a; apex[c][a] = d;
    apex[b][c] = d; apex[c][d] = b; apex[d][b] = c; eu[e] = c; ev[e] = d;
  }
  // x joined to all other vertices, the outside of that wheel a fan
  void wheel(int n_, int x, Rng &r) {
    clear(n_); vector<int> p; for (int v = 0; v < n; v++) if (v != x) p.push_back(v);
    int m_ = p.size(); for (int i = m_ - 1; i > 0; i--) swap(p[i], p[r.below(i + 1)]);
    for (int i = 0; i < m_; i++) addtri(x, p[i], p[(i + 1) % m_]);
    for (int i = 1; i <= m_ - 2; i++) addtri(p[0], p[i + 1], p[i]);
    edges();
  }
};

static int n, h, K; static u64 adj[MAXN], REST;
static u8 col[MAXN][CAP], ncol[MAXN][CAP], cur[MAXN], keep[CAP]; static int np, nn;
static u64 cls[16]; static ll room, cntr;

// Partitions of unc into the open classes and up to K - open new ones. c0..c3 hold, bit-sliced, the
// number of open classes each vertex of unc can still join. Counts up to room, or stores in ncol.
template <bool STORE> static bool rec(u64 unc, int open, u64 c0, u64 c1, u64 c2, u64 c3) {
  if (!unc) {
    if (!STORE) return ++cntr <= room;
    if (nn >= CAP) return false;
    for (int v = 0; v < h; v++) ncol[v][nn] = cur[v];
    nn++; return true;
  }
  u64 zero = unc & ~(c0 | c1 | c2 | c3); bool fresh = open < K;
  if (zero && !fresh) return true;
  if (!STORE && !(unc & (unc - 1))) {
    int v = __builtin_ctzll(unc);
    cntr += (int)((c0 >> v & 1) | (c1 >> v & 1) << 1 | (c2 >> v & 1) << 2 | (c3 >> v & 1) << 3) + fresh;
    return cntr <= room;
  }
  u64 pick = zero;
  if (!pick) pick = c0 & ~(c1 | c2 | c3);
  if (!pick) pick = ~c0 & c1 & ~(c2 | c3);
  if (!pick) pick = c0 & c1 & ~(c2 | c3);
  if (!pick) pick = ~c0 & ~c1 & c2 & ~c3;
  if (!pick) pick = unc;
  int v = __builtin_ctzll(pick), bd = -1;
  if (pick & (pick - 1)) for (u64 q = pick; q; q &= q - 1) { int x = __builtin_ctzll(q), d = __builtin_popcountll(adj[x] & unc); if (d > bd) { bd = d; v = x; } }
  u64 r = unc & ~(1ULL << v), a0 = c0 & r, a1 = c1 & r, a2 = c2 & r, a3 = c3 & r;
  if (!zero) for (int j = 0; j < open; j++) if (!(cls[j] >> v & 1)) {
    u64 s = cls[j], x = r & adj[v] & ~s, t = ~a0 & x, t2 = ~a1 & t, t3 = ~a2 & t2;
    cls[j] = s | adj[v]; cur[v] = j; bool ok = rec<STORE>(r, open, a0 ^ x, a1 ^ t, a2 ^ t2, a3 ^ t3); cls[j] = s;
    if (!ok) return false;
  }
  if (fresh) {
    u64 s = cls[open], x = r & ~adj[v], t = a0 & x, t2 = a1 & t, t3 = a2 & t2;
    cls[open] = adj[v]; cur[v] = open; bool ok = rec<STORE>(r, open + 1, a0 ^ x, a1 ^ t, a2 ^ t2, a3 ^ t3); cls[open] = s;
    if (!ok) return false;
  }
  return true;
}
template <bool STORE> static bool together(int a, int b) {   // partitions with a and b in one class
  cls[0] = adj[a] | adj[b]; cur[a] = cur[b] = 0;
  u64 unc = REST & ~(1ULL << a) & ~(1ULL << b);
  return rec<STORE>(unc, 1, unc & ~cls[0], 0, 0, 0);
}
static bool clique(u64 cand, int need) {
  if (need <= 0) return true;
  if (__builtin_popcountll(cand) < need) return false;
  if (need == 1) return true;
  while (__builtin_popcountll(cand) >= need) { int v = __builtin_ctzll(cand); cand &= cand - 1; if (clique(cand & adj[v], need - 1)) return true; }
  return false;
}

// Is chi_f(R) <= bound? max sum w_v subject to w(I) <= 1 for each maximal independent set I, by a
// floating-point simplex with Bland's rule (from frac_anneal).
struct Frac {
  vector<u64> sets; vector<double> T; ll calls = 0, fails = 0;
  void bk(const u64 *nadj, u64 R, u64 P, u64 X) {
    if (!P && !X) { sets.push_back(R); return; }
    int bu = -1, bc = -1;
    for (u64 q = P | X; q; q &= q - 1) { int u = __builtin_ctzll(q), c = __builtin_popcountll(P & nadj[u]); if (c > bc) { bc = c; bu = u; } }
    for (u64 q = P & ~nadj[bu]; q; q &= q - 1) { int v = __builtin_ctzll(q); u64 b = 1ULL << v; bk(nadj, R | b, P & nadj[v], X & nadj[v]); P &= ~b; X |= b; }
  }
  bool test(double bound) {
    u64 nadj[MAXN]; for (int v = 0; v < h; v++) nadj[v] = REST & ~adj[v] & ~(1ULL << v);
    sets.clear(); bk(nadj, 0, REST, 0);
    int m = sets.size(), W = h + 1; T.assign((size_t)(m + 1) * W, 0.0);
    for (int i = 0; i < m; i++) { for (int j = 0; j < h; j++) if (sets[i] >> j & 1) T[(size_t)i * W + j] = 1; T[(size_t)i * W + h] = 1; }
    for (int j = 0; j < h; j++) T[(size_t)m * W + j] = -1;
    vector<int> rowL(m), colL(h); for (int i = 0; i < m; i++) rowL[i] = h + i; for (int j = 0; j < h; j++) colL[j] = j;
    double *obj = &T[(size_t)m * W];
    for (int iter = 0; iter < 100000; iter++) {
      if (obj[h] > bound + 1e-7) return false;
      int s = -1, r = -1; double br = 0;
      for (int j = 0; j < h; j++) if (obj[j] < -1e-9 && (s < 0 || colL[j] < colL[s])) s = j;
      if (s < 0) return true;
      for (int i = 0; i < m; i++) { double a = T[(size_t)i * W + s]; if (a > 1e-9) { double q = T[(size_t)i * W + h] / a; if (r < 0 || q < br - 1e-12 || (q < br + 1e-12 && rowL[i] < rowL[r])) { r = i; br = q; } } }
      if (r < 0) return false;
      double *R = &T[(size_t)r * W], p = R[s];
      for (int i = 0; i <= m; i++) { if (i == r) continue; double *Ri = &T[(size_t)i * W], f = Ri[s]; if (f == 0) continue; f /= p; for (int j = 0; j <= h; j++) if (j != s) Ri[j] -= f * R[j]; Ri[s] = -f; }
      for (int j = 0; j <= h; j++) if (j != s) R[j] /= p;
      R[s] = 1 / p; swap(rowL[r], colL[s]);
    }
    return false;
  }
  bool ok(double bound) { calls++; bool good = test(bound); fails += !good; return good; }
};

int main(int argc, char **argv) {
  if (argc != 13) { fprintf(stderr, "usage: apex_anneal n k F W J LAMBDA Thi Tlo perRunSeconds runs seed PREFIX\n"); return 1; }
  n = atoi(argv[1]); const int k = atoi(argv[2]); const double F = atof(argv[3]); const int W = atoi(argv[4]), J = atoi(argv[5]);
  const double lambda = atof(argv[6]), Thi = atof(argv[7]), Tlo = atof(argv[8]), per = atof(argv[9]); const int runs = atoi(argv[10]);
  Rng r(strtoull(argv[11], 0, 10)); const string pre = argv[12];
  if (n < 7 || n > MAXN || k < 4 || k > 14 || J < 0 || J > 8) { fprintf(stderr, "out of range\n"); return 1; }
  h = n - 2; K = k - 2; REST = (1ULL << h) - 1;
  static Tri T[2]; static int8_t cnt[MAXN][MAXN]; int xa[8], xb[8]; Frac frac;
  auto now = [] { timespec t; clock_gettime(CLOCK_PROCESS_CPUTIME_ID, &t); return t.tv_sec + 1e-9 * t.tv_nsec; };   // processor time
  auto apexEdge = [](int a, int b) { return a >= h || b >= h; };
  auto put = [&](int a, int b, bool on) { if (on) { adj[a] |= 1ULL << b; adj[b] |= 1ULL << a; } else { adj[a] &= ~(1ULL << b); adj[b] &= ~(1ULL << a); } };
  auto bump = [&](int a, int b, int d) { cnt[a][b] += d; cnt[b][a] = cnt[a][b]; return cnt[a][b]; };
  auto lacking = [&] { return 2 * h - __builtin_popcountll(adj[h] & REST) - __builtin_popcountll(adj[h + 1] & REST) + !(adj[h] >> (h + 1) & 1); };
  auto save = [&](const string &name) {
    FILE *g = fopen(name.c_str(), "w"); int m = 0; for (int v = 0; v < n; v++) m += __builtin_popcountll(adj[v]);
    fprintf(g, "%d %d %d\n", n, m / 2, np);
    for (int l = 0; l < 2; l++) for (int e = 0; e < T[l].m; e++) fprintf(g, "%d %d %d\n", l, T[l].eu[e], T[l].ev[e]);
    for (int j = 0; j < J; j++) fprintf(g, "2 %d %d\n", xa[j], xb[j]);
    fclose(g);
  };

  vector<Edge> A, D, addR, delR, apexOn, apexOff; int miss = 0, over = 0; double temp = Thi; ll evals = 0, zeroRejects = 0;
  // the state after the move (A, D) in layer `layer`, before T and the extra edges are updated
  auto saveOver = [&](int layer) {
    if (++over > 1000) return;
    FILE *g = fopen((pre + "-over-" + to_string(over) + ".txt").c_str(), "w"); int m = 0; for (int v = 0; v < n; v++) m += __builtin_popcountll(adj[v]);
    fprintf(g, "%d %d 0\n", n, m / 2);
    auto gone = [&](int l, int a, int b) { if (l == layer) for (auto &e : D) if ((e.first == a && e.second == b) || (e.first == b && e.second == a)) return true; return false; };
    for (int l = 0; l < 2; l++) for (int e = 0; e < T[l].m; e++) if (!gone(l, T[l].eu[e], T[l].ev[e])) fprintf(g, "%d %d %d\n", l, T[l].eu[e], T[l].ev[e]);
    for (int j = 0; j < J; j++) if (!gone(2, xa[j], xb[j])) fprintf(g, "2 %d %d\n", xa[j], xb[j]);
    for (auto &e : A) fprintf(g, "%d %d %d\n", layer, e.first, e.second);
    fclose(g);
  };
  // Try to add the edges A to one layer (2 for the extra edges) and delete the edges D from it, all
  // distinct. On rejection everything is restored.
  auto move = [&](int layer) -> bool {
    evals++; addR.clear(); delR.clear(); apexOn.clear(); apexOff.clear();
    for (auto &e : A) if (bump(e.first, e.second, 1) == 1) { put(e.first, e.second, true); (apexEdge(e.first, e.second) ? apexOn : addR).push_back(e); }
    for (auto &e : D) if (bump(e.first, e.second, -1) == 0) { put(e.first, e.second, false); (apexEdge(e.first, e.second) ? apexOff : delR).push_back(e); }
    int dm = (int)apexOff.size() - (int)apexOn.size(), kept = np; bool ok = true; nn = 0;
    if (W < 99) for (auto &e : addR) if (ok && clique(adj[e.first] & adj[e.second] & REST, W - 3)) ok = false;
    double lim = (np + 1.0) * exp(-temp * log(r.unit() + 1e-300) - lambda * dm) - 1;
    if (ok && !addR.empty()) {
      memset(keep, 1, np); kept = 0;
      for (auto &e : addR) { const u8 *x = col[e.first], *y = col[e.second]; for (int p = 0; p < np; p++) keep[p] &= x[p] != y[p]; }
      for (int p = 0; p < np; p++) kept += keep[p];
    }
    if (ok && kept > lim) ok = false;
    if (ok && !delR.empty()) {
      double extra = lim - kept; room = extra > CAP - kept - 1 ? CAP - kept - 1 : (ll)extra; cntr = 0;
      for (auto &e : delR) put(e.first, e.second, true);
      for (auto &e : delR) { put(e.first, e.second, false); if (ok) ok = together<false>(e.first, e.second); }
      if (ok && cntr) {
        for (auto &e : delR) put(e.first, e.second, true);
        for (auto &e : delR) { put(e.first, e.second, false); together<true>(e.first, e.second); }
        if (nn != cntr) { printf("COUNT BUG %d %lld\n", nn, cntr); exit(3); }
      }
    }
    if (ok && F < 99 && kept + nn == 0 && !addR.empty() && !frac.ok(F - 2)) { ok = false; zeroRejects++; if (miss + dm == 0) saveOver(layer); }
    if (!ok) {
      for (auto &e : D) if (bump(e.first, e.second, 1) == 1) put(e.first, e.second, true);
      for (auto &e : A) if (bump(e.first, e.second, -1) == 0) put(e.first, e.second, false);
      return false;
    }
    if (kept < np) {
      static int idx[CAP]; int q = 0; for (int p = 0; p < np; p++) { idx[q] = p; q += keep[p]; }
      for (int v = 0; v < h; v++) for (int i = 0; i < q; i++) col[v][i] = col[v][idx[i]];
      np = q;
    }
    if (nn) { for (int v = 0; v < h; v++) memcpy(col[v] + np, ncol[v], nn); np += nn; }
    miss += dm; return true;
  };

  double bestE = 1e18, start = now(); int zeros = 0; string summary;
  for (int run = 0; run < runs; run++) {
    // each apex starts joined to everything in one layer
    for (int l = 0; l < 2; l++) {
      int x = h + l; T[l].wheel(n, x, r);
      for (int i = 0; i < 30 * n; i++) { int e = r.below(T[l].m), a = T[l].eu[e], b = T[l].ev[e], c = T[l].apex[a][b], d = T[l].apex[b][a]; if (a == x || b == x || T[l].has(c, d)) continue; T[l].flip(e, a, b, c, d); }
    }
    memset(cnt, 0, sizeof cnt); memset(adj, 0, sizeof adj);
    for (int l = 0; l < 2; l++) for (int e = 0; e < T[l].m; e++) if (bump(T[l].eu[e], T[l].ev[e], 1) == 1) put(T[l].eu[e], T[l].ev[e], true);
    for (int j = 0; j < J; j++) { do { xa[j] = r.below(n); xb[j] = r.below(n); } while (xa[j] == xb[j]); if (bump(xa[j], xb[j], 1) == 1) put(xa[j], xb[j], true); }
    nn = 0; if (!rec<true>(REST, 0, 0, 0, 0, 0)) { run--; continue; }   // too many partitions: start again
    if (W < 99) { bool big = false; for (int v = 0; v < h && !big; v++) big = clique(adj[v] & REST, W - 2); if (big) { run--; continue; } }
    np = nn; for (int v = 0; v < h; v++) memcpy(col[v], ncol[v], np);
    if (np == 0 && F < 99 && !frac.ok(F - 2)) { run--; continue; }
    miss = lacking(); double t0 = now(), runE = 1e18; int runT = -1, runMiss = 0, joined = -1; bool hit = false;
    for (ll it = 0;; it++) {
      if ((it & 63) == 0) { double x = (now() - t0) / per; if (x >= 1) break; temp = Thi * pow(Tlo / Thi, x); }
      double E = log(1.0 + np) + lambda * miss;
      if (miss == 0 && (joined < 0 || np < joined)) joined = np;
      if (E < runE) {
        runE = E; runT = np; runMiss = miss;
        if (E < bestE && np + miss) { bestE = E; save(pre + "-best.txt"); }
        if (np + miss == 0) { hit = true; save(pre + "-" + to_string(run) + ".txt"); break; }
      }
      u32 mv = r.below(100); A.clear(); D.clear();
      if (J && mv < 6) {                                         // move an extra edge
        int j = r.below(J), a = xa[j], b = xb[j], c = r.below(2) ? r.below(n) : r.below(2) ? a : b, d = r.below(n);
        if (c == d || (c == a && d == b) || (c == b && d == a)) continue;
        A.push_back({c, d}); D.push_back({a, b}); if (move(2)) { xa[j] = c; xb[j] = d; }
      } else if (mv < 12) {                                      // move a degree-3 vertex to another face
        int l = r.below(2); Tri &t = T[l]; int v = r.below(n), nb[4], q = 0; for (int x = 0; x < n && q < 4; x++) if (t.apex[v][x] >= 0) nb[q++] = x;
        if (q != 3) continue;
        int a = nb[0], b = t.apex[v][a], c = nb[0] ^ nb[1] ^ nb[2] ^ a ^ b, e = r.below(t.m), p = t.eu[e], w = t.ev[e]; if (r.below(2)) swap(p, w);
        if (p == v || w == v) continue;
        int z = t.apex[p][w]; if (z == v) continue;
        for (int x : {p, w, z}) if (x != a && x != b && x != c) A.push_back({v, x});
        for (int x : {a, b, c}) if (x != p && x != w && x != z) D.push_back({v, x});
        if (A.empty() || !move(l)) continue;
        for (int x : {a, b, c}) t.apex[v][x] = t.apex[x][v] = -1;
        if (t.apex[a][b] == v) t.addtri(a, b, c); else t.addtri(b, a, c);
        t.addtri(p, w, v); t.addtri(w, z, v); t.addtri(z, p, v); t.edges();
      } else if (mv < 16) {                                      // swap two labels in one layer
        int l = r.below(2); Tri &t = T[l]; int u = r.below(n), v = r.below(n); if (u == v) continue;
        for (int x = 0; x < n; x++) { if (x == u || x == v) continue; bool hu = t.has(u, x), hv = t.has(v, x); if (hu && !hv) { A.push_back({v, x}); D.push_back({u, x}); } else if (hv && !hu) { A.push_back({u, x}); D.push_back({v, x}); } }
        if (A.empty() || !move(l)) continue;
        static Tri S; S = t; t.clear(n); auto P = [&](int x) { return x == u ? v : x == v ? u : x; };
        for (int a = 0; a < n; a++) for (int b = 0; b < n; b++) if (S.apex[a][b] >= 0) t.apex[P(a)][P(b)] = P(S.apex[a][b]);
        t.edges();
      } else {                                                   // flip an edge
        int l = r.below(2); Tri &t = T[l]; int e = r.below(t.m), a = t.eu[e], b = t.ev[e], c = t.apex[a][b], d = t.apex[b][a]; if (t.has(c, d)) continue;
        A.push_back({c, d}); D.push_back({a, b}); if (move(l)) t.flip(e, a, b, c, d);
      }
    }
    zeros += hit; char buf[96]; snprintf(buf, sizeof buf, "%s[%d,%d,%d,%.1f]", run ? "," : "", runT, runMiss, joined, now() - t0); summary += buf;
    // recount from scratch as a check on the incremental list
    nn = 0; rec<true>(REST, 0, 0, 0, 0, 0); if (nn != np || miss != lacking()) { printf("MISMATCH %d %d %d %d\n", nn, np, miss, lacking()); return 3; }
  }
  printf("{\"n\":%d,\"k\":%d,\"F\":%g,\"W\":%d,\"J\":%d,\"lambda\":%g,\"Thi\":%g,\"Tlo\":%g,\"per\":%g,\"seed\":%s,\"runs\":%d,\"zeros\":%d,\"zeros_above_F\":%d,\"evals\":%lld,\"lp_calls\":%lld,\"lp_rejects\":%lld,\"seconds\":%.0f,\n \"T_miss_joinedT_seconds\":[%s]}\n",
         n, k, F, W, J, lambda, Thi, Tlo, per, argv[11], runs, zeros, over, evals, frac.calls, zeroRejects, now() - start, summary.c_str());
}
