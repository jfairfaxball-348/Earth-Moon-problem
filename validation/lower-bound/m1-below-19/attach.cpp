// attach K H CAP [plain]  < graphs in graph6
//
// Lists the K-critical graphs F on H vertices with at most CAP edges that contain a (K-1)-clique C and have no
// vertex adjacent to all others. ONE_MISSING_EDGE.md says what this is for and proves the rules (a)-(f).
//
// Input: one graph6 line per graph H[S], the complement of F[S], where S = V(F) - C has m = H - K + 1 vertices.
//   `geng -q m 0:MAX` (nauty) lists them all; MAX is m(m-1)/2 minus the least number of edges of F[S], rule (a).
// Output: F in graph6, the vertices of C first, one line per solution. Isomorphic copies are possible.
// The option `plain` switches off the rules (c)-(f), which only prune. It is slow and meant for cross-checks.
//
// Method. The unknowns are the rows r[x] = neighbours in S of x in C. F is (K-1)-colourable iff some partition of S
// into at most K-1 independent sets can be matched into C so that no x meets its own set. By Hall's theorem (b) a
// partition is blocked iff some family T of its sets and some K - |T| vertices x of C have every x meet every set
// in T. The program first fixes U, the vertices of S with degree above K-1; the edge budget bounds how many cells
// the columns of U can hold, and every other column s holds exactly K-1-d_S(s). It then branches on the ways to
// block one partition that is not blocked yet. States are kept up to the order of the rows. A state that contains
// a state already explored is dropped, since every solution above it has been found.
//
// Build: g++ -O3 -march=native -std=c++17 -o attach attach.cpp
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <utility>
#include <vector>
using namespace std;
typedef uint8_t u8; typedef uint16_t u16; typedef uint32_t u32; typedef uint64_t u64;
#define PC __builtin_popcount
#define CTZ __builtin_ctz
#define EACH(v, set) for (u32 v##_ = (set), v; v##_ && ((v = CTZ(v##_)), true); v##_ &= v##_ - 1)

static int K, H, CAP, kap, m;                   // kap = K - 1 = |C|
static u32 FULL, ROWS;                          // all of S, all of C
static bool plain = false;
static u32 F[9], Hn[9];                         // neighbours in F[S] and in its complement
static int need[9], cost[9], slack;             // fewest cells of a column; 1 if one more makes the degree exceed K-1
static vector<pair<int, int>> edgesS;

struct State { u16 r[8]; bool operator==(const State &o) const { return !memcmp(r, o.r, 16); } };
struct Partition { int j; u16 c[9]; u16 multi; };   // j sets; multi = those with at least two vertices
static vector<Partition> parts;
static vector<u8> hitTable;                     // hitTable[id << m | row] = sets of partition id that the row meets
static long long statesAll, casesAll, terminalAll, found;

// ---- partitions of S into at most kap independent sets; a and b may share a set although adjacent
static void partitions(int v, Partition &p, vector<Partition> &out, int a = -1, int b = -1) {
  if (v == m) {
    p.multi = 0;
    for (int i = 0; i < p.j; i++) if (PC(p.c[i]) > 1) p.multi |= 1u << i;
    out.push_back(p);
    return;
  }
  for (int i = 0; i < p.j; i++) {
    u32 bad = p.c[i] & F[v];
    if (v == b) bad &= ~(1u << a);
    if (v == a) bad &= ~(1u << b);
    if (bad) continue;
    p.c[i] |= 1u << v; partitions(v + 1, p, out, a, b); p.c[i] &= ~(1u << v);
  }
  if (p.j < kap) { p.c[p.j++] = 1u << v; partitions(v + 1, p, out, a, b); p.c[--p.j] = 0; }
}

// Can the rows not get distinct colours? The colours are the sets of p, which a row must not meet, and free ones.
static bool blockedBy(const u16 *r, int rows, const Partition &p, int colours) {
  u32 hit[9];
  for (int x = 0; x < rows; x++) { hit[x] = 0; for (int i = 0; i < p.j; i++) if (r[x] & p.c[i]) hit[x] |= 1u << i; }
  for (u32 T = 0; T < (1u << p.j); T++) {
    int f = 0;
    for (int x = 0; x < rows; x++) f += !(T & ~hit[x]);
    if (f + PC(T) > colours) return true;
  }
  return false;
}
static bool colourable(const u16 *r, int rows, const vector<Partition> &list) {
  for (auto &p : list) if (!blockedBy(r, rows, p, kap)) return true;
  return false;
}

// ---- the full test: not (K-1)-colourable, but colourable without any one edge
static vector<vector<Partition>> edgeParts;     // for each edge of F[S], the partitions that put its ends together
static bool critical(const State &q) {
  const u16 *r = q.r;
  if (colourable(r, kap, parts)) { fprintf(stderr, "error: a finished state is colourable\n"); exit(1); }
  u32 reached = 0;
  for (int x = 0; x < kap; x++) { if (!r[x]) return false; reached |= r[x]; }          // degree K-2
  for (int s = 0; s < m; s++) if (!F[s] && !(reached >> s & 1)) return false;          // isolated
  for (int x = 0; x < kap; x++) EACH(s, r[x]) {                                        // edges between C and S
    State t = q; t.r[x] ^= 1u << s;
    if (!colourable(t.r, kap, parts)) return false;
  }
  if (edgeParts.empty()) for (auto &e : edgesS) {                                      // edges inside S
    vector<Partition> all, some; Partition p; memset(&p, 0, sizeof p); partitions(0, p, all, e.first, e.second);
    u32 both = 1u << e.first | 1u << e.second;
    for (auto &z : all) for (int i = 0; i < z.j; i++) if ((z.c[i] & both) == both) some.push_back(z);
    edgeParts.push_back(some);
  }
  for (auto &list : edgeParts) if (!colourable(r, kap, list)) return false;
  for (int x = 0; x < kap; x++) for (int y = x + 1; y < kap; y++) {                    // edges inside C: x, y share a colour
    u16 t[9]; int c = 0;
    for (int z = 0; z < kap; z++) if (z != x && z != y) t[c++] = r[z];
    t[c++] = r[x] | r[y];
    if (!colourable(t, c, parts)) return false;
  }
  return true;
}
static void output(const State &q) {
  bool A[20][20]; memset(A, 0, sizeof A);
  auto put = [&](int a, int b) { A[a][b] = A[b][a] = true; };
  for (int x = 0; x < kap; x++) for (int y = 0; y < x; y++) put(x, y);
  for (auto &e : edgesS) put(kap + e.first, kap + e.second);
  for (int x = 0; x < kap; x++) EACH(s, q.r[x]) put(x, kap + (int)s);
  string out(1, char(63 + H)); int bits = 0, v = 0;
  for (int j = 1; j < H; j++) for (int i = 0; i < j; i++) { v = v << 1 | A[i][j]; if (++bits == 6) { out += char(63 + v); bits = v = 0; } }
  if (bits) out += char(63 + (v << (6 - bits)));
  puts(out.c_str());
}

// ---- (c) Gallai forests: every block is complete or an odd cycle
static int num[9], low[9], counter; static vector<pair<int, int>> stackE; static bool good;
static bool goodBlock(u32 B) {
  int n = PC(B); bool complete = true, cycle = n % 2 == 1;
  EACH(v, B) { int d = PC(F[v] & B); if (d != n - 1) complete = false; if (d != 2) cycle = false; }
  return complete || cycle;
}
static void blocks(int v, int parent, u32 L) {
  num[v] = low[v] = ++counter;
  EACH(wu, F[v] & L) {
    int w = wu;
    if (w == parent || !good) continue;
    if (!num[w]) {
      stackE.push_back({v, w}); blocks(w, v, L); low[v] = min(low[v], low[w]);
      if (low[w] >= num[v]) {
        u32 B = 0;
        for (bool last = false; !last;) { auto e = stackE.back(); stackE.pop_back(); B |= 1u << e.first | 1u << e.second; last = e.first == v && e.second == w; }
        if (!goodBlock(B)) good = false;
      }
    } else if (num[w] < num[v]) { stackE.push_back({v, w}); low[v] = min(low[v], num[w]); }
  }
}
static bool gallaiForest(u32 L) {
  memset(num, 0, sizeof num); counter = 0; stackE.clear(); good = true;
  EACH(v, L) if (!num[v]) blocks(v, -1, L);
  return good;
}

// ---- one choice of U
static u32 U; static int pool, lim[9];          // lim[s]: cells of column s before it draws on the pool
struct LowSet { u16 W; u8 top; }; static vector<LowSet> lowSets;       // (c): W has at most `top` neighbours in C
static vector<pair<int, int>> dominated;        // (d): s, t nonadjacent, s not in U, N_S(s) inside N_S(t)

static void columns(const State &q, u16 *cs) { memset(cs, 0, 18); for (int x = 0; x < kap; x++) EACH(s, q.r[x]) cs[s] |= 1u << x; }

// Add forced cells, sort the rows, and test the rules. False if no solution contains the state.
static bool tidy(State &q) {
  if (!plain) for (bool change = true; change;) {                                      // (d)
    change = false;
    for (int x = 0; x < kap; x++) {
      u32 V = FULL & ~q.r[x];
      EACH(s, V) if (!(F[s] & V)) { q.r[x] |= 1u << s; V &= ~(1u << s); change = true; }
    }
  }
  for (int x = 0; x < kap; x++) if (q.r[x] == FULL) return false;
  sort(q.r, q.r + kap, [](u16 a, u16 b) { return a > b; });
  u16 cs[9]; columns(q, cs); int used = 0;
  for (int s = 0; s < m; s++) {
    int c = PC(cs[s]);
    if (c >= kap) return false;                                                        // F would contain K_K
    if (c > lim[s]) { if (!(U >> s & 1)) return false; used += c - lim[s]; }
  }
  if (used > pool) return false;
  if (plain) return true;
  for (auto &e : edgesS) if ((u32)(cs[e.first] | cs[e.second]) == ROWS) return false;  // (f)
  for (auto &l : lowSets) { u32 un = 0; EACH(s, l.W) un |= cs[s]; if (PC(un) > l.top) return false; }
  for (auto &e : dominated) if (PC(cs[e.first]) == lim[e.first] && !(cs[e.first] & ~cs[e.second])) return false;
  u16 common[256]; common[0] = FULL;                                                   // (e)
  for (u32 X = 1; X <= ROWS; X++) { common[X] = common[X & (X - 1)] & q.r[CTZ(X)]; if (common[X] && PC(common[X]) + PC(X) >= m) return false; }
  return true;
}

// ---- states seen in this case, and states explored completely on side branches of the current path
struct Table {
  vector<State> t; size_t n = 0;
  static bool empty(const State &s) { return s.r[0] == 0xFFFF; }
  static size_t hash(const State &s) { u64 a, b; memcpy(&a, s.r, 8); memcpy(&b, s.r + 4, 8); a = (a ^ (b * 0x9E3779B97F4A7C15ULL)) * 0xD6E8FEB86659FD93ULL; return a ^ (a >> 32); }
  void clear(size_t size = 256) { State e; memset(e.r, 0xFF, 16); t.assign(size, e); n = 0; }
  bool insert(const State &s) {
    if (2 * n >= t.size()) { vector<State> old; old.swap(t); clear(2 * old.size()); for (auto &o : old) if (!empty(o)) insert(o); }
    size_t i = hash(s) & (t.size() - 1);
    for (; !empty(t[i]); i = (i + 1) & (t.size() - 1)) if (t[i] == s) return false;
    t[i] = s; n++; return true;
  }
};
static Table seen;
struct Done { u64 cols; State q; }; static vector<Done> done;
static u64 columnSums(const State &q) { u64 c = 0; for (int x = 0; x < kap; x++) EACH(s, q.r[x]) c += 1ULL << (4 * s); return c; }
static bool contains(const State &big, const State &small) {                           // for some order of the rows
  int who[8]; u32 used; for (int j = 0; j < kap; j++) who[j] = -1;
  auto augment = [&](auto &&self, int i) -> bool {
    for (int j = 0; j < kap; j++) if (!(used >> j & 1) && !(small.r[i] & ~big.r[j])) { used |= 1u << j; if (who[j] < 0 || self(self, who[j])) { who[j] = i; return true; } }
    return false;
  };
  for (int i = 0; i < kap && small.r[i]; i++) { used = 0; if (!augment(augment, i)) return false; }
  return true;
}

struct Child { u32 size; State q; };
static void search(const State &q, const vector<int> &open);
static void explore(vector<Child> &kids, const vector<int> &open) {
  sort(kids.begin(), kids.end(), [](const Child &a, const Child &b) { return a.size != b.size ? a.size < b.size : memcmp(a.q.r, b.q.r, 16) < 0; });
  size_t mark = done.size(); const u64 TOP = 0x888888888888888ULL;
  for (auto &kid : kids) {
    if (!seen.insert(kid.q)) continue;
    u64 c = columnSums(kid.q); bool above = false;
    for (size_t d = done.size(); d-- > 0 && !above;) above = (((c | TOP) - done[d].cols) & TOP) == TOP && contains(kid.q, done[d].q);
    if (above) continue;
    search(kid.q, open); done.push_back({c, kid.q});
  }
  done.resize(mark);
}

static const int SCAN = 16;                     // unblocked partitions compared before branching
static double multisets[64][9];                 // multisets[w][c] = C(w + c - 1, c)
static void search(const State &q, const vector<int> &open) {
  statesAll++;
  u16 cs[9]; columns(q, cs); int col[9], used = 0;
  for (int s = 0; s < m; s++) { col[s] = PC(cs[s]); if (col[s] > lim[s]) used += col[s] - lim[s]; }
  int spare = pool - used; u32 avail = 0;       // columns that can take one more cell
  for (int s = 0; s < m; s++) if (col[s] < kap - 1 && (col[s] < lim[s] || ((U >> s & 1) && spare > 0))) avail |= 1u << s;
  int group[9], groups = 0;                     // groups of equal rows
  for (int x = 0; x < kap; x++) if (!x || q.r[x] != q.r[x - 1]) group[groups++] = x;
  group[groups] = kap;

  // Find an unblocked partition with few ways to block it.
  vector<pair<double, int>> order; vector<int> rest; vector<u16> bestT, Ts; double bestWays = 1e300; int best = -1; size_t at = 0;
  for (; at < open.size(); at++) {
    int id = open[at], j = parts[id].j; const Partition &p = parts[id]; u32 N = 1u << j; u8 hit[8], f[256]; memset(f, 0, N);
    for (int g = 0; g < groups; g++) { hit[g] = hitTable[(size_t)id << m | q.r[group[g]]]; f[hit[g]] += group[g + 1] - group[g]; }
    for (int i = 0; i < j; i++) for (u32 T = 0; T < N; T++) if (!(T >> i & 1)) f[T] += f[T | 1u << i];     // rows that meet all of T
    bool blocked = false;
    for (u32 T = 1; T < N && !blocked; T++) blocked = f[T] + PC(T) >= K;
    if (blocked) continue;
    if ((int)order.size() >= SCAN) { rest.push_back(id); continue; }
    int meet[8], room[8], size[8]; bool flexible[8];
    for (int i = 0; i < j; i++) {
      meet[i] = f[1u << i]; room[i] = 0; flexible[i] = spare > 0 && (p.c[i] & U); size[i] = PC(p.c[i] & avail);
      EACH(s, p.c[i]) room[i] += max(0, lim[s] - col[s]);
    }
    double ways = 0; Ts.clear();
    for (u32 T = 1; T < N; T++) {
      if (!plain && K >= m && !(T & p.multi)) continue;                                // excluded by (e)
      int rows = K - PC(T), lack = 0, sumRoom = 0; bool ok = true;
      EACH(i, T) { int d = rows - meet[i] - room[i]; sumRoom += room[i]; if (d > 0) { if (!flexible[i]) ok = false; lack += d; } }
      if (!ok || lack > spare) continue;
      double poly[9] = {1}; int top = 0, count[9] = {0};                               // poly[c]: ways to choose c rows and their cells
      for (int g = 0; g < groups; g++) {
        u32 miss = T & ~hit[g]; int w = 1, len = group[g + 1] - group[g];
        EACH(i, miss) w *= size[i];
        if (!w) continue;
        w = min(w, 63); count[PC(miss)] += len; int nt = min(kap, top + len);
        for (int a = nt; a >= 0; a--) { double v = 0; for (int c = max(0, a - top); c <= len && c <= a; c++) v += poly[a - c] * multisets[w][c]; poly[a] = v; }
        top = nt;
      }
      if (top < rows) continue;
      int cells = 0, left = rows;                                                      // fewest new cells
      for (int c = 0; c <= 8 && left > 0; c++) { int t = min(left, count[c]); cells += c * t; left -= t; }
      if (cells - sumRoom > spare) continue;
      Ts.push_back(T); ways += poly[rows];
    }
    if (Ts.empty()) return;                                                            // this partition stays unblocked
    order.push_back({ways, id});
    if (ways < bestWays) { bestWays = ways; best = id; bestT = Ts; if (ways <= 2) { at++; break; } }
  }
  if (best < 0) {                                                                      // everything is blocked
    terminalAll++;
    bool exact = true; EACH(s, U) if (col[s] < lim[s]) exact = false;                  // else found under a smaller U
    if (exact && critical(q)) { found++; output(q); }
    return;
  }
  sort(order.begin(), order.end()); vector<int> still;
  for (auto &o : order) still.push_back(o.second);
  still.insert(still.end(), rest.begin(), rest.end()); still.insert(still.end(), open.begin() + at, open.end());

  // Every way to block partition `best`: a family T, K - |T| rows, and one new cell in each set of T that a row misses.
  // Equal rows are interchangeable, so take the first ones of a group and give them their cells in ascending order.
  const Partition &p = parts[best]; vector<Child> kids; vector<vector<u16>> option(groups);
  for (u32 T : bestT) {
    for (int g = 0; g < groups; g++) {
      option[g].assign(1, 0);
      EACH(i, T & ~hitTable[(size_t)best << m | q.r[group[g]]]) { vector<u16> next; for (u16 o : option[g]) EACH(s, p.c[i] & avail) next.push_back(o | 1u << s); option[g].swap(next); }
    }
    State t = q; int c2[9]; memcpy(c2, col, sizeof col);
    auto choose = [&](auto &&self, int g, int x, size_t from, int left, int sp) -> void {
      if (!left) { State z = t; if (tidy(z)) { u32 size = 0; for (int y = 0; y < kap; y++) size += PC(z.r[y]); kids.push_back({size, z}); } return; }
      if (g == groups || kap - x < left) return;
      self(self, g + 1, group[g + 1], 0, left, sp);
      if (x < group[g + 1]) for (size_t o = from; o < option[g].size(); o++) {
        int s2 = sp; bool ok = true; u32 w = option[g][o];
        EACH(s, w) { if (c2[s] + 1 >= kap) ok = false; if (c2[s] >= lim[s]) { if (U >> s & 1) s2--; else ok = false; } }
        if (!ok || s2 < 0) continue;
        u16 keep = t.r[x];
        EACH(s, w) c2[s]++;
        t.r[x] |= w; self(self, g, x + 1, o, left - 1, s2); t.r[x] = keep;
        EACH(s, w) c2[s]--;
      }
    };
    choose(choose, 0, 0, 0, K - PC(T), spare);
  }
  explore(kids, still);
}

int main(int argc, char **argv) {
  if (argc < 4) { fprintf(stderr, "usage: attach K H CAP [plain] < graph6\n"); return 2; }
  K = atoi(argv[1]); H = atoi(argv[2]); CAP = atoi(argv[3]); kap = K - 1; m = H - kap;
  for (int i = 4; i < argc; i++) { string a = argv[i]; if (a == "plain") plain = true; else { fprintf(stderr, "unknown option %s\n", argv[i]); return 2; } }
  if (kap > 8 || m > 9 || m < 1) { fprintf(stderr, "K <= 9 and H - K + 1 <= 9 only\n"); return 2; }
  FULL = (1u << m) - 1; ROWS = (1u << kap) - 1;
  for (int w = 0; w < 64; w++) { multisets[w][0] = 1; for (int c = 1; c < 9; c++) multisets[w][c] = multisets[w][c - 1] * (w + c - 1) / c; }
  char line[64]; long graphs = 0, searched = 0;
  while (fgets(line, 64, stdin)) {
    graphs++;
    if (line[0] - 63 != m) { fprintf(stderr, "wrong number of vertices: %s", line); return 2; }
    memset(Hn, 0, sizeof Hn); int b = 0;
    for (int j = 1; j < m; j++) for (int i = 0; i < j; i++, b++) if ((line[1 + b / 6] - 63) >> (5 - b % 6) & 1) { Hn[i] |= 1u << j; Hn[j] |= 1u << i; }
    int e = 0, sum = 0; u32 high = 0; edgesS.clear();
    for (int v = 0; v < m; v++) {
      F[v] = FULL & ~Hn[v] & ~(1u << v); int d = PC(F[v]); e += d;
      need[v] = max(0, kap - d); sum += need[v]; cost[v] = d <= kap; if (d > kap) high |= 1u << v;
      EACH(w, F[v]) if ((int)w > v) edgesS.push_back({v, (int)w});
    }
    e /= 2;
    int cells = CAP - kap * (kap - 1) / 2 - e; slack = cells - sum;                    // (a)
    if (slack < 0 || cells < kap) continue;
    vector<u32> cases;
    for (u32 W = 0; W <= FULL; W++) {
      if (high & ~W) continue;
      int c = 0; EACH(s, W) c += cost[s];
      if (c <= slack && (plain || gallaiForest(FULL & ~W))) cases.push_back(W);
    }
    if (cases.empty()) continue;
    searched++; parts.clear(); edgeParts.clear(); Partition p; memset(&p, 0, sizeof p); partitions(0, p, parts);
    hitTable.assign(parts.size() << m, 0);
    for (size_t i = 0; i < parts.size(); i++) for (u32 q = 0; q <= FULL; q++) for (int j = 0; j < parts[i].j; j++) if (q & parts[i].c[j]) hitTable[i << m | q] |= 1u << j;
    vector<int> open(parts.size()); for (size_t i = 0; i < parts.size(); i++) open[i] = i;
    for (u32 W : cases) {
      casesAll++; U = W; pool = slack;
      for (int s = 0; s < m; s++) { int c = (U >> s & 1) ? cost[s] : 0; lim[s] = need[s] + c; pool -= c; }
      lowSets.clear(); dominated.clear(); u32 L = FULL & ~U;
      for (u32 A = L; A; A = (A - 1) & L) {                                            // cliques and odd cycles of low vertices
        int n = PC(A); if (n < 3) continue;
        bool clique = true, cycle = n % 2 == 1 && n >= 5;
        EACH(v, A) { int d = PC(F[v] & A); if (d != n - 1) clique = false; if (d != 2) cycle = false; }
        if (cycle) { u32 R = A & -A, old = 0; while (R != old) { old = R; EACH(v, old) R |= F[v] & A; } cycle = R == A; }
        if (clique) lowSets.push_back({(u16)A, (u8)(K - n)}); else if (cycle) lowSets.push_back({(u16)A, (u8)(K - 3)});
      }
      EACH(s, L) EACH(t, Hn[s]) if (!(F[s] & ~F[t])) dominated.push_back({(int)s, (int)t});
      seen.clear(); done.clear(); State r; memset(r.r, 0, 16);
      if (tidy(r)) search(r, open);
    }
  }
  fprintf(stderr, "K = %d, H = %d, at most %d edges%s: %ld graphs read, %ld searched, %lld cases, %lld states, %lld with no colouring, %lld critical\n",
          K, H, CAP, plain ? ", plain" : "", graphs, searched, casesAll, statesAll, terminalAll, found);
}
