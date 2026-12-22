// Tests statements about 5-critical graphs made in arXiv:2612.33470v1 on small
// graphs. See BK_PREPRINT.md.
//
// Reads graph6 lines: connected graphs, every degree 4 or 5, at most 31 vertices.
// A vertex of degree 5 is "high", one of degree 4 is "low". On each 5-critical
// graph J it tests (numbers as in the preprint, l = lows, h = highs):
//   eq. 2    l - h = 5 or l - h <= 2 (the Kostochka-Yancey bound as quoted)
//   3.10     separating pairs: two sides, 3 + 2 contacts, the forced relations,
//            and that no two pairs share a vertex
//   6.1      if the high graph has maximum degree at most one, J is 5-Ore
//   6.2      if the high graph is a union of cliques and J is not 5-Ore, one high
//            clique has three members that are not ends of a detachable K4
//   8.1      the edge bound, for every independent set (orders up to 14)
//   8.2      the choices described there do not exist (complete search)
// "5-Ore" is read off as l - h = 5, which is what the density theorem gives.
//
//   g++ -O3 -march=native -std=c++17 -o bk_critical5 bk_critical5.cpp
//   geng -q -c -d4 -D5 N | ./bk_critical5         every graph of order N
//   check_bk.py grow | ./bk_critical5             larger graphs, built by composition
//
// Prints a FAIL line for each violation and an ORE line for each 5-Ore graph whose
// high graph is a union of cliques. With --list it prints every 5-critical graph.
#include <algorithm>
#include <cstdio>
#include <cstring>
#include <map>
#include <string>
#include <utility>
#include <vector>

typedef unsigned Set;                       // a set of vertices
static int n;
static Set adj[32];
static Set all_, high_, low_;

static int size(Set x) { return __builtin_popcount(x); }
static int first(Set x) { return __builtin_ctz(x); }
static Set one(int v) { return 1u << v; }
#define EACH(v, S) for (Set _##v = (S); _##v; _##v &= _##v - 1) if (int v = first(_##v); true)

// ------------------------------------------------------------------ 4-colouring

static bool colour(const Set* a, Set left, Set* cls, int used) {
  if (!left) return true;
  int v = -1, most = -1, deg = -1;          // most colours seen, then most uncoloured neighbours
  EACH(x, left) {
    int seen = 0;
    for (int c = 0; c < used; c++) seen += (a[x] & cls[c]) != 0;
    int d = size(a[x] & left);
    if (seen > most || (seen == most && d > deg)) most = seen, deg = d, v = x;
  }
  for (int c = 0; c <= used && c < 4; c++) {
    if (a[v] & cls[c]) continue;
    cls[c] |= one(v);
    if (colour(a, left & ~one(v), cls, std::max(used, c + 1))) return true;
    cls[c] &= ~one(v);
  }
  return false;
}
static bool colourable(const Set* a, Set vertices) {
  Set cls[4] = {0, 0, 0, 0};
  return colour(a, vertices, cls, 0);
}

static bool critical() {
  if (colourable(adj, all_)) return false;
  for (int v = 0; v < n; v++)
    if (!colourable(adj, all_ & ~one(v))) return false;
  Set b[32];
  for (int u = 0; u < n; u++) EACH(v, adj[u]) {
    if (v < u) continue;
    memcpy(b, adj, sizeof b);
    b[u] &= ~one(v), b[v] &= ~one(u);
    if (!colourable(b, all_)) return false;
  }
  return true;
}

static Set component(Set start, Set within) {
  Set c = start, old = 0;
  while (c != old) { old = c; EACH(v, c) c |= adj[v] & within; }
  return c;
}
static bool clique(Set S) {
  EACH(v, S) if ((S & ~adj[v]) != one(v)) return false;
  return true;
}

// ------------------------------------------------------------------ Lemma 8.2

static std::vector<Set> triangles;          // designated triangles of reserved pairs
static Set chosen;                          // all chosen lows
static Set choice[32];                      // the two lows chosen for a high

static bool separated(const std::vector<int>& need, size_t k) {
  // among the first k highs, no component holds choices of two of them
  Set region = chosen;
  for (Set t : triangles) region |= t;
  for (size_t i = 0; i < k; i++) {
    Set c = component(choice[need[i]], region);
    for (size_t j = 0; j < k; j++)
      if (j != i && (c & choice[need[j]])) return false;
  }
  return true;
}
static bool choose(const std::vector<int>& need, size_t k) {
  if (k == need.size()) return true;
  int v = need[k];
  Set free = adj[v] & low_ & ~chosen;
  EACH(p, free) EACH(q, free) {
    if (q <= p) continue;
    choice[v] = one(p) | one(q);
    chosen |= choice[v];
    bool found = separated(need, k + 1) && choose(need, k + 1);
    chosen &= ~choice[v];
    if (found) return true;
  }
  return false;
}
static bool reserve(const std::vector<Set>& pairs, size_t i, std::vector<int> need) {
  if (i == pairs.size()) { chosen = 0; return choose(need, 0); }
  EACH(x, pairs[i]) {                       // reserve the pair and designate its end x
    Set L = adj[x] & low_;
    EACH(p, L) EACH(q, L) EACH(r, L) {
      if (!(p < q && q < r) || !clique(one(p) | one(q) | one(r))) continue;
      triangles.push_back(one(p) | one(q) | one(r));
      bool found = reserve(pairs, i + 1, need);
      triangles.pop_back();
      if (found) return true;
    }
  }
  EACH(x, pairs[i]) need.push_back(x);      // or leave it unreserved
  return reserve(pairs, i + 1, need);
}

// ------------------------------------------------------------------ all tests

static std::map<std::string, long> tally;
static long fails;
static void test(bool ok, const char* lemma, const char* g6) {
  tally[lemma]++;
  if (!ok) { fails++; printf("FAIL %s %s\n", lemma, g6); }
}

static bool read(const char* s) {
  n = s[0] - 63;
  if (n < 1 || n > 31) return false;
  memset(adj, 0, sizeof adj);
  int bit = 0;
  for (int j = 1; j < n; j++) for (int i = 0; i < j; i++, bit++)
    if ((s[1 + bit / 6] - 63) >> (5 - bit % 6) & 1) adj[i] |= one(j), adj[j] |= one(i);
  all_ = one(n) - 1, high_ = 0;
  for (int v = 0; v < n; v++) {
    if (size(adj[v]) < 4 || size(adj[v]) > 5) return false;
    if (size(adj[v]) == 5) high_ |= one(v);
  }
  low_ = all_ & ~high_;
  return component(1, all_) == all_;
}

static void run_tests(const char* g6, bool list) {
  const int excess = size(low_) - size(high_);
  const bool ore = excess == 5;
  test(ore || excess <= 2, "eq.2", g6);

  bool cliques = true;                      // is the high graph a union of cliques?
  int largest = 0, degree = 0;
  std::vector<Set> parts;
  for (Set rest = high_; rest;) {
    Set c = component(one(first(rest)), high_);
    rest &= ~c;
    parts.push_back(c);
    largest = std::max(largest, size(c));
    cliques &= clique(c);
    EACH(v, c) degree = std::max(degree, size(adj[v] & high_));
  }
  if (degree <= 1) test(ore, "6.1", g6);

  Set in_pair = 0, detach = 0;
  for (int u = 0; u < n; u++) for (int v = u + 1; v < n; v++) {
    Set rest = all_ & ~one(u) & ~one(v), E = component(one(first(rest)), rest), D = rest & ~E;
    if (!D) continue;
    if (size(adj[u] & E) < size(adj[u] & D)) std::swap(E, D);
    bool ok = component(one(first(D)), rest) == D && component(one(first(E)), rest) == E;
    ok &= !(adj[u] & one(v)) && (high_ & one(u)) && (high_ & one(v));
    ok &= size(adj[u] & E) == 3 && size(adj[v] & E) == 3 && size(adj[u] & D) == 2 && size(adj[v] & D) == 2;
    ok &= !(in_pair & (one(u) | one(v)));
    Set b[32];
    memcpy(b, adj, sizeof b);               // E + u + v + uv has no 4-colouring
    b[u] |= one(v), b[v] |= one(u);
    ok &= !colourable(b, E | one(u) | one(v));
    memcpy(b, adj, sizeof b);               // nor has D + u + v with u, v identified
    b[u] |= adj[v];
    EACH(x, adj[v]) b[x] |= one(u);
    ok &= !colourable(b, D | one(u));
    test(ok, "3.10", g6);
    in_pair |= one(u) | one(v);
    if (size(D) == 4 && clique(D)) detach |= one(u) | one(v);
  }
  if (cliques && !ore) {
    bool ok = false;
    for (Set c : parts) ok |= size(c & ~detach) >= 3;
    test(ok, "6.2", g6);
  }

  if (n <= 14) {                            // Lemma 8.1; for given I the best B is explicit
    bool ok = true;
    std::vector<std::pair<Set, Set>> stack{{0, all_}};
    while (!stack.empty() && ok) {
      auto [I, more] = stack.back();
      stack.pop_back();
      int left = 0, right = 0;
      EACH(v, I) right += size(adj[v]) - 3;
      EACH(v, all_ & ~I) left += std::max(0, size(adj[v] & I) - (size(adj[v]) - 3));
      if (I) ok = left < right;
      EACH(v, more) stack.push_back({I | one(v), more & ~adj[v] & ~(one(v + 1) - 1)});
    }
    test(ok, "8.1", g6);
  }

  if (cliques && !ore && largest >= 3) {
    std::vector<Set> pairs;
    std::vector<int> need;
    for (Set c : parts) {
      if (size(c) == 2) pairs.push_back(c);
      if (size(c) >= 3) EACH(v, c) need.push_back(v);
    }
    triangles.clear();
    test(largest <= 4 && !reserve(pairs, 0, need), "8.2", g6);
    if (!pairs.empty()) tally["8.2 with a two-vertex high component"]++;
  }
  if (ore && cliques) printf("ORE %s\n", g6);
  if (list) printf("CRITICAL %s l-h=%d %s\n", g6, excess, cliques ? "cliques" : "-");
}

int main(int argc, char** argv) {
  bool list = argc > 1 && !strcmp(argv[1], "--list");
  char line[256];
  long read_ = 0, critical_ = 0;
  while (fgets(line, sizeof line, stdin)) {
    line[strcspn(line, "\r\n")] = 0;
    if (!line[0] || line[0] == '>') continue;
    if (!read(line)) { printf("bad input %s\n", line); return 2; }
    read_++;
    if (critical()) { critical_++; run_tests(line, list); }
  }
  printf("read %ld graphs, %ld of them 5-critical; %ld failures\n", read_, critical_, fails);
  for (auto& t : tally) printf("  %s: tested %ld times\n", t.first.c_str(), t.second);
  return fails ? 1 : 0;
}
