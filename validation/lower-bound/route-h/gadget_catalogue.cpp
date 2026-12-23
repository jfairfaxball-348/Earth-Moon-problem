// Every split of the gadget K4 v K(2,2,2) into two planar graphs, up to the symmetries of the octahedron,
// permutations of the four twins and exchange of the layers. Exhaustive, without SAT.
// Vertices as in hubs.py: 0..5 octahedron with k + 3 opposite k, 6..9 twins. One line per class: layer 1 as a
// 42-bit mask (bit i is entry i of hubs.GADGET), then the number of labelled splits in the class.
// The proofs do not use this list. It served to look for the facts, and gadget-splits.txt is a sample of it.
//
// usage: gadget_catalogue [PART PARTS]        in all 169508 classes and 385447008 labelled splits
// build: g++ -O3 -march=native -std=c++17 -I../../../tools/native -o gadget_catalogue gadget_catalogue.cpp
#include "earth_moon_planar.cpp"
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <unordered_set>
using namespace std;

typedef unsigned long long Mask;
typedef array<int, 10> Map;
static vector<Edge> E;
static int id[10][10];

static bool planar(Mask mask, int n) {
  vector<Edge> e;
  for (Mask m = mask; m; m &= m - 1) e.push_back(E[__builtin_ctzll(m)]);
  if ((int)e.size() > 3 * n - 6) return false;
  vector<int> all(e.size());
  for (size_t i = 0; i < all.size(); i++) all[i] = i;
  return e.size() < 9 || !nonplanar(n, e, all);
}

static Mask image(const Map &g, Mask x) {
  Mask y = 0;
  for (; x; x &= x - 1) { Edge e = E[__builtin_ctzll(x)]; y |= 1ULL << id[g[e.first]][g[e.second]]; }
  return y;
}

int main(int argc, char **argv) {
  int part = argc > 2 ? atoi(argv[1]) : 0, parts = argc > 2 ? atoi(argv[2]) : 1;
  Mask inside[11] = {};  // inside[n]: the edges among the first n vertices
  for (int i = 0; i < 10; i++) for (int j = i + 1; j < 10; j++) if (j != i + 3 || i > 2) {
    id[i][j] = id[j][i] = E.size();
    for (int n = j + 1; n < 11; n++) inside[n] |= 1ULL << E.size();
    E.push_back({i, j});
  }
  vector<Map> symmetries, twins;
  array<int, 3> p = {0, 1, 2};
  do for (int f = 0; f < 8; f++) {
    Map g;
    for (int i = 0; i < 3; i++) { int s = f >> i & 1; g[i] = p[i] + 3 * s; g[i + 3] = p[i] + 3 * !s; }
    for (int i = 6; i < 10; i++) g[i] = i;
    symmetries.push_back(g);
  } while (next_permutation(p.begin(), p.end()));
  Map t = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9};
  do twins.push_back(t); while (next_permutation(t.begin() + 6, t.end()));

  // Split the octahedron first, one representative per class.
  vector<Mask> boards;
  for (Mask x = inside[6] + 1; x; ) {
    x = (x - 1) & inside[6];
    Mask least = ~0ULL;
    for (auto &g : symmetries) least = min(least, min(image(g, x), inside[6] & ~image(g, x)));
    if (least == x) boards.push_back(x);
  }
  unsigned long long total = 0;
  size_t classes = 0;
  for (size_t b = part; b < boards.size(); b += parts) {
    Mask board = boards[b];
    vector<pair<Map, bool>> fix;  // symmetries that keep the board, with or without exchanging the layers
    unordered_set<Mask> orbit;
    for (auto &g : symmetries) {
      Mask y = image(g, board), z = inside[6] & ~y;
      orbit.insert(y); orbit.insert(z);
      if (y == board) fix.push_back({g, false});
      if (z == board) fix.push_back({g, true});
    }
    // Then add the twins one at a time: `a` lists each twin's layer-1 neighbours on the octahedron, in non-decreasing order.
    map<Mask, size_t> found;
    unordered_set<Mask> seen;
    vector<int> a(4);
    auto grow = [&](auto &&self, int k, Mask x) -> void {
      int v = 6 + k;
      if (k == 4) {
        if (seen.count(x)) return;
        unordered_set<Mask> images;
        for (auto &[g, swap] : fix) for (auto &q : twins) {
          Mask y = image(q, image(g, x));
          images.insert(swap ? inside[10] & ~y : y);
        }
        seen.insert(images.begin(), images.end());
        found[*min_element(images.begin(), images.end())] = images.size();
        return;
      }
      for (a[k] = k ? a[k - 1] : 0; a[k] < 64; a[k]++) for (int among = 0; among < 1 << k; among++) {
        Mask y = x;
        for (int i = 0; i < 6; i++) if (a[k] >> i & 1) y |= 1ULL << id[i][v];
        for (int i = 0; i < k; i++) if (among >> i & 1) y |= 1ULL << id[6 + i][v];
        if (planar(y, v + 1) && planar(inside[v + 1] & ~y, v + 1)) self(self, k + 1, y);
      }
    };
    grow(grow, 0, board);
    for (auto &[x, size] : found) { printf("%llu %zu\n", x, size * orbit.size()); total += size * orbit.size(); }
    classes += found.size();
  }
  fprintf(stderr, "part %d of %d: %zu classes, %llu labelled splits\n", part, parts, classes, total);
}
