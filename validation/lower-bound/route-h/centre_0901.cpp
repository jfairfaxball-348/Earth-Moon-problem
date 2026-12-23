// The centre of candidate 0901 is K3 v C4 v C5: 12 vertices, 59 edges. Is it biplanar?
// Two planar layers on 12 vertices hold at most 60 edges, so in a split one layer would be a triangulation D.
// The other layer would then be the complement of D without a five-cycle and two further edges, all disjoint,
// because those seven edges are what K12 has and K3 v C4 v C5 lacks. This program tries every such choice.
//
// usage: centre_0901 list             the triangulations on 12 vertices, one per line, as neighbours in cyclic order
//        centre_0901 PART PARTS       test the triangulations PART, PART + PARTS, ...
// build: g++ -O3 -march=native -std=c++17 -I../../../tools/native -o centre_0901 centre_0901.cpp
#include "earth_moon_planar.cpp"
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <set>
#include <string>
using namespace std;

static const int n = 12;
typedef vector<vector<int>> Rotation;  // the neighbours of every vertex in clockwise order

// The least breadth-first code over all starting edges and both orientations: equal exactly for isomorphic triangulations.
static string code(const Rotation &R) {
  string best;
  for (int mirror = 0; mirror < 2; mirror++) for (int a = 0; a < n; a++) for (int b : R[a]) {
    int number[n], first[n], order[n], k = 0;
    memset(number, -1, sizeof number);
    number[a] = k; order[k++] = a; first[a] = b;
    number[b] = k; order[k++] = b; first[b] = a;
    string s;
    bool worse = false;
    for (int i = 0; i < k && !worse; i++) {
      const auto &r = R[order[i]];
      int d = r.size(), p = find(r.begin(), r.end(), first[order[i]]) - r.begin();
      for (int j = 0; j < d; j++) {
        int w = r[((mirror ? p - j : p + j) % d + d) % d];
        if (number[w] < 0) { number[w] = k; order[k++] = w; first[w] = order[i]; }
        s.push_back('a' + number[w]);
      }
      s.push_back('|');
      worse = !best.empty() && s.compare(0, s.size(), best, 0, s.size()) > 0;
    }
    if (!worse && (best.empty() || s < best)) best = s;
  }
  return best;
}

static bool adjacent(const Rotation &R, int a, int b) { return find(R[a].begin(), R[a].end(), b) != R[a].end(); }

static void insert_between(vector<int> &r, int x, int y, int z) {
  for (int i = 0, k = r.size(); i < k; i++) {
    int u = r[i], v = r[(i + 1) % k];
    if ((u == x && v == y) || (u == y && v == x)) { r.insert(r.begin() + i + 1, z); return; }
  }
  fprintf(stderr, "rotation error\n");
  exit(2);
}

// All triangulations: edge flips connect them (Wagner), starting from the double wheel. Their number is 7595.
static vector<Rotation> triangulations() {
  Rotation R(n);
  for (int i = 0, m = n - 2; i < m; i++) {
    R[i] = {(i + 1) % m, n - 2, (i + m - 1) % m, n - 1};
    R[n - 2].push_back(i);
    R[n - 1].push_back(m - 1 - i);
  }
  vector<Rotation> all{R};
  set<string> seen{code(R)};
  for (size_t q = 0; q < all.size(); q++) {
    Rotation T = all[q];
    for (int a = 0; a < n; a++) for (int b : T[a]) if (a < b) {
      int d = T[a].size(), p = find(T[a].begin(), T[a].end(), b) - T[a].begin();
      int c = T[a][(p + 1) % d], e = T[a][(p + d - 1) % d];
      if (adjacent(T, c, e)) continue;
      Rotation U = T;
      U[a].erase(find(U[a].begin(), U[a].end(), b));
      U[b].erase(find(U[b].begin(), U[b].end(), a));
      insert_between(U[c], a, b, e);
      insert_between(U[e], a, b, c);
      if (seen.insert(code(U)).second) all.push_back(U);
    }
  }
  if (all.size() != 7595) { fprintf(stderr, "%zu triangulations, not 7595\n", all.size()); exit(2); }
  return all;
}

int main(int argc, char **argv) {
  vector<Rotation> all = triangulations();
  if (argc == 2 && !strcmp(argv[1], "list")) {
    for (auto &T : all) printf("%s\n", code(T).c_str());
    return 0;
  }
  if (argc != 3) { fprintf(stderr, "usage: centre_0901 list | PART PARTS\n"); return 2; }
  int part = atoi(argv[1]), parts = atoi(argv[2]);
  long long cycles = 0, tests = 0, splits = 0;
  for (size_t q = part; q < all.size(); q += parts) {
    bool A[n][n];
    int left[n];
    memset(A, 1, sizeof A);
    for (int i = 0; i < n; i++) { A[i][i] = false; left[i] = n - 1 - (int)all[q][i].size(); for (int j : all[q][i]) A[i][j] = false; }
    vector<Edge> E;
    for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if (A[i][j]) E.push_back({i, j});
    // The second layer has 29 edges, so its least degree is at least two; `left` prunes with that.
    for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) if (A[a][b]) for (int c = a + 1; c < n; c++) if (c != b && A[b][c])
      for (int d = a + 1; d < n; d++) if (d != b && d != c && A[c][d]) for (int e = b + 1; e < n; e++) if (e != c && e != d && A[d][e] && A[e][a]) {
        int cycle[5] = {a, b, c, d, e}, on[n] = {};
        bool rest[n][n], enough = true;
        memcpy(rest, A, sizeof A);
        for (int i = 0; i < 5; i++) {
          int u = cycle[i], v = cycle[(i + 1) % 5];
          on[u] = 1; rest[u][v] = rest[v][u] = false; enough = enough && left[u] >= 4;
        }
        if (!enough) continue;
        cycles++;
        vector<Edge> M;
        for (auto &x : E) if (!on[x.first] && !on[x.second]) M.push_back(x);
        for (size_t i = 0; i < M.size(); i++) for (size_t j = i + 1; j < M.size(); j++) {
          Edge x = M[i], y = M[j];
          if (x.first == y.first || x.first == y.second || x.second == y.first || x.second == y.second) continue;
          if (min(min(left[x.first], left[x.second]), min(left[y.first], left[y.second])) < 3) continue;
          vector<Edge> P;
          for (auto &z : E) if (rest[z.first][z.second] && z != x && z != y) P.push_back(z);
          vector<int> all29(P.size());
          for (size_t k = 0; k < P.size(); k++) all29[k] = k;
          tests++;
          if (P.size() == 29 && nonplanar(n, P, all29)) continue;
          splits++;
          printf("split: triangulation %zu, five-cycle %d %d %d %d %d, edges %d-%d %d-%d\n", q, a, b, c, d, e, x.first, x.second, y.first, y.second);
        }
      }
  }
  printf("part %d of %d: %lld five-cycles, %lld planarity tests, %lld splits\n", part, parts, cycles, tests, splits);
}
