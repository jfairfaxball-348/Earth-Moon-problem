// walk K H CAP SEED SECONDS
//
// A random walk through the K-critical graphs on H vertices. It tests the lists made by attach.cpp, shares no code with
// it, and uses nothing about cliques or the rules there. search_tests.py runs it.
//
// Start: a random Ore composition of two K_K, or a critical subgraph of a random graph made non-colourable.
// Step: delete a few random edges, join random vertices of equal colour until K-1 colours no longer suffice, then
// delete edges in random order as long as K-1 colours still do not suffice. Every critical graph on all H vertices with
// at most CAP edges is printed in graph6, with repetitions.
//
// Build: g++ -O3 -march=native -std=c++17 -o walk walk.cpp
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <random>
#include <string>
#include <vector>
using namespace std;
typedef uint32_t u32;
static int K, H, CAP; static u32 A[20]; static int col[20]; static mt19937_64 rnd;
static int below(int n) { return (int)(rnd() % n); }
static void flip(int u, int v) { A[u] ^= 1u << v; A[v] ^= 1u << u; }

// A (K-1)-colouring in col, by branching on a vertex with the fewest free colours. forb[v] = colours of v's neighbours.
static bool extend(u32 left, int used, u32 *forb) {
  if (!left) return true;
  int best = -1, score = -1;
  for (u32 r = left; r; r &= r - 1) { int v = __builtin_ctz(r), s = __builtin_popcount(forb[v]) * 32 + __builtin_popcount(A[v] & left); if (s > score) score = s, best = v; }
  u32 rest = left & ~(1u << best);
  for (int c = 0; c < min(used + 1, K - 1); c++) if (!(forb[best] >> c & 1)) {
    u32 f[20]; copy(forb, forb + H, f);
    for (u32 r = A[best] & rest; r; r &= r - 1) f[__builtin_ctz(r)] |= 1u << c;
    col[best] = c;
    if (extend(rest, max(used, c + 1), f)) return true;
  }
  return false;
}
static bool colourable() { u32 forb[20] = {0}; return extend((1u << H) - 1, 0, forb); }
static vector<pair<int, int>> edges() { vector<pair<int, int>> E; for (int v = 0; v < H; v++) for (int u = 0; u < v; u++) if (A[u] >> v & 1) E.push_back({u, v}); return E; }
static bool reduce() {                          // to a random critical subgraph; false if it misses a vertex
  auto E = edges(); shuffle(E.begin(), E.end(), rnd);
  for (auto &e : E) { flip(e.first, e.second); if (colourable()) flip(e.first, e.second); }
  for (int v = 0; v < H; v++) if (!A[v]) return false;
  return true;
}
static void grow() {                            // join equal colours until nothing is left
  while (colourable()) {
    vector<pair<int, int>> same;
    for (int v = 0; v < H; v++) for (int u = 0; u < v; u++) if (col[u] == col[v]) same.push_back({u, v});
    auto e = same[below(same.size())]; flip(e.first, e.second);
  }
}
static void start() {
  for (;;) {
    fill(A, A + H, 0);
    if (H == 2 * K - 1 && rnd() % 2) {          // K_K without the edge 01, and K_K with one vertex split into 0 and 1
      int t = 1 + below(K - 2);
      for (int v = 0; v < K; v++) for (int u = 0; u < v; u++) if (v > 1) flip(u, v);
      for (int v = K; v < H; v++) { for (int u = K; u < v; u++) flip(u, v); flip(v - K < t ? 0 : 1, v); }
    } else for (int v = 0; v < H; v++) for (int u = 0; u < v; u++) if (rnd() % 100 < 55) flip(u, v);
    grow(); if (reduce()) return;
  }
}
int main(int argc, char **argv) {
  if (argc < 6) return 2;
  K = atoi(argv[1]); H = atoi(argv[2]); CAP = atoi(argv[3]); rnd.seed(atoi(argv[4])); double secs = atof(argv[5]);
  auto t0 = chrono::steady_clock::now(); long steps = 0, kept = 0, small = 0, printed = 0; int since = 0; start();
  while (chrono::duration<double>(chrono::steady_clock::now() - t0).count() < secs) {
    u32 old[20]; copy(A, A + H, old); steps++;
    auto E = edges(); shuffle(E.begin(), E.end(), rnd); static const int cut[6] = {1, 1, 2, 3, 4, 6};
    int c = cut[below(6)]; for (int i = 0; i < c; i++) flip(E[i].first, E[i].second);
    grow();
    if (!reduce()) { small++; copy(old, old + H, A); if (++since > 400) { start(); since = 0; } continue; }
    int m = (int)edges().size(), before = 0; for (int v = 0; v < H; v++) before += __builtin_popcount(old[v]); before /= 2;
    if (m > CAP && m > before && rnd() % (1u << min(20, m - max(CAP, before)))) copy(old, old + H, A); else kept++;
    if (m <= CAP) {
      string s(1, char(63 + H)); int b = 0, x = 0;
      for (int v = 1; v < H; v++) for (int u = 0; u < v; u++) { x = x << 1 | (A[u] >> v & 1); if (++b == 6) { s += char(63 + x); b = x = 0; } }
      if (b) s += char(63 + (x << (6 - b)));
      puts(s.c_str()); printed++;
    }
    if (++since > 400) { start(); since = 0; }
  }
  fprintf(stderr, "K = %d, H = %d, seed %s: %ld steps, %ld kept, %ld lost a vertex, %ld graphs with at most %d edges printed\n", K, H, argv[4], steps, kept, small, printed, CAP);
}
