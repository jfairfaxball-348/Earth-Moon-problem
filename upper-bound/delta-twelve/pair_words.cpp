// Second program for the word table of Theorem 2 (check_pair.py has the first and the definitions).
//
//   g++ -O2 -std=c++17 -o pair_words pair_words.cpp && ./pair_words 14
//
// It prints F(alpha, beta, n): the largest number of pairings {a b | a' b'} on alpha A-letters and beta
// B-letters that one cyclic word of length n crosses; then the words that cross all 200.
// check_pair.py builds words from the gaps left by their first letter.  This program builds them from left to
// right with a stack of open letters, and counts crossings by scanning each labelled word for each pairing.
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <set>
#include <string>
#include <vector>
using namespace std;
typedef vector<int> V;

static int n;
static vector<V> words;

// Position i repeats an open letter (closing the ones opened after it) or starts a new one.
static void extend(int i, V &w, V open, int next) {
  if (i == n) {
    if (w[0] != w[n - 1]) words.push_back(w);
    return;
  }
  for (int k = (int)open.size() - 1; k >= 0; k--) {
    if (i && w[i - 1] == open[k]) continue;
    w[i] = open[k];
    extend(i + 1, w, V(open.begin(), open.begin() + k + 1), next);
  }
  w[i] = next;
  open.push_back(next);
  extend(i + 1, w, open, next + 1);
}

// Least form under rotation and reflection.
static V least(const V &w) {
  V best;
  for (int flip = 0; flip < 2; flip++)
    for (int r = 0; r < n; r++) {
      V t(n), name(n, -1);
      int k = 0;
      for (int i = 0; i < n; i++) {
        int x = w[flip ? ((r - i) % n + n) % n : (r + i) % n];
        if (name[x] < 0) name[x] = k++;
        t[i] = name[x];
      }
      if (best.empty() || t < best) best = t;
    }
  return best;
}

// A-letters are 0..4 and B-letters 5..9.
static bool crosses(const V &w, int a, int b, int a2, int b2) {
  int first = -1, last = -1, changes = 0;
  for (int x : w) {
    int side = (x == a || x == b) ? 0 : (x == a2 || x == b2) ? 1 : -1;
    if (side < 0) continue;
    if (last < 0) first = side;
    else if (side != last) changes++;
    last = side;
  }
  if (last >= 0 && last != first) changes++;
  return changes >= 4;
}

int main(int argc, char **argv) {
  int top = argc > 1 ? atoi(argv[1]) : 14;
  vector<vector<V>> F(6, vector<V>(6, V(top + 1, 0)));
  set<string> full;
  for (n = 4; n <= top; n++) {
    words.clear();
    V w(n);
    extend(0, w, V(), 0);
    set<V> classes;
    for (auto &x : words) classes.insert(least(x));
    for (auto &c : classes) {
      int k = *max_element(c.begin(), c.end()) + 1;
      if (k > 10) continue;
      for (int mask = 0; mask < 1 << k; mask++) {
        int na = 0, nb = 0;
        V name(k), x(n);
        for (int j = 0; j < k; j++) name[j] = mask >> j & 1 ? na++ : 5 + nb++;
        if (na > 5 || nb > 5) continue;
        for (int i = 0; i < n; i++) x[i] = name[c[i]];
        for (int al = max(na, 2); al <= 5; al++)
          for (int be = max(nb, 2); be <= 5; be++) {
            int f = 0;
            for (int a = 0; a < al; a++)
              for (int a2 = a + 1; a2 < al; a2++)
                for (int b = 5; b < 5 + be; b++)
                  for (int b2 = 5; b2 < 5 + be; b2++)
                    if (b != b2) f += crosses(x, a, b, a2, b2);
            F[al][be][n] = max(F[al][be][n], f);
            if (al == 5 && be == 5 && f == 200) {
              string s;
              for (int y : x) s += y < 5 ? 'A' + y : '1' + y - 5;
              full.insert(s);
            }
          }
      }
    }
  }
  for (int al = 2; al <= 5; al++)
    for (int be = al; be <= 5; be++) {
      printf("  (%d,%d) of %3d: ", al, be, al * (al - 1) / 2 * be * (be - 1));
      for (int m = 4; m <= top; m++) printf(" %d", F[al][be][m]);
      printf("\n");
    }
  printf("words crossing all 200 pairings:");
  for (auto &s : full) printf(" %s", s.c_str());
  printf("\n");
}
