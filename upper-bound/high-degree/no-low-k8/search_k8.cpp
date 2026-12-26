// Search for the reductions behind the theorem of README.md.
//
//     search_k8 drawings.txt [-t seconds] [-s seed] [-f] < numbers > records
//
// For each drawing (given by its number in the list) a SAT solver proposes a placement: which regions are used, which sides have the same apex,
// which neighbours are counted where, in agreement with the facts F1 to F14 of README.md. Then the program looks for a reduction: new edges among
// the outside vertices, in both layers, that no colouring of type a or b survives. It drops everything that is not needed and adds the clause "not
// all of these premises". This goes on until no placement is left. Nothing here has to be trusted: check_k8.cpp checks the records.
//
// -t  processor time for each drawing (600)      -s  seed (1)      -f  also use "further neighbours" and the facts F15, F16
//
// Build: g++ -O2 -std=c++17 search_k8.cpp -o search_k8 -lcadical      (Debian, Ubuntu: package libcadical-dev, version 1.7.4 or later)
#ifndef PLANAR
#define PLANAR "../../../tools/native/earth_moon_planar.cpp"
#endif
#include PLANAR
#include <cadical.hpp>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <fstream>
#include <functional>
#include <iostream>
#include <map>
#include <numeric>
#include <random>
#include <set>
#include <sstream>
#include <string>
#include <unordered_map>
using std::string;
using std::vector;
typedef uint64_t Set;                              // of regions, walks or named vertices
typedef std::pair<int, int> Place;                 // of an outside vertex in one layer: (walk, rank), or (region, -1) if only the region is known
typedef std::pair<int, int> Link;                  // u, x: new edges from u to all outside neighbours of x
typedef std::array<int, 3> Move;                   // layer, u, v: a new edge; 3, u, x: a link
static double now() { timespec t; clock_gettime(CLOCK_PROCESS_CPUTIME_ID, &t); return t.tv_sec + 1e-9 * t.tv_nsec; }
static int size(Set x) { return __builtin_popcountll(x); }
static Set bit(int z) { return Set(1) << z; }

// ============================================================================================ the drawing
// All corners of the boundary walks are numbered. Side c leads from the corner c to the next corner. A walk with one corner has no side
static const int MC = 72, MR = 40;                 // most corners, most regions
struct Walk { int region, layer, m, first; vector<int> w; };
static vector<Walk> walks;
static int NR, NC;                                 // regions, corners
static int rlay[MR], rmask[MR];                    // by region: layer, vertices on the boundary
static bool several[MR];                           // ... several walks?
static vector<int> rwalks[MR], rcorners[MR];
static int walk[MC], place[MC], at[MC], region[MC], lay[MC], nx[MC], pv[MC];
static bool side[MC], lonely[8];                   // is there a side? has the vertex no edges in one of the layers?
static vector<int> corners[8][2], regions[2];
static int elay[8][8], sides[8][8][2];             // layer and the two sides of each edge
static void load(const vector<int>& a) {
    int k = 0;
    NR = a[k++]; NC = 0;
    walks.clear();
    for (auto& v : corners) v[0].clear(), v[1].clear();
    for (auto& v : regions) v.clear();
    memset(lonely, 0, sizeof lonely); memset(elay, -1, sizeof elay); memset(sides, -1, sizeof sides);
    for (int f = 0; f < NR; f++) {
        rlay[f] = a[k++];
        int n = a[k++];
        rmask[f] = 0; rwalks[f].clear(); rcorners[f].clear(); several[f] = n > 1;
        regions[rlay[f]].push_back(f);
        while (n--) {
            Walk w{f, rlay[f], a[k++], NC, {}};
            for (int j = 0; j < w.m; j++, NC++) {
                int q = a[k++];
                w.w.push_back(q);
                rmask[f] |= 1 << q;
                walk[NC] = walks.size(); place[NC] = j; at[NC] = q; region[NC] = f; lay[NC] = rlay[f]; side[NC] = w.m > 1;
                nx[NC] = w.first + (j + 1) % w.m; pv[NC] = w.first + (j + w.m - 1) % w.m;
                rcorners[f].push_back(NC); corners[q][rlay[f]].push_back(NC);
            }
            if (w.m == 1) lonely[w.w[0]] = true;
            rwalks[f].push_back(walks.size());
            walks.push_back(w);
        }
    }
    for (int c = 0; c < NC; c++) if (side[c]) {
        int x = at[c], y = at[nx[c]], i = elay[x][y] >= 0;
        elay[x][y] = elay[y][x] = lay[c];
        sides[x][y][i] = sides[y][x][i] = c;
    }
}
static bool triangle(int f) { return !several[f] && rcorners[f].size() == 3; }

// ============================================================================================ the facts as clauses
// The letters are those of the records and of check_k8.cpp (o, p sides; c, d corners; f, g regions):
//   U f used     E o p same apex     X o p the same for two layers     J o c the apex of o is joined to the corner c     S o c ... and counted there
//   N o q ... to the vertex q in this layer     R o g the apex of o lies in g     K c k at least k neighbours counted at c     P c k ... further neighbours
//   C c d common further neighbour     B c d all further neighbours at c are counted at d     V c virtual corner     A f only one outside vertex
static CaDiCaL::Solver* sat;
static int nv, no, loose;                          // variables; one that is false; "layer 0 is the loose one"
static bool further = false;
static int U[MR], A[MR], V[MC], J[MC][MC], S[MC][MC], E[MC][MC], X[MC][MC], C[MC][MC], B[MC][MC], R[MC][MR], N[MC][8], K[MC][6], P[MC][6], T[MC][2], cond_[8][8];
static int nw() { return ++nv; }
static void cl(const vector<int>& c) { for (int x : c) sat->add(x); sat->add(0); }
typedef vector<int> Unary;                         // u[i]: at least i + 1
static Unary sum(const Unary& a, const Unary& b, int cap) {
    int A = a.size(), B = b.size(), n = std::min(A + B, cap);
    Unary r(n);
    for (int& x : r) x = nw();
    vector<int> c;
    for (int i = 0; i <= A; i++) for (int j = 0; j <= B; j++) {
        int s = i + j;
        if (s > 0) { c.clear(); if (i) c.push_back(-a[i-1]); if (j) c.push_back(-b[j-1]); c.push_back(r[std::min(s, n) - 1]); cl(c); }
        if (s < n) { c.clear(); if (i < A) c.push_back(a[i]); if (j < B) c.push_back(b[j]); c.push_back(-r[s]); cl(c); }
    }
    return r;
}
static int cond(int x, int y) {                    // F13
    if (x > y) std::swap(x, y);
    int& v = cond_[x][y];
    if (v) return v;
    v = nw();
    vector<int> d{-v};
    for (int s = 0; s < 2; s++) {
        int a = sides[x][y][s], b = sides[x][y][1-s];
        if (!triangle(region[a])) continue;
        int z = at[nx[nx[a]]], c = nw();
        d.push_back(c);
        cl({-c, -U[region[a]]});
        vector<int> e{-c, -U[region[b]]};
        for (int p : rcorners[region[b]]) if (side[p] && at[p] == z && p != b && pv[p] != b) { int h = nw(); cl({-h, E[b][p]}); cl({-h, E[b][pv[p]]}); e.push_back(h); }
        cl(e);
    }
    cl(d);
    return v;
}
static bool cuts_up(const vector<int>& w, int l) {     // can edges of the other layer cut the polygon w into triangles?
    int m = w.size();
    vector<vector<char>> t(m, vector<char>(m, 0));
    for (int L = 1; L < m; L++) for (int i = 0; i + L < m; i++) {
        int j = i + L;
        if (L == 1) { t[i][j] = 1; continue; }
        if (!(i == 0 && j == m - 1) && (w[i] == w[j] || elay[w[i]][w[j]] == l)) continue;
        for (int k = i + 1; k < j; k++) if (t[i][k] && t[k][j]) t[i][j] = 1;
    }
    return t[0][m-1];
}
static bool open_corner(int c) { int x = at[pv[c]], y = at[nx[c]]; return x != y && elay[x][y] != lay[c]; }
static int is_loose(int l) { return l == 0 ? loose : -loose; }
static void apexes(int o) {                        // F2 to F5
    int f = region[o];
    cl({-U[f], J[o][o]}); cl({-U[f], J[o][nx[o]]});
    auto& G = regions[1 - lay[o]];
    vector<int> c{-U[f]};
    for (int g : G) { R[o][g] = nw(); cl({-R[o][g], U[g]}); cl({-R[o][g], U[f]}); c.push_back(R[o][g]); }
    cl(c);
    for (size_t i = 0; i < G.size(); i++) for (size_t j = 0; j < i; j++) cl({-R[o][G[i]], -R[o][G[j]]});
    c.clear();
    for (int q = 0; q < 8; q++) {
        int n = N[o][q] = nw();
        c.push_back(-n);
        vector<int> d{-n}, H;
        for (int k : rcorners[f]) if (at[k] == q) { H.push_back(k); d.push_back(J[o][k]); cl({n, -J[o][k]}); }
        cl(d);
        for (size_t i = 0; i < H.size(); i++) for (size_t j = 0; j < i; j++) {
            vector<int> e{-J[o][H[i]], -J[o][H[j]]};
            if (V[H[i]]) e.push_back(V[H[i]]);
            if (V[H[j]]) e.push_back(V[H[j]]);
            cl(e);
        }
    }
    cl(c);
}
static void equalities(int f) {                    // F6 to F8
    vector<int> O;
    for (int p : rcorners[f]) if (side[p]) O.push_back(p);
    for (int o : O) for (int t : O) if (o < t) {
        int s = E[o][t] = E[t][o] = nw();
        cl({-s, U[f]});
        for (int c : rcorners[f]) { cl({-s, -J[o][c], J[t][c]}); cl({-s, J[o][c], -J[t][c]}); }
        for (int g : regions[1 - rlay[f]]) { cl({-s, -R[o][g], R[t][g]}); cl({-s, R[o][g], -R[t][g]}); }
    }
    for (int o : O) for (int t : O) for (int k : O) if (o < k && t != o && t != k) cl({-E[o][t], -E[t][k], E[o][k]});
    for (int r : rwalks[f]) {
        int m = walks[r].m, b = walks[r].first;
        if (m > 2) for (int i = 0; i < m; i++) for (int j = 0; j < m; j++) {
            if (j == i || j == (i + 1) % m) continue;
            bool left[16] = {};
            for (int t = 0; t < ((j - i - 1) % m + m) % m; t++) left[(i + 1 + t) % m] = true;
            for (int sd = 0; sd < 2; sd++) {
                bool cc[16] = {};
                for (int t = 0; t < m; t++) if (t != i && left[t] == (sd == 0)) cc[t] = cc[(t + 1) % m] = true;
                for (int t = 0; t < m; t++) if (t != i && left[t] == (sd == 0)) for (int k = 0; k < m; k++) if (!cc[k]) cl({-J[b+i][b+j], -J[b+t][b+k], E[b+i][b+t]});
            }
        }
    }
    int a = A[f] = nw();
    vector<int> d{a, -U[f]};
    for (int o : O) if (o != O[0]) { cl({-a, E[O[0]][o]}); d.push_back(-E[O[0]][o]); }
    cl({-a, U[f]});
    if (!several[f]) { cl(d); return; }
    cl({-a, is_loose(rlay[f])});
    for (int o : O) for (int c : rcorners[f]) cl({-a, J[o][c]});
    for (int r : rwalks[f]) if (walks[r].m > 1) {
        vector<int> d{a};
        for (int j = 1; j < walks[r].m; j++) d.push_back(-E[walks[r].first][walks[r].first + j]);
        cl(d);
    }
}
static void counting() {                           // F10
    for (int o = 0; o < NC; o++) if (side[o] && lay[o] == 0) for (int p = 0; p < NC; p++) if (side[p] && lay[p] == 1) {
        int v = X[o][p] = X[p][o] = nw();
        cl({-v, R[o][region[p]]}); cl({-v, R[p][region[o]]});
    }
    for (int l = 0; l < 2; l++) for (int f : regions[l]) for (int o : rcorners[f]) for (int t : rcorners[f]) if (o < t && side[o] && side[t])
        for (int p = 0; p < NC; p++) if (X[o][p] && X[t][p]) { cl({-X[o][p], -X[t][p], E[o][t]}); cl({-E[o][t], -X[o][p], X[t][p]}); cl({-E[o][t], X[o][p], -X[t][p]}); }
    // T: the apex of o is the apex of a side at q in the other layer, too (q: end s of o)
    for (int o = 0; o < NC; o++) if (side[o]) for (int s = 0; s < 2; s++) {
        int q = at[s ? nx[o] : o], x = T[o][s] = nw();
        if (lonely[q]) { cl({-x}); continue; }
        vector<int> d{-x};
        for (int p = 0; p < NC; p++) if (X[o][p] && (at[p] == q || at[nx[p]] == q)) { d.push_back(X[o][p]); cl({x, -X[o][p]}); }
        cl(d);
    }
    for (int o = 0; o < NC; o++) if (side[o]) for (int c : rcorners[region[o]]) {
        if (side[c] && (lay[c] == 1 || lonely[at[c]])) { S[o][c] = J[o][c]; continue; }
        int x = S[o][c] = nw();
        cl({-x, J[o][c]});
        if (!side[c]) continue;
        vector<int> d{x, -J[o][c]};
        for (int s : {1, 0}) {                     // not counted: the apex of a side at c, and in layer 1 the apex of a side at q
            int e = s ? pv[c] : c, g = T[e][s];
            if (e == o) { cl({-x, -g}); d.push_back(g); }
            else { cl({-x, -E[o][e], -g}); int h = nw(); cl({-h, E[o][e]}); cl({-h, g}); d.push_back(h); }
        }
        cl(d);
    }
}
static void numbers(int c) {                       // F11
    int f = region[c], m = walks[walk[c]].m, a = pv[c], b = c, same = 0;
    Unary k;
    auto more = [&](int y) { k = k.empty() ? Unary{y} : sum(k, {y}, 6); };
    if (m > 1) {
        same = E[a][b];
        int d = nw();                              // the apex of side b is counted and not the apex of side a
        cl({-d, U[f]}); cl({-d, -same}); cl({-d, S[b][c]}); cl({d, -U[f], same, -S[b][c]});
        more(S[a][c]); more(d);
    }
    vector<int> T;
    for (int t : rcorners[f]) if (side[t] && (m == 1 || (t != a && t != b))) {
        int x = S[t][c];
        if (m > 1) {
            x = nw();
            cl({x, -J[t][c], E[t][a], E[t][b]}); cl({-x, J[t][c]}); cl({-x, -E[t][a]}); cl({-x, -E[t][b]}); cl({-x, -same});
        }
        int y = nw();
        cl({-y, x});
        vector<int> d{y, -x};
        for (int u : T) { cl({-y, -E[t][u]}); d.push_back(E[t][u]); }
        cl(d);
        T.push_back(t);
        more(y);
    }
    Unary p(m > 1 ? 3 : 5);
    for (int& x : p) x = nw();
    cl({-p[0], U[f]});
    if (m > 1) cl({-p[0], -same});
    for (size_t i = 1; i < p.size(); i++) cl({-p[i], p[i-1]});
    for (size_t i = 0; i < p.size(); i++) P[c][i+1] = p[i];
    k = k.empty() ? p : sum(k, p, 6);
    if (k.size() > 5) cl({-k[5]});
    for (int r = 1; r < 6; r++) K[c][r] = r <= (int)k.size() ? k[r-1] : no;
    if (m == 1) cl({-A[f], -K[c][2]});
}
static void common(int f) {                        // F15 and F16
    for (int c : rcorners[f]) for (int d : rcorners[f]) if (c < d && at[c] != at[d]) {
        int v = C[c][d] = C[d][c] = nw();
        cl({-v, P[c][1]}); cl({-v, P[d][1]}); cl({-v, -A[f]});
        for (int i = 0; i < 2; i++) {
            int a = i ? c : d, b = i ? d : c, y = B[a][b] = nw();
            cl({y, P[a][1]}); cl({-y, -P[a][1], v});
            for (int r = 1; r < 6; r++) if (P[a][r]) { if (P[b][r]) cl({-y, -P[a][r], P[b][r]}); else cl({-y, -P[a][r]}); }
        }
        if (walk[c] != walk[d]) continue;
        bool points = true;
        for (int r : rwalks[f]) if (r != walk[c] && walks[r].m > 1) points = false;
        if (!points) continue;
        vector<int> e{-B[c][d], -B[d][c], -K[c][5], -K[d][5]};
        for (int g : regions[rlay[f]]) if (g != f) e.push_back(U[g]);
        for (int p = c; p != d; p = nx[p]) if (p != c) e.push_back(-E[c][p]);
        for (int p = d; p != c; p = nx[p]) if (p != d) e.push_back(-E[d][p]);
        cl(e);
    }
}
static void alone(int f) {                         // F9
    int p0 = -1;
    for (int p : rcorners[f]) if (side[p]) { p0 = p; break; }
    for (int o = 0; o < NC; o++) if (side[o] && lay[o] != rlay[f]) cl({-A[f], -R[o][f], R[p0][region[o]]});
    for (int h : regions[1 - rlay[f]]) for (int o : rcorners[h]) for (int t : rcorners[h]) if (o < t && side[o] && side[t]) cl({-A[f], -R[o][f], -R[t][f], E[o][t]});
}
static void virtual_corner(int c) {                // F12
    int f = region[c];
    cl({-V[c], is_loose(lay[c])}); cl({-V[c], U[f]}); cl({-V[c], E[pv[c]][c]}); cl({-V[c], cond(at[pv[c]], at[nx[c]])});
    vector<int> d{-V[c]};
    for (int e : rcorners[f]) if (e < c && side[e] && at[e] == at[c] && open_corner(e)) {
        int h = nw();
        d.push_back(h);
        cl({-h, cond(at[pv[e]], at[nx[e]])}); cl({-h, E[c][e]});
        if (pv[e] != c) cl({-h, E[c][pv[e]]});
        if (V[e]) cl({-h, -V[e]});
    }
    cl(d);
}
static void degree(int q) {                        // F14
    Unary t;
    for (int l = 0; l < 2; l++) for (int c : corners[q][l]) {
        Unary k;
        for (int r = 1; r < 6; r++) if (K[c][r] != no) k.push_back(K[c][r]);
        if (V[c]) { int x = nw(); cl({-x, K[c][1]}); cl({-x, -V[c]}); cl({x, -K[c][1], V[c]}); k[0] = x; }
        t = t.empty() ? k : sum(t, k, 6);
    }
    while (t.size() < 6) t.push_back(no);
    cl({-t[5]});
    if (!lonely[q]) { cl({t[4]}); return; }
    cl({t[3]});
    for (int l = 0; l < 2; l++) for (int c : corners[q][l]) if (side[c]) cl({t[4], -U[region[c]]});
}
static void build() {
    nv = 0;
    memset(V, 0, sizeof V); memset(J, 0, sizeof J); memset(S, 0, sizeof S); memset(E, 0, sizeof E); memset(X, 0, sizeof X); memset(C, 0, sizeof C); memset(B, 0, sizeof B);
    memset(R, 0, sizeof R); memset(N, 0, sizeof N); memset(K, 0, sizeof K); memset(P, 0, sizeof P); memset(T, 0, sizeof T); memset(cond_, 0, sizeof cond_);
    no = nw(); cl({-no});
    loose = nw();
    for (int f = 0; f < NR; f++) U[f] = nw();
    vector<int> polygons;                          // regions that can be unused in the loose layer
    for (int f = 0; f < NR; f++) if (!triangle(f)) {
        if (several[f] || !cuts_up(walks[rwalks[f][0]].w, rlay[f])) cl({U[f]});
        else cl({U[f], is_loose(rlay[f])}), polygons.push_back(f);
    }
    for (int l = 0; l < 2; l++) { vector<int> c; for (int f : regions[l]) c.push_back(U[f]); cl(c); }                    // F1
    for (int o = 0; o < NC; o++) if (side[o]) for (int c : rcorners[region[o]]) { J[o][c] = nw(); cl({-J[o][c], U[region[o]]}); }
    for (int c = 0; c < NC; c++) if (walks[walk[c]].m > 2 && open_corner(c))
        for (int d : rcorners[region[c]]) if (d < c && at[d] == at[c] && side[d] && open_corner(d)) { V[c] = nw(); break; }
    for (int o = 0; o < NC; o++) if (side[o]) apexes(o);
    for (int f = 0; f < NR; f++) equalities(f);
    counting();
    for (int f = 0; f < NR; f++) {
        for (int o : rcorners[f]) for (int t : rcorners[f]) if (o < t && side[o] && side[t]) for (int c : rcorners[f]) if (!side[c]) { cl({-E[o][t], -S[o][c], S[t][c]}); cl({-E[o][t], S[o][c], -S[t][c]}); }
        for (int c : rcorners[f]) numbers(c);
    }
    if (further) for (int f = 0; f < NR; f++) common(f);
    for (int f = 0; f < NR; f++) alone(f);
    for (int f : polygons) {                       // F1: an unused polygon
        auto& w = walks[rwalks[f][0]].w;
        int m = w.size();
        for (int i = 0; i < m; i++) for (int j = i + 2; j < m; j++) if (!(i == 0 && j == m - 1) && w[i] != w[j] && elay[w[i]][w[j]] != rlay[f]) cl({U[f], cond(w[i], w[j])});
    }
    for (int c = 0; c < NC; c++) if (V[c]) virtual_corner(c);
    for (int q = 0; q < 8; q++) degree(q);
}

// ============================================================================================ the placement
static vector<char> val;                           // values of the unknowns
static inline bool tr(int x) { return x > 0 ? val[x] : !val[-x]; }
static int where[MC];                              // region of the apex in the other layer
static Set used;                                   // used regions
static bool solve() {
    if (sat->solve() != 10) return false;
    val.assign(nv + 1, 0);
    for (int i = 1; i <= nv; i++) val[i] = sat->val(i) > 0;
    used = 0;
    for (int f = 0; f < NR; f++) if (val[U[f]]) used |= bit(f);
    for (int o = 0; o < NC; o++) { where[o] = -1; if (side[o]) for (int g : regions[1 - lay[o]]) if (val[R[o][g]]) where[o] = g; }
    return true;
}
static int counted(int c) { int k = 0; for (int r = 1; r < 6; r++) k += val[K[c][r]]; return k; }

// ============================================================================================ two links at a common neighbour
// Let u and v be two neighbours of e, apexes of sides at e. If the links u -> x and v -> y with x != y can be drawn, no colouring of type a or b is left.
// So here only the drawing has to be tested, and there is a direct test for two links
static bool empty_[MC];                            // corners that must have no counted neighbours, so that no link has to reach them (a premise)
static int lmask[MR];                              // vertices with a corner on this region that a link has to reach
static Set reach[8][2], rset[MR];                  // walks with such a corner of q, by layer; walks of a region
static void set_empty() {
    for (int q = 0; q < 8; q++) for (int l = 0; l < 2; l++) { reach[q][l] = 0; for (int p : corners[q][l]) if (!empty_[p]) reach[q][l] |= bit(walk[p]); }
    for (int f = 0; f < NR; f++) {
        rset[f] = lmask[f] = 0;
        for (int r : rwalks[f]) rset[f] |= bit(r);
        for (int p : rcorners[f]) if (!empty_[p]) lmask[f] |= 1 << at[p];
    }
}
static int count(int r, int q) { int s = 0; for (int i = 0; i < walks[r].m; i++) s += walks[r].w[i] == q && !empty_[walks[r].first + i]; return s; }
static bool alternate(int ou, int x, int ov, int y) {      // on this walk: do the ends of the two links alternate?
    vector<std::pair<int, int>> L{{place[ou] * 3 + 2, 0}, {place[ov] * 3 + 2, 1}};
    auto& w = walks[walk[ou]];
    for (int i = 0; i < w.m; i++) if (!empty_[w.first + i]) { if (w.w[i] == x) L.push_back({3 * i + 1, 0}); if (w.w[i] == y) L.push_back({3 * i + 1, 1}); }
    std::sort(L.begin(), L.end());
    int a = 0;
    for (size_t i = 0; i < L.size(); i++) a += L[i].second != L[(i + L.size() - 1) % L.size()].second;
    return a >= 4;
}
// One layer; u lies in region f (at the side ou; -1: anywhere), v in region g. 1: both links can be drawn, 2: they can if no other used region touches both x and y, 0: perhaps not
static int two_drawn(int l, int f, int ou, int g, int ov, int x, int y) {
    Set tu = reach[x][l], tv = reach[y][l];
    bool du = ou < 0, dv = ov < 0;
    int a = du ? -1 : walk[ou], b = dv ? -1 : walk[ov];
    if (!du && !dv && a == b) {
        bool ax = tu >> a & 1, ay = tv >> a & 1;
        if (((ax && ay) || (ax && count(a, x) > 1) || (ay && count(a, y) > 1)) && alternate(ou, x, ov, y)) return 0;
    } else {
        if (!du && (tu >> a & 1) && count(a, y) > 1) return 0;
        if (!dv && (tv >> b & 1) && count(b, x) > 1) return 0;
    }
    if (!du) tu |= bit(a);
    if (!dv) tv |= bit(b);
    int L[MR], nl = 0;                             // regions that can be entered twice
    for (int r : regions[l]) if (several[r]) L[nl++] = r;
    if (du && !several[f]) L[nl++] = f;
    if (dv && !several[g] && !(du && f == g)) L[nl++] = g;
    auto forest = [&](Set su, Set sv) {
        int both = 0;
        bool one = su & sv;
        for (int i = 0; i < nl; i++) {
            int r = L[i], eu = size(su & rset[r]) + (du && f == r), ev = size(sv & rset[r]) + (dv && g == r);
            if (eu > 1 || ev > 1) return false;
            if (one) { if (size((su | sv) & rset[r]) + (du && f == r) + (dv && g == r) > 1) return false; }
            else both += eu && ev;
        }
        return one || both <= 1;
    };
    if (forest(tu, tv)) return 1;
    Set common = 0;
    for (int r : regions[l]) if (!several[r] && r != f && r != g && (tu & tv & rset[r])) common |= rset[r];
    return common && forest(tu & ~common, tv & ~common) ? 2 : 0;
}
struct Found { vector<int> clause; string text; };           // a reduction: the clause "not all premises", the text for the record
struct End { int o, c, l, f, g, N; };              // an apex o at the corner c: layer, region, region in the other layer, all its neighbours in this layer
// tu, tv: a side of the other layer with the same apex that is used, too; -1: only the region there
static bool two_links(const End& u, int x, const End& v, int y, int tu, int tv, Found& r) {
    bool eu = tu >= 0, ev = tv >= 0;
    Set gu = bit(u.g), gv = bit(v.g);              // regions of the other layer in which u, v may lie
    int common[2] = {0, 0};
    auto use = [&](int l, int t) {
        if (t != 2) return t == 1;
        for (int f : regions[l]) if (!several[f] && f != (l == u.l ? u.f : u.g) && f != (l == v.l ? v.f : v.g) && (lmask[f] >> x & 1) && (lmask[f] >> y & 1) && val[U[f]]) return false;
        common[l] = 1;
        return true;
    };
    auto fits = [&](int l, int t) { return t == 1 || (t == 2 && common[l]); };
    if (u.l == v.l) {
        int l = 1 - u.l;
        if (!use(u.l, two_drawn(u.l, u.f, u.o, v.f, v.o, x, y)) || !use(l, two_drawn(l, u.g, tu, v.g, tv, x, y))) return false;
        auto good = [&](int a, int b) { return fits(l, two_drawn(l, a, tu, b, tv, x, y)); };
        if (!eu) for (int a : regions[l]) if (!(gu >> a & 1) && good(a, v.g)) gu |= bit(a);
        if (!ev) for (int b : regions[l]) if (!(gv >> b & 1)) { bool all = true; for (int a : regions[l]) if ((gu >> a & 1) && !good(a, b)) all = false; if (all) gv |= bit(b); }
    } else {
        if (!use(u.l, two_drawn(u.l, u.f, u.o, v.g, tv, x, y)) || !use(v.l, two_drawn(v.l, u.g, tu, v.f, v.o, x, y))) return false;
        if (!ev) for (int b : regions[u.l]) if (fits(u.l, two_drawn(u.l, u.f, u.o, b, -1, x, y))) gv |= bit(b);
        if (!eu) for (int a : regions[v.l]) if (fits(v.l, two_drawn(v.l, a, -1, v.f, v.o, x, y))) gu |= bit(a);
    }
    auto& c = r.clause;
    c = {-U[u.f], N[u.o][x], N[v.o][y]};
    if (v.f != u.f) c.push_back(-U[v.f]);
    if (u.l == v.l && u.f == v.f) c.push_back(E[u.o][v.o]);
    for (const End* w : {&u, &v}) if (S[w->o][w->c] != J[w->o][w->c]) c.push_back(-S[w->o][w->c]);
    if (eu) { c.push_back(-X[u.o][tu]); c.push_back(N[tu][x]); } else for (int g : regions[1 - u.l]) if (!(gu >> g & 1)) c.push_back(R[u.o][g]);
    if (ev) { c.push_back(-X[v.o][tv]); c.push_back(N[tv][y]); } else for (int g : regions[1 - v.l]) if (!(gv >> g & 1)) c.push_back(R[v.o][g]);
    for (int l = 0; l < 2; l++) if (common[l]) {
        Set not_ = 0;
        if (u.l == l) not_ |= bit(u.f); else if (eu) not_ |= bit(u.g);
        if (v.l == l) not_ |= bit(v.f); else if (ev) not_ |= bit(v.g);
        for (int f : regions[l]) if (!several[f] && !(not_ >> f & 1) && (lmask[f] >> x & 1) && (lmask[f] >> y & 1)) c.push_back(U[f]);
    }
    for (int p = 0; p < NC; p++) if (empty_[p]) c.push_back(K[p][1]);
    std::ostringstream o;
    for (const End* w : {&u, &v}) { int t = w == &u ? tu : tv; o << "A " << (w->l == 0 ? w->o : t) << " " << (w->l == 1 ? w->o : t) << " " << (1 << at[w->c]) << " "; }
    o << "L 0 " << x << " L 1 " << y;
    r.text = o.str();
    return true;
}
// both: use a side of the other layer, too, for an apex that has one; with_empty: use corners without counted neighbours
static bool link_pairs(std::mt19937& rng, vector<Found>& out, bool both, bool with_empty) {
    static int all[MC], twin[MC];                  // neighbours of the apex in its layer; a side of the other layer with the same apex
    int es[8];
    std::iota(es, es + 8, 0);
    std::shuffle(es, es + 8, rng);
    for (int o = 0; o < NC; o++) {
        all[o] = 0; twin[o] = -1;
        if (!side[o] || !val[U[region[o]]]) continue;
        for (int q = 0; q < 8; q++) if (val[N[o][q]]) all[o] |= 1 << q;
        for (int p = 0; p < NC; p++) if (X[o][p] && val[X[o][p]]) twin[o] = p;
    }
    memset(empty_, 0, sizeof empty_);
    set_empty();
    vector<int> none;
    if (with_empty) { for (int c = 0; c < NC; c++) if ((used >> region[c] & 1) && !counted(c)) none.push_back(c); if (none.empty()) return false; }
    for (int e : es) {
        vector<End> ends;
        for (int l = 0; l < 2; l++) for (int c : corners[e][l]) if (side[c] && val[U[region[c]]]) for (int s = 0; s < 2; s++) {
            if (s && val[E[pv[c]][c]]) break;
            int o = s ? c : pv[c];
            if (val[S[o][c]]) ends.push_back({o, c, l, region[c], where[o], all[o]});
        }
        for (size_t i = 0; i < ends.size(); i++) for (size_t j = 0; j < i; j++) {
            const End &u = ends[i], &v = ends[j];
            if (u.l == v.l && u.f == v.f && val[E[u.o][v.o]]) continue;
            int tu = both ? twin[u.o] : -1, tv = both ? twin[v.o] : -1;
            if (both && tu < 0 && tv < 0) continue;
            for (int x = 0; x < 8; x++) if (!(u.N >> x & 1)) for (int y = 0; y < 8; y++) if (y != x && !(v.N >> y & 1)) {
                bool found = false;
                vector<int> D;
                if (with_empty) { for (int c : none) if (at[c] == x || at[c] == y) D.push_back(c); if (D.empty()) continue; }
                for (int eu = 0; eu <= (tu >= 0) && !found; eu++) for (int ev = 0; ev <= (tv >= 0) && !found; ev++) {
                    if ((both && !eu && !ev) || (eu && (all[tu] >> x & 1)) || (ev && (all[tv] >> y & 1))) continue;
                    int a = eu ? tu : -1, b = ev ? tv : -1;
                    Found r;
                    if (with_empty) { for (int p : D) empty_[p] = true; set_empty(); }
                    found = two_links(u, x, v, y, a, b, r);
                    if (with_empty) {
                        if (found) for (int p : D) { empty_[p] = false; set_empty(); Found r2; if (two_links(u, x, v, y, a, b, r2)) r = r2; else empty_[p] = true, set_empty(); }
                        for (int p : D) empty_[p] = false;
                        set_empty();
                    }
                    if (found) out.push_back(r);
                }
                if (out.size() >= 200) return true;
            }
        }
    }
    return !out.empty();
}

// ============================================================================================ named vertices, new edges, the drawing test
static const int MV = 60;
// kind 0: an apex; own[l]: its sides in layer l (if it is named there). kind 1: another neighbour counted at a corner
struct Node { int kind, l, corner, slot, N, M, f[2]; vector<int> own[2]; };         // N: all its neighbours, M: those at which it is counted; f: its regions (-1: not known)
static vector<Node> node;
static int n, ad[MV], targets[MV], full[MV];       // ad: the neighbours of each vertex that the reduction uses; targets of possible links
static Set chord[MV], homes[MV];
static vector<Place> spots[MV][2];
static bool never[MV][MV];                         // two names that may be the same vertex: no chord
static vector<Link> links;
static Set relevant;                               // regions that the drawing test has to look at
static vector<Link> hidden;                        // pairs of targets on some other region
// Places: (walk, 10 i + 9) the side after corner i, (walk, 10 i + r) a neighbour at corner i, (region, -1) somewhere in this region (codes from MR on: in some other region)
static bool drawable(int l, const Place* pl, const vector<Edge>& chords) {
    static vector<Edge> edges;
    edges.clear();
    int T = n;
    bool act[MV] = {};
    auto edge = [&](int a, int b) { edges.push_back({std::min(a, b), std::max(a, b)}); };
    for (auto& e : chords) { act[e.first] = act[e.second] = true; edge(e.first, e.second); }
    int src[8];
    memset(src, -1, sizeof src);
    for (auto& k : links) src[k.second] = k.first;
    for (auto& w : walks) if (w.layer == l && (relevant >> w.region & 1)) for (int i = 0; i < w.m; i++) if (src[w.w[i]] >= 0 && !empty_[w.first + i]) act[src[w.w[i]]] = true;
    for (auto& v : hidden) act[src[v.first]] = act[src[v.second]] = true;
    for (int z = 0; z < n; z++) if (act[z] && pl[z].first < 0) return false;
    static vector<Place> hubs;
    hubs.clear();
    for (size_t r = 0; r < walks.size(); r++) {
        auto& w = walks[r];
        if (w.layer != l || !(relevant >> w.region & 1)) continue;
        int rim[120], k = 0, last[16];
        for (int j = 0; j < w.m; j++) last[j] = -1;
        static vector<Place> here;
        here.clear();
        for (int z = 0; z < n; z++) if (act[z] && pl[z].second >= 0 && pl[z].first == (int)r) { if (pl[z].second % 10 == 9) last[pl[z].second / 10] = z; else here.push_back({pl[z].second, z}); }
        std::sort(here.begin(), here.end());
        size_t p = 0;
        for (int t = 0; t < w.m; t++) {
            int u = empty_[w.first + t] ? -1 : src[w.w[t]];
            if (u >= 0) { edge(u, T); rim[k++] = T++; }
            for (; p < here.size() && here[p].first < 10 * t + 9; p++) {
                int z = here[p].second;
                if (z == u) return false;
                rim[k++] = z;
                if (u >= 0) { edge(u, z); edge(u, T); rim[k++] = T++; }
            }
            if (last[t] >= 0) rim[k++] = last[t];
        }
        if (!k) continue;
        int h = T++;                               // the wheel
        if (k <= 3) for (int j = 0; j < k; j++) edge(rim[j], h);
        else { int b = T; T += k; for (int j = 0; j < k; j++) { edge(h, b + j); edge(b + j, b + (j + 1) % k); edge(rim[j], b + j); } }
        hubs.push_back({h, w.region});
    }
    for (size_t i = 0; i < hidden.size(); i++) { int a = T++, b = T++, h = T++; edge(src[hidden[i].first], a); edge(src[hidden[i].second], b); edge(a, h); edge(b, h); hubs.push_back({h, MR + 24 + (int)i}); }
    if (T + MR + 48 > 900) return false;
    static int up[1000];
    std::iota(up, up + T + MR + 48, 0);
    auto find = [&](int a) { while (up[a] != a) a = up[a] = up[up[a]]; return a; };
    auto join = [&](int a, int b) { a = find(a); b = find(b); up[a] = b; return a != b; };
    for (auto& e : edges) join(e.first, e.second);
    for (auto& h : hubs) if (!join(h.first, T + h.second)) return false;
    for (int z = 0; z < n; z++) if (act[z] && pl[z].second < 0 && !join(z, T + pl[z].first)) return false;
    std::sort(edges.begin(), edges.end());
    edges.erase(std::unique(edges.begin(), edges.end()), edges.end());
    return is_planar(T, edges);
}

// ============================================================================================ bad colourings
// x = -1: type b; colour 0: not in D, 1 to 4: the colours of D. Else type a with the exceptional vertex x; colour 0: free, 1 to 5: the colours of C
struct Colouring { int x, col[MV]; };
struct Colourer {
    int col[MV], shown[8], wasted[8], near_[MV];
    Set adj[MV], todo, at_[8];
    bool forced[MV];
    std::mt19937* rng;
    long nodes;
    static const long LIMIT = 2000000;
    bool type_b(int top) {
        if (!todo || ++nodes > LIMIT) return true;
        int best = -1, bm = 0, bk = 0;
        for (Set t = todo; t; t &= t - 1) {
            int z = __builtin_ctzll(t), m = 31 & ~near_[z], d1 = 0;
            if (forced[z]) m &= 1;
            for (int s = ad[z]; s; s &= s - 1) { int q = __builtin_ctz(s); if (wasted[q]) d1 |= shown[q] | 1; }
            m &= ~d1;
            int k = __builtin_popcount(m & ((2 << std::min(top + 1, 4)) - 1));
            if (!k) return false;
            k = 100 * k - 10 * __builtin_popcount(ad[z]) - size(adj[z]);
            if (best < 0 || k < bk) bk = k, best = z, bm = m;
        }
        int z = best, order[5], no = 0;
        todo &= ~bit(z);
        bm &= (2 << std::min(top + 1, 4)) - 1;
        for (int c = 1; c < 5; c++) if (bm >> c & 1) order[no++] = c;
        if (bm & 1) order[no++] = 0;
        if (rng) std::shuffle(order, order + no, *rng);
        for (int i = 0; i < no; i++) {
            int c = order[i], touched = 0;
            for (int s = ad[z]; s; s &= s - 1) { int q = __builtin_ctz(s); if (c == 0 || (shown[q] >> c & 1)) wasted[q]++; else { shown[q] |= 1 << c; touched |= 1 << q; } }
            Set hit = 0;
            if (c) for (Set t = adj[z] & todo; t; t &= t - 1) { int w = __builtin_ctzll(t); if (!(near_[w] >> c & 1)) { near_[w] |= 1 << c; hit |= bit(w); } }
            col[z] = c;
            if (type_b(std::max(top, c))) return true;
            for (Set t = hit; t; t &= t - 1) near_[__builtin_ctzll(t)] &= ~(1 << c);
            for (int s = ad[z]; s; s &= s - 1) { int q = __builtin_ctz(s); if (touched >> q & 1) shown[q] &= ~(1 << c); else wasted[q]--; }
        }
        todo |= bit(z);
        return false;
    }
    bool type_a(int top) {
        if (!todo || ++nodes > LIMIT) return true;
        int best = -1, bk = 0;
        for (Set t = todo; t; t &= t - 1) {
            int z = __builtin_ctzll(t), k = __builtin_popcount(62 & ~near_[z]);
            if (!k) return false;
            k = 100 * k - size(adj[z] & todo);
            if (best < 0 || k < bk) bk = k, best = z;
        }
        int z = best, order[5], no = 0;
        todo &= ~bit(z);
        int bm = 62 & ~near_[z] & ((2 << std::min(top + 1, 5)) - 1);
        for (int c = 1; c < 6; c++) if (bm >> c & 1) order[no++] = c;
        if (rng) std::shuffle(order, order + no, *rng);
        for (int i = 0; i < no; i++) {
            int c = order[i];
            Set hit = 0;
            for (Set t = adj[z] & todo; t; t &= t - 1) { int w = __builtin_ctzll(t); if (!(near_[w] >> c & 1)) { near_[w] |= 1 << c; hit |= bit(w); } }
            col[z] = c;
            if (type_a(std::max(top, c))) return true;
            for (Set t = hit; t; t &= t - 1) near_[__builtin_ctzll(t)] &= ~(1 << c);
        }
        todo |= bit(z);
        return false;
    }
    bool run(int x, std::mt19937* r) {
        rng = r; nodes = 0;
        memset(col, 0, sizeof col); memset(near_, 0, sizeof near_);
        if (x < 0) {
            memset(shown, 0, sizeof shown); memset(wasted, 0, sizeof wasted); memset(forced, 0, sizeof forced);
            for (auto& k : links) forced[k.first] = true;
            todo = 0;
            for (int z = 0; z < n; z++) { adj[z] = chord[z]; if (ad[z]) todo |= bit(z); }
            return type_b(0);
        }
        for (auto& k : links) if (k.second != x && (ad[k.first] & ~(1 << x))) return false;
        for (int q = 0; q < 8; q++) { at_[q] = 0; for (int z = 0; z < n; z++) if (ad[z] >> q & 1) at_[q] |= bit(z); }
        todo = 0;
        for (int z = 0; z < n; z++) if (ad[z] & ~(1 << x)) todo |= bit(z);
        for (int z = 0; z < n; z++) { adj[z] = chord[z]; for (int q = 0; q < 8; q++) if (q != x && (ad[z] >> q & 1)) adj[z] |= at_[q]; }
        for (auto& k : links) if (k.second == x) { adj[k.first] |= at_[x]; for (Set t = at_[x]; t; t &= t - 1) adj[__builtin_ctzll(t)] |= bit(k.first); }
        for (int z = 0; z < n; z++) adj[z] = todo >> z & 1 ? adj[z] & todo & ~bit(z) : 0;
        int last[MV], nl = 0;                      // vertices with few neighbours can wait
        for (bool go = true; go;) { go = false; for (Set t = todo; t; t &= t - 1) { int z = __builtin_ctzll(t); if (size(adj[z] & todo) < 5) { todo &= ~bit(z); last[nl++] = z; go = true; } } }
        if (!type_a(0)) return false;
        for (int i = nl - 1; i >= 0; i--) {
            int z = last[i], m = 62, o[5], no = 0;
            for (Set t = adj[z]; t; t &= t - 1) m &= ~(1 << col[__builtin_ctzll(t)]);
            for (int c = 1; c < 6; c++) if (m >> c & 1) o[no++] = c;
            col[z] = o[rng ? (*rng)() % no : 0];
        }
        return true;
    }
};
static Colourer colourer;
static bool bad_colouring(std::mt19937* rng, Colouring* out) {       // is there a colouring of type a or b that keeps all new edges?
    static int hint = -1;
    int ord[9], k = 0;
    if (rng) { ord[k++] = -1; int s = (*rng)() % 8; for (int t = 0; t < 8; t++) ord[k++] = (t + s) % 8; }
    else { ord[k++] = hint; for (int t = -1; t < 8; t++) if (t != hint) ord[k++] = t; }
    for (int i = 0; i < 9; i++) if (colourer.run(ord[i], rng)) {
        if (!rng) hint = ord[i];
        if (out) { out->x = ord[i]; memcpy(out->col, colourer.col, sizeof out->col); if (colourer.nodes > Colourer::LIMIT) memset(out->col, 0, sizeof out->col); }
        return true;
    }
    return false;
}
static bool kills(const Move& c, const Colouring& b) {               // is the colouring excluded by this new edge or link?
    if (c[0] != 3) return b.col[c[1]] && b.col[c[1]] == b.col[c[2]];
    int u = c[1], x = c[2];
    if (b.x < 0) return b.col[u] > 0;
    if (x != b.x) return ad[u] & ~(1 << b.x);
    if (!b.col[u]) return false;
    for (int z = 0; z < n; z++) if (z != u && (ad[z] >> x & 1) && b.col[z] == b.col[u]) return true;
    return false;
}

// ============================================================================================ looking for a reduction
struct Reduction { vector<Move> chords; vector<Link> links; Place pl[2][MV]; int ad[MV]; };
static void empty_corners(int t) { for (int c = 0; c < NC; c++) empty_[c] = (t >> at[c] & 1) && (used >> region[c] & 1) && !counted(c); }        // at the vertices in t
// is the named vertex z counted at the corner c?
static bool is_at(int z, int c) { auto& v = node[z]; if (v.kind == 1) return v.corner == c; int l = lay[c]; return !v.own[l].empty() && v.f[l] == region[c] && val[S[v.own[l][0]][c]]; }
static void name_vertices(bool merge) {            // merge: an apex that has sides in both layers gets one name
    node.clear();
    for (int f = 0; f < NR; f++) if (used >> f & 1) {
        int l = rlay[f];
        vector<int> left;
        for (int o : rcorners[f]) if (side[o]) left.push_back(o);
        while (!left.empty()) {
            int o = left[0], w = -1, m = 0, k = 0;
            vector<int> rest, here;
            for (int t : left) (t == o || val[E[o][t]] ? here : rest).push_back(t);
            left = rest;
            if (l == 1 && merge) for (size_t i = 0; i < node.size() && w < 0; i++) if (node[i].l == 0) for (int t : here) for (int p : node[i].own[0]) if (X[t][p] && val[X[t][p]]) w = i;
            for (int q = 0; q < 8; q++) if (val[N[o][q]]) m |= 1 << q;
            for (int c : rcorners[f]) if (val[S[o][c]]) k |= 1 << at[c];
            if (w >= 0) { node[w].own[1] = here; node[w].N |= m; node[w].M |= k; continue; }
            Node z{0, l, -1, -1, m, k, {-1, -1}, {}};
            z.f[l] = f; z.f[1-l] = where[o]; z.own[l] = here;
            node.push_back(z);
        }
    }
    int apexes = node.size();
    for (int c = 0; c < NC; c++) if (used >> region[c] & 1) {
        int k = counted(c);
        for (int z = 0; z < apexes; z++) k -= is_at(z, c);
        for (int i = 0; i < k; i++) { Node z{1, lay[c], c, i, 1 << at[c], 1 << at[c], {-1, -1}, {}}; z.f[z.l] = region[c]; node.push_back(z); }
    }
    n = node.size();
    if (n > MV - 2) { fprintf(stderr, "too many vertices\n"); exit(1); }
    memset(never, 0, sizeof never);
    for (int z = 0; z < n; z++) {
        auto& v = node[z];
        full[z] = v.M; targets[z] = 0; homes[z] = 0;
        if (v.kind == 0) { targets[z] = 255 & ~v.N; for (int l = 0; l < 2; l++) if (v.own[l].empty()) targets[z] &= ~rmask[v.f[l]]; }
        for (int l = 0; l < 2; l++) {
            spots[z][l].clear();
            if (v.kind == 1) { if (l == v.l) spots[z][l].push_back({walk[v.corner], 10 * place[v.corner] + 1 + v.slot}), homes[z] |= bit(v.f[l]); }
            else if (!v.own[l].empty()) { homes[z] |= bit(v.f[l]); for (int o : v.own[l]) spots[z][l].push_back({walk[o], 10 * place[o] + 9}); }
        }
        for (int w = 0; w < z; w++) if (v.kind == 1 && node[w].kind == 1 && v.corner != node[w].corner && v.f[v.l] == node[w].f[v.l]) {
            int c = v.corner, d = node[w].corner;
            if (!C[c][d] || (val[C[c][d]] && val[B[c][d]] && val[B[d][c]])) never[z][w] = never[w][z] = true;
        }
    }
}
static bool touched(int l, int z, const vector<Move>& all) {
    for (auto& c : all) if (c[0] == l && (c[1] == z || c[2] == z)) return true;
    for (auto& k : links) if (k.first == z) return true;
    return false;
}
// Random search: add new edges that exclude the bad colourings found so far, until there are none; then drop what is not needed.
// Only vertices in the regions "pick" and at most "most" links are used
static bool search_edges(std::mt19937& rng, int most, int mode, Set pick, Reduction& r) {
    empty_corners(255);
    relevant = used;
    static Place pl[2][MV];
    bool in[MV];
    for (int z = 0; z < n; z++) { in[z] = homes[z] & pick; for (int l = 0; l < 2; l++) pl[l][z] = spots[z][l].empty() ? Place(node[z].f[l], -1) : spots[z][l][rng() % spots[z][l].size()]; }
    vector<Edge> ch[2];
    memset(chord, 0, sizeof chord);
    links.clear(); hidden.clear();
    for (int z = 0; z < n; z++) ad[z] = in[z] ? full[z] : 0;
    vector<Move> moves;
    for (int z = 0; z < n; z++) if (in[z]) {
        for (int w = z + 1; w < n; w++) if (in[w] && !never[z][w]) for (int l = 0; l < 2; l++) if (pl[l][z].first >= 0 && pl[l][w].first >= 0) moves.push_back({l, z, w});
        for (int x = 0; x < 8; x++) if (targets[z] >> x & 1) moves.push_back({3, z, x});
    }
    std::shuffle(moves.begin(), moves.end(), rng);
    vector<char> gone(moves.size(), 0), dead;
    vector<Colouring> pool;
    auto apply = [&](const Move& c) {
        if (c[0] == 3) {
            if ((int)links.size() >= most) return false;
            for (auto& k : links) if (k.second == c[2]) return false;
            links.push_back({c[1], c[2]});
            if (drawable(0, pl[0], ch[0]) && drawable(1, pl[1], ch[1])) return true;
            links.pop_back();
            return false;
        }
        ch[c[0]].push_back({c[1], c[2]});
        if (drawable(c[0], pl[c[0]], ch[c[0]])) { chord[c[1]] |= bit(c[2]); chord[c[2]] |= bit(c[1]); return true; }
        ch[c[0]].pop_back();
        return false;
    };
    for (;;) {
        vector<int> open;
        for (size_t i = 0; i < pool.size(); i++) if (!dead[i]) open.push_back(i);
        if (open.empty()) { Colouring b; if (!bad_colouring(&rng, &b)) break; pool.push_back(b); dead.push_back(0); open.push_back(pool.size() - 1); }
        const Colouring& b = pool[open[rng() % open.size()]];
        vector<std::pair<double, int>> c;
        for (size_t i = 0; i < moves.size(); i++) if (!gone[i] && kills(moves[i], b)) {
            int k = 0;
            for (int o : open) k += kills(moves[i], pool[o]);
            double w = k * (mode % 3 == 0 ? 1.0 : mode % 3 == 1 ? 0.3 : 0.0) / open.size() + (rng() % 1000) / 2000.0;
            if (moves[i][0] == 3) w -= 0.2;
            c.push_back({-w, i});
        }
        std::sort(c.begin(), c.end());
        bool ok = false;
        for (auto& p : c) {
            gone[p.second] = 1;
            if (apply(moves[p.second])) { for (size_t i = 0; i < pool.size(); i++) if (!dead[i] && kills(moves[p.second], pool[i])) dead[i] = 1; ok = true; break; }
        }
        if (!ok) return false;
    }
    // drop links, new edges, vertices and neighbours that are not needed
    vector<Move> all;
    for (int l = 0; l < 2; l++) for (auto& e : ch[l]) all.push_back({l, e.first, e.second});
    auto alive = [&]() { return bad_colouring(nullptr, nullptr); };
    auto quick = [&](const vector<Move>& v) {      // one of the colourings found before is left
        for (auto& b : pool) {
            bool k = false;
            for (auto& c : v) if (kills(c, b)) { k = true; break; }
            if (!k) for (auto& m : links) if (kills({3, m.first, m.second}, b)) { k = true; break; }
            if (!k) return true;
        }
        return false;
    };
    for (size_t i = 0; i < links.size();) { auto s = links; links.erase(links.begin() + i); if (quick(all) || alive()) { links = s; i++; } }
    std::shuffle(all.begin(), all.end(), rng);
    for (size_t i = 0; i < all.size();) {
        auto c = all[i];
        chord[c[1]] ^= bit(c[2]); chord[c[2]] ^= bit(c[1]);
        auto v = all;
        v.erase(v.begin() + i);
        if (quick(v) || alive()) { chord[c[1]] ^= bit(c[2]); chord[c[2]] ^= bit(c[1]); i++; } else all = v;
    }
    vector<int> order(n);
    std::iota(order.begin(), order.end(), 0);
    std::shuffle(order.begin(), order.end(), rng);
    for (int z : order) {
        bool needed = !ad[z];
        for (auto& k : links) if (k.first == z) needed = true;
        for (auto& c : all) if (c[1] == z || c[2] == z) needed = true;
        if (needed) continue;
        int s = ad[z];
        ad[z] = 0;
        if (alive()) ad[z] = s;
    }
    vector<Link> pairs;
    for (int z = 0; z < n; z++) for (int q = 0; q < 8; q++) if (ad[z] >> q & 1) pairs.push_back({z, q});
    std::shuffle(pairs.begin(), pairs.end(), rng);
    for (auto& a : pairs) { ad[a.first] ^= 1 << a.second; if (alive()) ad[a.first] ^= 1 << a.second; }
    r.chords = all; r.links = links;
    for (int l = 0; l < 2; l++) for (int z = 0; z < n; z++) r.pl[l][z] = touched(l, z, all) ? pl[l][z] : Place(-1, -1);
    memcpy(r.ad, ad, sizeof ad);
    return true;
}
// One link u -> x, and five vertices with neighbours in common with u that then need five different colours out of four
static void five_vertices(std::mt19937& rng, int want, int tries, int most, vector<Reduction>& out) {
    static const int PER = 8;                      // reductions for each link
    static const vector<Edge> no_edges;
    static Place pl[2][MV];
    vector<Link> L;
    for (int u = 0; u < n; u++) if (targets[u] && full[u] && node[u].kind == 0) for (int x = 0; x < 8; x++) if (targets[u] >> x & 1) L.push_back({u, x});
    std::shuffle(L.begin(), L.end(), rng);
    hidden.clear();
    relevant = used;
    empty_corners(255);
    for (auto& k : L) {
        int u = k.first;
        bool ok = false;
        for (int t = 0; t < 3 && !ok; t++) {
            for (int z = 0; z < n; z++) for (int l = 0; l < 2; l++) pl[l][z] = spots[z][l].empty() ? Place(node[z].f[l], -1) : spots[z][l][rng() % spots[z][l].size()];
            links = {k};
            ok = drawable(0, pl[0], no_edges) && drawable(1, pl[1], no_edges);
        }
        if (!ok) continue;
        static signed char known[2][MV][MV];
        memset(known, -1, sizeof known);
        auto can = [&](int l, int a, int b) -> bool {                // can a and b be joined in layer l, for some choice of their places?
            signed char& c = known[l][a][b];
            if (c >= 0) return c;
            Place ka = pl[l][a], kb = pl[l][b];
            vector<Edge> e{{std::min(a, b), std::max(a, b)}};
            vector<Place> A = a != u && !spots[a][l].empty() ? spots[a][l] : vector<Place>{ka}, B = b != u && !spots[b][l].empty() ? spots[b][l] : vector<Place>{kb};
            bool f = false;
            for (auto& x : A) for (auto& y : B) if (!f) { pl[l][a] = x; pl[l][b] = y; f = drawable(l, pl[l], e); }
            pl[l][a] = ka; pl[l][b] = kb;
            known[l][a][b] = known[l][b][a] = f;
            return f;
        };
        vector<int> W;
        int s[MV];                                 // neighbours in common with u
        for (int z = 0; z < n; z++) { s[z] = z == u ? 0 : full[z] & full[u]; if (s[z]) W.push_back(z); }
        std::shuffle(W.begin(), W.end(), rng);
        struct Five { int miss, r; std::array<int, 5> v; };          // miss: pairs without a common neighbour among those of u; they need a new edge
        static vector<Five> F;
        F.clear();
        std::array<int, 5> v;
        std::function<void(size_t, int, int)> choose = [&](size_t i, int d, int miss) {
            if (d == 5) { if (F.size() < 20000) F.push_back({miss, (int)(rng() & 0xffff), v}); return; }
            for (size_t j = i; j < W.size(); j++) {
                int z = W[j], m = miss;
                bool fine = true;
                for (int t = 0; t < d && fine; t++) if (!(s[z] & s[v[t]])) {
                    m++;
                    if (never[z][v[t]] || m > most) { fine = false; continue; }
                    bool l0 = pl[0][z].first >= 0 && pl[0][v[t]].first >= 0, l1 = pl[1][z].first >= 0 && pl[1][v[t]].first >= 0;
                    fine = (l0 && can(0, z, v[t])) || (l1 && can(1, z, v[t]));
                }
                if (!fine) continue;
                v[d] = z;
                choose(j + 1, d + 1, m);
            }
        };
        choose(0, 0, 0);
        std::sort(F.begin(), F.end(), [](const Five& a, const Five& b) { return a.miss != b.miss ? a.miss < b.miss : a.r < b.r; });
        int per = 0;
        for (size_t i = 0; i < F.size() && (int)i < tries && per < PER; i++) {
            auto& c = F[i];
            vector<Move> pairs;
            int a5[MV] = {}, joint = 0;
            for (int a = 0; a < 5; a++) for (int b = 0; b < a; b++) {
                int com = s[c.v[a]] & s[c.v[b]];
                if (!com) { pairs.push_back({0, std::min(c.v[a], c.v[b]), std::max(c.v[a], c.v[b])}); continue; }
                int e = com & joint ? com & joint : com;
                e &= -e; joint |= e; a5[c.v[a]] |= e; a5[c.v[b]] |= e;
            }
            for (int a : c.v) if (!a5[a]) { int e = s[a] & joint ? s[a] & joint : s[a]; e &= -e; joint |= e; a5[a] |= e; }       // each of the five shares a neighbour with u
            for (int t = 0; t < 2; t++) {
                std::shuffle(pairs.begin(), pairs.end(), rng);
                for (int a : c.v) for (int l = 0; l < 2; l++) if (!spots[a][l].empty()) pl[l][a] = spots[a][l][rng() % spots[a][l].size()];
                vector<Edge> ch[2];
                vector<Move> all;
                bool good = true;
                for (auto& e : pairs) {
                    int l0 = rng() & 1;
                    bool put = false;
                    for (int d = 0; d < 2 && !put; d++) {
                        int l = l0 ^ d;
                        if (pl[l][e[1]].first < 0 || pl[l][e[2]].first < 0 || !can(l, e[1], e[2])) continue;
                        ch[l].push_back({e[1], e[2]});
                        if (drawable(l, pl[l], ch[l])) put = true, all.push_back({l, e[1], e[2]}); else ch[l].pop_back();
                    }
                    if (!put) { good = false; break; }
                }
                if (!good) continue;
                Reduction r;
                memcpy(r.ad, a5, sizeof a5);
                r.ad[u] = joint;
                r.chords = all; r.links = links;
                for (int l = 0; l < 2; l++) for (int z = 0; z < n; z++) r.pl[l][z] = touched(l, z, all) ? pl[l][z] : Place(-1, -1);
                out.push_back(r);
                per++;
                break;
            }
        }
        if ((int)out.size() >= want) break;
    }
}

// ============================================================================================ from a reduction to its premises
struct Deep { int z; Set in; bool out; };          // a vertex with new edges in a layer where only its region is known; in: the regions allowed so far; out: also regions that do not matter
// can the new edges be drawn for all places that the premises so far allow? relevant regions: M; common = false: some other region may touch the targets of two links
static bool always_drawable(int l, Set M, const vector<Deep>& D, const Place* base, const vector<Edge>& ch, const vector<Link>& lk, bool common) {
    links = lk; relevant = M;
    hidden.clear();
    if (!common) for (size_t i = 0; i < lk.size(); i++) for (size_t j = 0; j < i; j++) for (int t = 0; t < 2; t++) hidden.push_back({lk[i].second, lk[j].second});
    static Place pl[MV];
    for (int z = 0; z < n; z++) pl[z] = base[z];
    std::function<bool(size_t, int)> rec = [&](size_t i, int others) {
        if (i == D.size()) return drawable(l, pl, ch);
        for (int f : regions[l]) if (D[i].in >> f & 1) { pl[D[i].z] = {f, -1}; if (!rec(i + 1, others)) return false; }
        if (D[i].out) for (int k = 0; k <= others && k < 20; k++) { pl[D[i].z] = {MR + k, -1}; if (!rec(i + 1, std::max(others, k + 1))) return false; }
        return true;
    };
    bool r = rec(0, 0);
    hidden.clear();
    return r;
}
// a corner of q in layer l at which z is counted, or -1
static int counted_at(int z, int l, int q) {
    auto& v = node[z];
    if (v.kind == 1) return lay[v.corner] == l && at[v.corner] == q ? v.corner : -1;
    if (v.own[l].empty()) return -1;
    int c = -1;
    for (int p : corners[q][l]) if (region[p] == v.f[l] && val[S[v.own[l][0]][p]] && (c < 0 || (V[c] && val[V[c]]))) c = p;
    return c;
}
static vector<Edge> in_layer(const vector<Move>& chords, int l) { vector<Edge> r; for (auto& c : chords) if (c[0] == l) r.push_back({c[1], c[2]}); return r; }
// Find premises that hold in the present placement and suffice for the reduction r. A vertex is described in one of two ways: as the apex of a side, or, if it is used at
// one corner only, as "some neighbour counted there". As soon as that fails for want of neighbours, bad is set to this corner; special[c]: use further neighbours at c.
// all: also apexes may be described as "some neighbour" (moved: this has changed a place)
static bool premises(const Reduction& r, const Place (*P0)[MV], const vector<char>& special, bool all, bool& moved, int& bad, Found& out) {
    bad = -1;
    vector<char> source(n, 0), use(n, 0);
    int target = 0;
    for (auto& k : r.links) source[k.first] = use[k.first] = 1, target |= 1 << k.second;
    for (auto& c : r.chords) use[c[1]] = use[c[2]] = 1;
    for (int z = 0; z < n; z++) if (r.ad[z]) use[z] = 1;
    static Place pl[2][MV];
    memcpy(pl, P0, sizeof pl);
    std::set<int> yes, not_;                       // unknowns that have to be true, or false
    auto need = [&](int v) { yes.insert(v); };
    auto avoid = [&](int v) { if (v) not_.insert(v); };
    static int sees[MV][8], own[2][MV];            // the corner at which z is counted as a neighbour of q; the side that stands for z
    memset(sees, -1, sizeof sees); memset(own, -1, sizeof own);
    vector<int> some(n, -1);                       // the corner, if z is described as "some neighbour"
    vector<std::array<char, 2>> in(n, {0, 0});     // layers in which z has to be known
    for (int z = 0; z < n; z++) if (use[z]) {
        for (int l = 0; l < 2; l++) if (pl[l][z].first >= 0 && pl[l][z].second >= 0) in[z][l] = 1;
        int first = in[z][0] ? 0 : in[z][1] ? 1 : -1;
        for (int l = 0; l < 2 && first < 0; l++) { bool every = true; for (int q = 0; q < 8; q++) if (r.ad[z] >> q & 1) every &= counted_at(z, l, q) >= 0; if (every) first = l; }
        if (first < 0) first = 0;
        for (int q = 0; q < 8; q++) if (r.ad[z] >> q & 1) {
            int l = first, c = counted_at(z, l, q);
            if (c < 0) l = 1 - first, c = counted_at(z, l, q);
            if (c < 0) return false;
            sees[z][q] = c; in[z][l] = 1;
        }
        if (!in[z][0] && !in[z][1]) in[z][node[z].l] = 1;
        for (int l = 0; l < 2; l++) if (pl[l][z].first >= 0 && pl[l][z].second < 0) in[z][1-l] = 1;
    }
    for (int z = 0; z < n; z++) if (use[z]) {
        auto& v = node[z];
        if (!source[z] && __builtin_popcount(r.ad[z]) == 1 && !(in[z][0] && in[z][1])) {
            int c = sees[z][__builtin_ctz(r.ad[z])], l = lay[c];
            Place p = pl[l][z];
            bool ok = pl[1-l][z].first < 0, before = p.second == 10 * place[pv[c]] + 9;
            if (ok && p.first >= 0) ok = p.first == walk[c] && ((side[c] && before) || (p.second > 10 * place[c] && p.second <= 10 * place[c] + 9));
            if (ok && v.kind == 0 && p.first >= 0) { if (!all) ok = false; else if (!special[c]) { pl[l][z].second = 10 * place[c] + (before ? 0 : 8); moved = true; } }
            if (ok && (v.kind == 1 || !special[c])) some[z] = c;
        }
        if (some[z] < 0 && v.kind == 1) return false;
    }
    // new edges between "some neighbours" at two corners of one region: they must be different
    vector<int> apart(n, -1);                      // z is chosen so that it is not counted at this corner
    for (auto& c : r.chords) {
        int a = c[1], b = c[2];
        if (some[a] < 0 || some[b] < 0 || some[a] == some[b] || region[some[a]] != region[some[b]]) continue;
        bool done = false;
        for (int z : {a, b}) if (!done && node[z].kind != 1) { int l = lay[some[z]]; pl[l][z] = P0[l][z]; some[z] = -1; done = true; }
        if (done) continue;
        int c1 = some[a], c2 = some[b];
        if (!C[c1][c2]) return false;
        for (int z : {a, b}) if (!special[some[z]]) return bad = some[z], false;
        if (!val[C[c1][c2]]) { avoid(C[c1][c2]); continue; }
        for (int i = 0; i < 2 && !done; i++) {
            int z = i ? b : a, c = some[z], d = i ? c1 : c2;
            if (val[B[c][d]] || (apart[z] >= 0 && apart[z] != d)) continue;
            bool alone = true;
            for (int w = 0; w < n; w++) if (w != z && use[w] && (some[w] == c || (node[w].kind == 1 && node[w].corner == c))) alone = false;
            if (alone) apart[z] = d, avoid(B[c][d]), done = true;
        }
        if (!done) return false;
    }
    // the sides that stand for the others
    for (int z = 0; z < n; z++) if (use[z] && some[z] < 0) {
        auto& v = node[z];
        for (int l = 0; l < 2; l++) if (in[z][l]) {
            if (v.own[l].empty()) return false;
            Place p = pl[l][z];
            if (p.first >= 0 && p.second >= 0) { own[l][z] = walks[p.first].first + (p.second - 9) / 10; continue; }
            int best = 99;
            for (int o : v.own[l]) {
                int k = 0;
                for (int q = 0; q < 8; q++) { int c = sees[z][q]; if (c >= 0 && lay[c] == l && c != o && c != nx[o]) k += 2; }
                bool twin = false;
                for (int t : v.own[1-l]) twin |= X[o][t] && val[X[o][t]];
                if (in[z][1-l] && !twin) k++;
                if (k < best) best = k, own[l][z] = o;
            }
        }
        if (!in[z][0] || !in[z][1]) continue;
        int a = own[0][z], b = own[1][z], bo = -1, bp = -1, best = 99;
        for (int o : v.own[0]) for (int t : v.own[1]) if (X[o][t] && val[X[o][t]]) { int k = (o != a) + (t != b); if (k < best) best = k, bo = o, bp = t; }
        if (bo < 0) return false;
        need(X[bo][bp]);
        if (bo != a) need(E[bo][a]);
        if (bp != b) need(E[bp][b]);
    }
    // different vertices; at[c]: the names that need different neighbours at the corner c
    vector<std::set<int>> names(NC);
    for (int z = 0; z < n; z++) if (use[z] && some[z] >= 0) names[some[z]].insert(z);
    auto only_further = [&](int c) { return special[c] && (further || side[c]); };
    for (int a = 0; a < n; a++) for (int b = 0; b < a; b++) if (use[a] && use[b]) {
        bool matters = r.ad[a] & r.ad[b];
        for (auto& c : r.chords) matters |= (c[1] == a && c[2] == b) || (c[1] == b && c[2] == a);
        if (!matters) continue;
        if (some[a] < 0 && some[b] < 0) {
            int l = in[a][0] && in[b][0] ? 0 : in[a][1] && in[b][1] ? 1 : -1;
            if (l >= 0 && region[own[l][a]] == region[own[l][b]]) avoid(E[own[l][a]][own[l][b]]);
        } else if (some[a] >= 0 && some[b] >= 0) {
            int c = some[a], d = some[b];
            if (c != d && !only_further(c) && !only_further(d) && region[c] == region[d] && side[c] && side[d]) avoid(E[c][d]);
        } else {
            int g = some[a] >= 0 ? a : b, w = a + b - g, c = some[g], l = lay[c];
            if (only_further(c) || !in[w][l] || region[own[l][w]] != region[c]) continue;
            if (is_at(w, c)) names[c].insert(w); else avoid(S[own[l][w]][c]);
        }
    }
    Set M = 0;                                     // regions that matter: known to be used
    for (int c = 0; c < NC; c++) if (!names[c].empty()) {
        int k = 0;
        for (int z : names[c]) k += some[z] == c;
        M |= bit(region[c]);
        if (only_further(c)) { if (k > (side[c] ? 3 : 5) || !val[P[c][k]]) return false; need(P[c][k]); continue; }
        k = names[c].size();
        if (k > 5 || !val[K[c][k]]) return bad = c, false;
        need(K[c][k]);
    }
    for (int z = 0; z < n; z++) if (use[z] && some[z] < 0) {
        for (int l = 0; l < 2; l++) if (in[z][l]) M |= bit(node[z].f[l]);
        for (int q = 0; q < 8; q++) if (sees[z][q] >= 0) { int c = sees[z][q], o = own[lay[c]][z]; if ((c != o && c != nx[o]) || S[o][c] != J[o][c]) need(S[o][c]); }
    }
    for (auto& k : r.links) for (int l = 0; l < 2; l++) if (pl[l][k.first].second >= 0) avoid(N[own[l][k.first]][k.second]);
    if (r.links.size() > 1) for (int f = 0; f < NR; f++) if (several[f] && (rmask[f] & target)) M |= bit(f);      // such a region is always used, and two of its walks may be reached
    // in which regions may the vertices lie of which only the region is known? which corners have to be without neighbours?
    vector<int> none;
    empty_corners(target);
    for (int c = 0; c < NC; c++) if (empty_[c]) none.push_back(c);
    for (int l = 0; l < 2; l++) {
        auto ch = in_layer(r.chords, l);
        vector<Deep> D;
        for (int z = 0; z < n; z++) if (use[z] && some[z] < 0 && pl[l][z].first >= 0 && pl[l][z].second < 0) { int g = pl[l][z].first; if (rmask[g] & target) M |= bit(g); D.push_back({z, 0, false}); }
        auto setup = [&]() { for (auto& d : D) { int g = pl[l][d.z].first; d.out = !(M >> g & 1); d.in = d.out ? 0 : bit(g); } };
        bool common = r.links.size() < 2;
        auto fine = [&]() { return always_drawable(l, M, D, pl[l], ch, r.links, common); };
        setup();
        bool ok = fine();
        if (!ok && !common) { common = true; for (int f : regions[l]) if ((used >> f & 1) && !(M >> f & 1) && __builtin_popcount(rmask[f] & target) > 1) M |= bit(f); setup(); ok = fine(); }
        for (size_t i = 0; !ok && i < D.size(); i++) if (D[i].out) { M |= bit(pl[l][D[i].z].first); setup(); ok = fine(); }
        if (!ok) return false;
        for (int c : none) if (lay[c] == l) { empty_[c] = false; if ((M >> region[c] & 1) && !fine()) empty_[c] = true; }
        if (common && r.links.size() > 1) for (int f : regions[l]) if (!(M >> f & 1) && __builtin_popcount(rmask[f] & target) > 1) avoid(U[f]);
        for (auto& d : D) {
            for (int f : regions[l]) if ((M >> f & 1) && !(d.in >> f & 1)) { d.in |= bit(f); if (!fine()) d.in ^= bit(f); }
            if (!d.out) { d.out = true; if (!fine()) d.out = false; }
        }
        for (auto& d : D) for (int g : regions[l]) if (!(M >> g & 1 ? d.in >> g & 1 : d.out && !(rmask[g] & target))) avoid(R[own[1-l][d.z]][g]);
    }
    for (int c : none) if (empty_[c]) { avoid(K[c][1]); empty_[c] = false; }
    for (int f = 0; f < NR; f++) if (M >> f & 1) need(U[f]);
    out.clause.clear();
    for (int x : yes) { if (!val[x]) return false; out.clause.push_back(-x); }
    for (int x : not_) { if (val[x]) return false; if (x != no) out.clause.push_back(x); }
    // the record
    std::ostringstream o;
    vector<int> number(n, -1);
    int k = 0;
    for (int z = 0; z < n; z++) if (use[z]) {
        number[z] = k++;
        if (some[z] >= 0) { int c = some[z]; Place p = pl[lay[c]][z]; o << (only_further(c) ? "M " : "G ") << c << " " << (p.first < 0 ? -1 : p.second - 10 * place[c]) << " " << r.ad[z] << " "; }
        else o << "A " << (in[z][0] ? own[0][z] : -1) << " " << (in[z][1] ? own[1][z] : -1) << " " << r.ad[z] << " ";
    }
    for (auto& q : r.links) o << "L " << number[q.first] << " " << q.second << " ";
    for (auto& c : r.chords) o << "C " << c[0] << " " << number[c[1]] << " " << number[c[2]] << " ";
    out.text = o.str();
    out.text.pop_back();
    return true;
}
static bool explain(const Reduction& r, Found& out) {
    static Place pl[2][MV];
    memcpy(pl, r.pl, sizeof pl);
    int target = 0;
    for (auto& k : r.links) {
        int u = k.first;
        auto& v = node[u];
        target |= 1 << k.second;
        for (int l = 0; l < 2; l++) if (pl[l][u].first < 0) { if (v.own[l].empty()) pl[l][u] = {v.f[l], -1}; else pl[l][u] = {walk[v.own[l][0]], 10 * place[v.own[l][0]] + 9}; }
    }
    empty_corners(target);
    // an apex known in both layers: is one of them enough?
    for (int z = 0; z < n; z++) {
        auto& v = node[z];
        if (v.kind || v.own[0].empty() || v.own[1].empty() || pl[0][z].first < 0 || pl[1][z].first < 0) continue;
        for (int l = 0; l < 2; l++) {
            bool every = true;
            for (int q = 0; q < 8; q++) if (r.ad[z] >> q & 1) every &= counted_at(z, l, q) >= 0;
            if (!every || pl[1-l][z].second < 0) continue;
            Place keep = pl[1-l][z];
            pl[1-l][z] = {v.f[1-l], -1};
            links = r.links; relevant = used; hidden.clear();
            if (drawable(1 - l, pl[1-l], in_layer(r.chords, 1 - l))) break;
            pl[1-l][z] = keep;
        }
    }
    for (bool all : {true, false}) {
        bool moved = false;
        vector<char> special(NC, 0);
        for (int t = 0; t < 12; t++) {
            int bad;
            if (premises(r, pl, special, all, moved, bad, out)) return true;
            if (bad < 0 || special[bad]) break;
            special[bad] = 1;
        }
        if (!moved) return false;
    }
    return false;
}

// ============================================================================================ main loop
// clauses that the present placement violates; none: no reduction found
static bool look(std::mt19937& rng, vector<Found>& out) {
    out.clear();
    auto keep = [&](const vector<Reduction>& found) { for (auto& r : found) { Found f; if (explain(r, f)) out.push_back(f); } };
    auto fives = [&](int from, int to) { for (int t = from; t < to && out.empty(); t++) { vector<Reduction> found; five_vertices(rng, 40 << t, 200 << 2 * t, 6, found); keep(found); } return !out.empty(); };
    if (link_pairs(rng, out, false, false) || link_pairs(rng, out, false, true)) return true;
    name_vertices(false);
    if (fives(0, 2)) return true;
    if (link_pairs(rng, out, true, false) || link_pairs(rng, out, true, true)) return true;
    name_vertices(true);
    if (fives(0, 6)) return true;
    vector<int> F;
    for (int f = 0; f < NR; f++) if (used >> f & 1) F.push_back(f);
    for (int size = 2; size <= (int)F.size() && out.empty(); size++) {                 // one link, vertices in "size" regions only
        static const int tries[] = {0, 10, 15, 20, 40, 60};
        std::function<void(size_t, Set, int)> go = [&](size_t i, Set m, int k) {
            if (k < size) { for (size_t j = i; j < F.size(); j++) go(j + 1, m | bit(F[j]), k + 1); return; }
            int good = 0;
            for (int s = 0; s < tries[std::min(size, 5)] && good < 6; s++) { Reduction r; if (!search_edges(rng, 1, s, m, r)) continue; good++; keep({r}); }
        };
        go(0, 0, 0);
    }
    for (int k = 2; k <= 4 && out.empty(); k++) for (int s = 0; s < (k == 2 ? 1000 : k == 3 ? 3000 : 10000) && out.size() < 6; s++) { Reduction r; if (search_edges(rng, k, s, used, r)) keep({r}); }
    return !out.empty();
}
static std::unordered_map<int, string> name;       // of the unknowns, for the records: capital letter if it holds
static void give_names() {
    name.clear();
    auto put = [&](int v, char k, int a, int b) {
        if (!v || v == no || name.count(v)) return;
        string s = " " + std::to_string(a) + (b >= 0 ? " " + std::to_string(b) : "") + " ";
        name[v] = k + s; name[-v] = (char)tolower(k) + s;
    };
    for (int f = 0; f < NR; f++) put(U[f], 'U', f, -1);
    for (int o = 0; o < NC; o++) {
        for (int p = 0; p < NC; p++) { put(S[o][p], 'S', o, p); if (o < p) put(E[o][p], 'E', o, p); if (lay[o] == 0) put(X[o][p], 'X', o, p); if (o < p) put(C[o][p], 'C', o, p); put(B[o][p], 'B', o, p); }
        for (int f = 0; f < NR; f++) put(R[o][f], 'R', o, f);
        for (int q = 0; q < 8; q++) put(N[o][q], 'N', o, q);
        for (int k = 1; k < 6; k++) put(K[o][k], 'K', o, k), put(P[o][k], 'P', o, k);
    }
}
int main(int argc, char** argv) {
    string file, line;
    double limit = 600;
    int seed = 1, id;
    for (int i = 1; i < argc; i++) {
        string a = argv[i];
        if (a == "-f") further = true;
        else if (a == "-t" && i + 1 < argc) limit = atof(argv[++i]);
        else if (a == "-s" && i + 1 < argc) seed = atoi(argv[++i]);
        else file = a;
    }
    std::ifstream f(file);
    vector<string> drawings;
    while (std::getline(f, line)) drawings.push_back(line);
    if (drawings.empty()) { fprintf(stderr, "usage: search_k8 drawings.txt [-t seconds] [-s seed] [-f] < numbers > records\n"); return 1; }
    std::ios::sync_with_stdio(false);
    while (std::cin >> id) {
        if (id < 0 || id >= (int)drawings.size()) { fprintf(stderr, "no drawing %d\n", id); return 1; }
        std::istringstream in(drawings[id]);
        vector<int> a;
        for (int x; in >> x;) a.push_back(x);
        load(a);
        double end = now() + limit;
        std::mt19937 rng(seed);
        sat = new CaDiCaL::Solver;
        sat->configure("sat"); sat->set("lucky", 0); sat->set("quiet", 1);
        build();
        give_names();
        std::cout << "D " << id << "\n";
        const char* status = nullptr;
        while (!status) {
            if (now() > end) { status = "OPEN"; break; }
            if (!solve()) { status = "PROVED"; break; }
            vector<Found> out;
            if (!look(rng, out)) { status = "RESISTS"; break; }
            std::stable_sort(out.begin(), out.end(), [](const Found& a, const Found& b) { return a.clause.size() != b.clause.size() ? a.clause.size() < b.clause.size() : a.clause < b.clause; });
            for (size_t i = 0; i < out.size(); i++) if (!i || out[i].clause != out[i-1].clause) {
                for (int x : out[i].clause) std::cout << name.at(-x);
                std::cout << "| " << out[i].text << "\n";
                cl(out[i].clause);
            }
        }
        std::cout << status << std::endl;
        delete sat;
    }
}
