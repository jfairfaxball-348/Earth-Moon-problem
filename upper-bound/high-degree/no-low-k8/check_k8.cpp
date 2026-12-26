// Independent check of the reductions found by search_k8.cpp (theorem of README.md).
//
//     check_k8 drawings.txt < records          (records: output of the search)
//
// For each drawing of the K8 the input holds a line "D number", one line "premises | new edges" for every
// reduction, and a last line with the outcome. For each drawing this program
//   1. writes the facts F1 to F14 of README.md about the outside neighbours of the K8 as clauses (and F15 and F16, but
//      only if the reductions speak of "further neighbours"),
//   2. checks every reduction: whenever its premises hold, both layers stay planar with the new edges, and no
//      11-colouring of what is left can fail to extend to the K8. So its premises never hold together: one more clause,
//   3. lets CaDiCaL refute all clauses together, and checks each step of its proof.
// It shares no code with the search except the planarity test. Every fact and every rule is explained in README.md.
//
// Options: -n k     only the first k drawings       -q       no line per drawing
//          -c dir   also write the clauses of each drawing to dir (DIMACS), for other solvers
//          -t file  control: the file has drawings and the true values of the unknowns in real graphs (two lines each);
//                   the facts must accept all of them
//
// Build: g++ -O2 -std=c++17 check_k8.cpp -o check_k8 -lcadical      (Debian, Ubuntu: package libcadical-dev, version 1.7.4 or later)
#ifndef PLANAR
#define PLANAR "../../../tools/native/earth_moon_planar.cpp"
#endif
#include PLANAR
#include <cadical.hpp>
#include <array>
#include <chrono>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <functional>
#include <iostream>
#include <map>
#include <numeric>
#include <sstream>
#include <string>
using std::string;
using std::vector;

static string where;                               // what is being checked, for error messages
[[noreturn]] static void fail(const string& why) {
    std::cout << "FAILED: " << where << ": " << why << std::endl;
    std::_Exit(1);
}
static double seconds() {
    using namespace std::chrono;
    return duration<double>(steady_clock::now().time_since_epoch()).count();
}

// ============================================================================================ refuting
// CaDiCaL looks for the refutation. It is not trusted: it reports each new clause together with the clauses from which this follows,
// and every step is checked here.
class Refuter {
    CaDiCaL::Solver solver;
    FILE* channel;
    vector<vector<int>> given_, clause;            // clauses as they were given; clauses by their number
    size_t next = 0;
    vector<int> line;                              // the line that is being read
    int number = 0, sign = 1;
    bool digits = false, deletion = false, refuted = false;
    vector<long> falsified;                        // by literal: the step in which it is false
    int variables = 0;

    long& mark(int x) { return falsified[x > 0 ? 2 * x : -2 * x + 1]; }
    // CaDiCaL numbers all clauses in the order in which they appear; the numbers it does not report belong to given clauses
    void reach(size_t id) {
        while (clause.size() <= id) {
            if (next == given_.size()) fail("proof uses an unknown clause");
            clause.push_back(given_[next++]);
        }
    }
    void step() {
        if (line.size() < 2 || line.back() || (line[0] < 1 && !deletion)) fail("proof cannot be read");
        size_t id = line[0], i = 1;
        if (deletion) {
            for (; line[i]; i++) { reach(line[i]); vector<int>().swap(clause[line[i]]); }
            return;
        }
        steps++;
        vector<int> c;
        for (; i < line.size() && line[i]; i++) { c.push_back(line[i]); mark(-line[i]) = 0; mark(line[i]) = steps; }
        bool conflict = false;
        for (i++; i + 1 < line.size() && !conflict; i++) {      // the clauses it follows from: each of them fixes one more literal
            if (line[i] < 1) fail("proof cannot be read");
            reach(line[i]);
            auto& h = clause[line[i]];
            if (h.empty()) fail("proof uses a deleted clause");
            int open = 0, count = 0;
            for (int x : h) if (mark(x) != steps) open = x, count++;
            if (count > 1) fail("wrong step in the proof");
            if (count) mark(-open) = steps; else conflict = true;
        }
        if (!conflict) fail("wrong step in the proof");
        if (id > clause.size()) reach(id - 1);
        if (id != clause.size()) fail("proof with wrong numbers");
        if (c.empty()) refuted = true;
        clause.push_back(c);
    }
    static ssize_t read(void* self, const char* text, size_t n) {
        Refuter& r = *(Refuter*)self;
        for (size_t i = 0; i < n; i++) {
            char k = text[i];
            if (k >= '0' && k <= '9') { r.number = 10 * r.number + (k - '0'); r.digits = true; continue; }
            if (r.digits) { r.line.push_back(r.sign * r.number); r.number = 0; r.sign = 1; r.digits = false; }
            if (k == '-') r.sign = -1;
            else if (k == 'd') r.deletion = true;
            else if (k == '\n') { if (!r.line.empty()) r.step(); r.line.clear(); r.deletion = false; }
            else if (k != ' ') fail("proof cannot be read");
        }
        return n;
    }

public:
    long steps = 0;
    Refuter() {
        cookie_io_functions_t io{nullptr, read, nullptr, nullptr};
        channel = fopencookie(this, "w", io);
        if (!channel || !solver.set("quiet", 1) || !solver.set("lrat", 1) || !solver.set("binary", 0) || !solver.trace_proof(channel, "proof")) fail("solver cannot report its proof");
        clause.push_back({});
        falsified.resize(2);
    }
    ~Refuter() { solver.close_proof_trace(); fclose(channel); }
    int variable() { falsified.resize(2 * ++variables + 2, 0); return variables; }
    void add(const vector<int>& c) {
        given_.push_back(c);
        for (int x : c) solver.add(x);
        solver.add(0);
    }
    int count() const { return variables; }
    long given() const { return given_.size(); }
    void write(std::ostream& o) const {
        o << "p cnf " << variables << " " << given_.size() << "\n";
        for (auto& c : given_) { for (int x : c) o << x << " "; o << "0\n"; }
    }
    bool satisfiable() { return solver.solve() == 10; }
    // true: the clauses contradict each other, and the proof has been checked
    bool refute() {
        if (solver.solve() != 20) return false;
        solver.flush_proof_trace();
        fflush(channel);
        return refuted;
    }
};

// ============================================================================================ drawing
// S0 and S1: two drawings that share no edge and together have all 28 edges of the K8 on 0..7.
// A region (face) has one boundary walk for each part of the drawing that it touches. The corners of all walks are
// numbered; "position p" is the edge from the corner p to the corner next[p], seen from its region.
// A walk with one corner is a vertex without edges in this layer; it has no positions.
// The walks have no direction: nothing below depends on it.
struct Drawing {
    int regions = 0, corners = 0;
    vector<int> layer, sides;                      // by region: its layer, its number of corners
    vector<vector<vector<int>>> walks;             // by region: the corners of each walk
    vector<int> at, region, next, prev, length;    // by corner: vertex, region, neighbours on the walk, length of the walk
    int in[8][8], position[8][8][2];               // by pair: the layer of the edge, its two positions
    bool lonely[2][8];                             // is the vertex without edges in this layer?
    vector<int> of(int q, int l) const {
        vector<int> r;
        for (int c = 0; c < corners; c++) if (at[c] == q && lay(c) == l) r.push_back(c);
        return r;
    }
    int lay(int c) const { return layer[region[c]]; }
    bool edge(int c) const { return length[c] > 1; }                        // is there a position c?
    bool triangle(int f) const { return walks[f].size() == 1 && sides[f] == 3; }
    vector<int> all(int f) const {
        vector<int> r;
        for (auto& w : walks[f]) r.insert(r.end(), w.begin(), w.end());
        return r;
    }
    vector<int> positions(int f) const {
        vector<int> r;
        for (auto& w : walks[f]) if (w.size() > 1) r.insert(r.end(), w.begin(), w.end());
        return r;
    }
    bool borders(int f, int q) const {
        for (auto& w : walks[f]) for (int c : w) if (at[c] == q) return true;
        return false;
    }
    explicit Drawing(std::istringstream s) {
        int n, k, m, q;
        for (auto& r : in) for (int& x : r) x = -1;
        for (auto& r : lonely) for (bool& x : r) x = false;
        if (!(s >> regions)) fail("no drawing");
        for (int f = 0; f < regions; f++) {
            if (!(s >> n >> k) || n < 0 || n > 1 || k < 1) fail("drawing cannot be read");
            layer.push_back(n); walks.emplace_back(); sides.push_back(0);
            while (k--) {
                if (!(s >> m) || m < 1) fail("drawing cannot be read");
                vector<int> w(m);
                for (int i = 0; i < m; i++) {
                    if (!(s >> q) || q < 0 || q > 7) fail("drawing cannot be read");
                    w[i] = corners + i;
                    at.push_back(q); region.push_back(f); length.push_back(m);
                    next.push_back(corners + (i + 1) % m); prev.push_back(corners + (i + m - 1) % m);
                }
                corners += m; sides[f] += m;
                walks[f].push_back(w);
                if (m == 1) lonely[layer[f]][q] = true;
            }
        }
        int sides_seen[8][8] = {}, edges[2] = {0, 0}, parts[2] = {0, 0}, count[2] = {0, 0};
        for (int c = 0; c < corners; c++) if (edge(c)) {
            int x = at[c], y = at[next[c]], i = sides_seen[x][y]++;
            if (x == y) fail("drawing with a loop");
            if (i > 1 || (i == 1 && in[x][y] != lay(c))) fail("an edge does not have two sides");
            if (x < y) sides_seen[y][x] = i + 1; else sides_seen[y][x] = i + 1;
            in[x][y] = in[y][x] = lay(c); position[x][y][i] = position[y][x][i] = c;
        }
        for (int x = 0; x < 8; x++) for (int y = 0; y < x; y++) {
            if (sides_seen[x][y] != 2) fail("an edge does not have two sides");
            edges[in[x][y]]++;
        }
        // Euler's formula: vertices - edges + faces = 1 + parts, so the walks belong to a drawing in the plane
        for (int l = 0; l < 2; l++) {
            int up[8]; std::iota(up, up + 8, 0);
            for (int t = 0; t < 8; t++) for (int x = 0; x < 8; x++) for (int y = 0; y < 8; y++) if (x != y && in[x][y] == l) up[x] = up[y] = std::min(up[x], up[y]);
            for (int x = 0; x < 8; x++) parts[l] += up[x] == x;
            for (int f = 0; f < regions; f++) count[l] += layer[f] == l;
            if (8 - edges[l] + count[l] != 1 + parts[l]) fail("not a drawing in the plane");
        }
    }
};

// ============================================================================================ facts
// The unknowns, for regions f, g, positions o, p and corners c (o and c of the same region unless said otherwise):
//   U f     the region contains a vertex outside the K8 (it is "used"). Then every position o of it has an apex:
//           the outside vertex that forms a face with this edge, on this side.
//   E o p   o and p, positions of one region, have the same apex        X o p   the same for o in layer 0, p in layer 1
//   J o c   the apex of o is joined to the corner c                     N o q   ... to the vertex q in this layer
//   R o g   the apex of o lies in the region g of the other layer       S o c   ... and is counted there
//   K c k   at least k outside neighbours are counted at the corner c
//   P c k   at least k of them are the apex of no position of the region ("further neighbours")
//   C c d   c and d, corners of one region at different vertices, have a common further neighbour
//   B c d   every further neighbour at c is counted at d, too
struct Facts {
    const Drawing& D;
    Refuter& s;
    int no;                                        // a variable that is false
    int loose;                                     // layer 0 is the loose one (otherwise layer 1)
    vector<int> U, V, A;                           // V c: the corner is virtual; A f: the region has just one outside vertex
    vector<vector<int>> B, E, J, K, M, N, P, R, S, X, T; // M: C in the list above; T o i: the apex of o, in layer 0, is in layer 1 an apex at the vertex at[o] (i = 0), at[next[o]] (i = 1)
    int cond_[8][8];
    vector<vector<int>> total;                     // by vertex of the K8: the number of its outside neighbours
    bool five;                                     // false only in the control: there the vertices of the K8 may have fewer neighbours
    bool further;                                  // with F15 and F16?

    typedef vector<int> C;
    void need(C c) { s.add(std::move(c)); }
    int fresh() { return s.variable(); }
    int any(const C& c) {                          // a variable for "one of these holds"
        int v = fresh();
        C all = c;
        all.push_back(-v);
        for (int x : c) need({v, -x});
        need(all);
        return v;
    }
    int both(int a, int b) {
        int v = fresh();
        need({-v, a}); need({-v, b}); need({v, -a, -b});
        return v;
    }
    int is_loose(int l) const { return l == 0 ? loose : -loose; }
    // numbers in unary: a[i] says "at least i + 1"; sums are cut off at the value cap
    C sum(const C& a, const C& b, int cap) {
        int A = a.size(), B = b.size(), n = std::min(A + B, cap);
        C r(n);
        for (int& x : r) x = fresh();
        for (int i = 0; i <= A; i++) for (int j = 0; j <= B; j++) {
            if (i + j > 0) {                       // a >= i and b >= j give sum >= i + j
                C c{r[std::min(i + j, n) - 1]};
                if (i) c.push_back(-a[i - 1]);
                if (j) c.push_back(-b[j - 1]);
                need(c);
            }
            if (i + j < n) {                       // a <= i and b <= j give sum <= i + j
                C c{-r[i + j]};
                if (i < A) c.push_back(a[i]);
                if (j < B) c.push_back(b[j]);
                need(c);
            }
        }
        return r;
    }
    // F13. The edge yz of the K8, which is also free to be drawn in the loose layer, has in the tight layer an unused
    // triangle yza on one side, and on the other an unused triangle too or an apex b that is the only neighbour at a corner of a
    int cond(int y, int z) {
        if (y > z) std::swap(y, z);
        int& v = cond_[y][z];
        if (v) return v;
        v = fresh();
        C ways{-v};
        for (int i = 0; i < 2; i++) {
            int o = D.position[y][z][i], p = D.position[y][z][1 - i], f = D.region[o], g = D.region[p];
            if (!D.triangle(f)) continue;
            int a = D.at[D.prev[o]], w = fresh();
            C other{-w, -U[g]};
            for (int c : D.all(g)) if (D.at[c] == a && D.edge(c) && c != p && D.prev[c] != p) other.push_back(both(E[p][c], E[p][D.prev[c]]));
            need({-w, -U[f]});
            need(other);
            ways.push_back(w);
        }
        need(ways);
        return v;
    }
    bool can_fill(int f) const {                   // can edges of the other layer cut the polygon into triangles?
        auto& w = D.walks[f][0];
        int m = w.size();
        vector<vector<char>> t(m, vector<char>(m, 0));
        for (int L = 1; L < m; L++) for (int i = 0; i + L < m; i++) {
            int j = i + L, x = D.at[w[i]], y = D.at[w[j]];
            if (L == 1) { t[i][j] = 1; continue; }
            if (L < m - 1 && (x == y || D.in[x][y] == D.layer[f])) continue;
            for (int k = i + 1; k < j; k++) if (t[i][k] && t[k][j]) t[i][j] = 1;
        }
        return t[0][m - 1];
    }
    bool may_be_virtual(int c) const {             // F12: the neighbours on the walk are different and not joined in this layer
        if (D.length[c] < 3) return false;
        int x = D.at[D.prev[c]], y = D.at[D.next[c]];
        return x != y && D.in[x][y] != D.lay(c);
    }

    Facts(const Drawing& d, Refuter& solver, bool f15, bool all = true) : D(d), s(solver), five(all), further(f15) {
        int n = D.corners, F = D.regions;
        auto table = [&](int columns) { return vector<vector<int>>(n, vector<int>(columns, 0)); };
        B = E = J = M = S = X = table(n); N = table(8); R = table(F); K = table(7); P = table(7); T = table(2);
        for (auto& r : cond_) for (int& x : r) x = 0;
        no = fresh(); need({-no});
        loose = fresh();
        for (int f = 0; f < F; f++) U.push_back(fresh()), A.push_back(fresh());
        V.assign(n, 0);
        for (int f = 0; f < F; f++) for (int o : D.positions(f)) {
            for (int c : D.all(f)) J[o][c] = fresh();
            for (int p : D.positions(f)) if (p <= o) E[o][p] = E[p][o] = fresh();
            for (int g = 0; g < F; g++) if (D.layer[g] != D.layer[f]) R[o][g] = fresh();
            for (int p = 0; p < n; p++) if (D.layer[f] == 0 && D.lay(p) == 1 && D.edge(p)) X[o][p] = X[p][o] = fresh();
        }
        for (int c = 0; c < n; c++) if (may_be_virtual(c))
            for (int e = 0; e < c; e++) if (D.region[e] == D.region[c] && D.at[e] == D.at[c] && may_be_virtual(e)) { V[c] = fresh(); break; }
        for (int f = 0; f < F; f++) regions(f);
        for (int l = 0; l < 2; l++) {              // F1: outside vertices lie somewhere in each layer
            C c;
            for (int f = 0; f < F; f++) if (D.layer[f] == l) c.push_back(U[f]);
            need(c);
        }
        for (int f = 0; f < F; f++) for (int o : D.positions(f)) apex(o);
        for (int f = 0; f < F; f++) { equal(f); planar(f); alone(f); }
        for (int c = 0; c < n; c++) if (V[c]) virtual_corner(c);
        for (int f = 0; f < F; f++) for (int o : D.positions(f)) counted(o);
        for (int c = 0; c < n; c++) number(c);
        if (further) for (int f = 0; f < F; f++) for (int c : D.all(f)) for (int d : D.all(f)) if (c < d && D.at[c] != D.at[d]) common(c, d);
        for (int q = 0; q < 8; q++) degree(q);
    }
    // F1. A region with several walks is used. An unused region is a triangle or, in the loose layer, a polygon that edges
    // of the other layer cut into triangles; then F13 holds for each of its diagonals that is not an edge of this layer
    void regions(int f) {
        if (D.triangle(f)) return;
        if (D.walks[f].size() > 1 || !can_fill(f)) { need({U[f]}); return; }
        int l = D.layer[f], m = D.sides[f];
        auto& w = D.walks[f][0];
        need({U[f], is_loose(l)});
        for (int i = 0; i < m; i++) for (int j = i + 2; j < m; j++) {
            int x = D.at[w[i]], y = D.at[w[j]];
            if ((i || j < m - 1) && x != y && D.in[x][y] != l) need({U[f], cond(x, y)});
        }
    }
    void apex(int o) {
        int f = D.region[o], F = D.regions;
        // F2: joined to both ends of its edge
        need({-U[f], J[o][o]}); need({-U[f], J[o][D.next[o]]});
        // F3: in one region of the other layer
        C c{-U[f]};
        for (int g = 0; g < F; g++) if (R[o][g]) {
            need({-R[o][g], U[g]}); need({-R[o][g], U[f]});
            for (int h = 0; h < g; h++) if (R[o][h]) need({-R[o][g], -R[o][h]});
            c.push_back(R[o][g]);
        }
        need(c);
        // F4: K9 is not biplanar. F5: joined to q by one edge only
        C eight;
        for (int q = 0; q < 8; q++) {
            C here;
            vector<int> of;
            for (int c : D.all(f)) if (D.at[c] == q) here.push_back(J[o][c]), of.push_back(c);
            for (size_t i = 0; i < of.size(); i++) for (size_t j = 0; j < i; j++) {
                C two{-here[i], -here[j]};
                for (int c : {of[i], of[j]}) if (V[c]) two.push_back(V[c]);
                need(two);
            }
            N[o][q] = any(here);
            eight.push_back(-N[o][q]);
        }
        need(eight);
        for (int c : D.all(f)) need({-J[o][c], U[f]});
    }
    // F6. Positions with the same apex
    void equal(int f) {
        auto O = D.positions(f);
        for (int o : O) {
            need({-U[f], E[o][o]});
            for (int p : O) {
                need({-E[o][p], U[f]});
                for (int r : O) if (o < r && p != o && p != r) need({-E[o][p], -E[p][r], E[o][r]});
                if (p == o) continue;
                for (int c : D.all(f)) need({-E[o][p], -J[o][c], J[p][c]});
                for (int g = 0; g < D.regions; g++) if (R[o][g]) need({-E[o][p], -R[o][g], R[p][g]});
                for (int x = 0; x < D.corners; x++) if (X[o][x]) {
                    need({-E[o][p], -X[o][x], X[p][x]});
                    if (o < p) need({-X[o][x], -X[p][x], E[o][p]});
                }
            }
            for (int x = 0; x < D.corners; x++) if (X[o][x]) need({-X[o][x], R[o][D.region[x]]});
        }
    }
    // F7. The edges from the apex v of the position i to the corners next[i] and j cut the region, and so do those to i and j.
    // So the apex of a position between next[i] and j is joined only to corners from next[i] to j, unless it is v;
    // and the apex of a position between j and i only to corners from j to i.
    // If the two positions at a corner have the same apex, no other vertex is joined to this corner
    void planar(int f) {
        for (int c : D.positions(f)) for (int o : D.positions(f)) if (o != c && o != D.prev[c]) need({-E[D.prev[c]][c], -J[o][c], E[o][c]});
        for (auto& w : D.walks[f]) for (int i : w) for (int j : w) {
            if (w.size() < 3 || j == i || j == D.next[i]) continue;
            for (int side = 0; side < 2; side++) {
                int from = side ? j : D.next[i], to = side ? i : j;
                vector<char> near(D.corners, 0);
                for (int c = from; ; c = D.next[c]) { near[c] = 1; if (c == to) break; }
                for (int p = from; p != to; p = D.next[p]) for (int c : w) if (!near[c]) need({-J[i][j], -J[p][c], E[i][p]});
            }
        }
    }
    // F8. Regions with one outside vertex only, F9. and the apexes of the other layer in such a region
    void alone(int f) {
        auto O = D.positions(f);
        if (O.empty()) fail("a layer without edges");
        need({-A[f], U[f]});
        for (int o : O) for (int p : O) if (o < p) need({-A[f], E[o][p]});
        bool several = D.walks[f].size() > 1;
        if (several) {
            need({-A[f], is_loose(D.layer[f])});
            for (int o : O) for (int c : D.all(f)) need({-A[f], J[o][c]});
        }
        for (auto& w : D.walks[f]) if (w.size() > 1) {      // all apexes of one walk are equal: then there is no other outside vertex
            C c{A[f], -U[f]};
            for (int p : w) if (p != w[0]) c.push_back(-E[w[0]][p]);
            need(c);
        }
        for (int o = 0; o < D.corners; o++) if (D.edge(o) && R[o][f]) {
            need({-A[f], -R[o][f], X[o][O[0]]});
            for (int p : D.positions(D.region[o])) if (p < o) need({-A[f], -R[o][f], -R[p][f], E[o][p]});
        }
    }
    // F12. A virtual corner c of the vertex q, only in the loose layer: no edge starts there, both sides have the same apex b,
    // and the edge bq is drawn at an earlier corner of the region, where b is the only neighbour
    void virtual_corner(int c) {
        need({-V[c], U[D.region[c]]});
        need({-V[c], is_loose(D.lay(c))});
        need({-V[c], E[D.prev[c]][c]});
        need({-V[c], cond(D.at[D.prev[c]], D.at[D.next[c]])});
        C ways{-V[c]};
        for (int e = 0; e < c; e++) if (D.region[e] == D.region[c] && D.at[e] == D.at[c] && may_be_virtual(e)) {
            int w = fresh();
            need({-w, E[c][e]}); need({-w, E[c][D.prev[e]]});
            need({-w, cond(D.at[D.prev[e]], D.at[D.next[e]])});
            if (V[e]) need({-w, -V[e]});
            ways.push_back(w);
        }
        need(ways);
    }
    // F10. Which neighbours are counted? Each outside neighbour of q is counted at one corner of q. If it is joined to q in both layers:
    // in the layer where q has edges, if q has no edges in one layer; else in layer 1 if it is an apex at q in both layers
    void counted(int o) {
        int f = D.region[o], l = D.layer[f];
        for (int i = 0; i < 2; i++) {
            int q = D.at[i ? D.next[o] : o];
            if (l || D.lonely[1][q]) { T[o][i] = no; continue; }
            C c;
            for (int p = 0; p < D.corners; p++) if (X[o][p] && (D.at[p] == q || D.at[D.next[p]] == q)) c.push_back(X[o][p]);
            T[o][i] = any(c);
        }
        for (int c : D.all(f)) {
            if (!D.edge(c)) { S[o][c] = fresh(); need({-S[o][c], J[o][c]}); continue; }
            if (l || D.lonely[1][D.at[c]]) { S[o][c] = J[o][c]; continue; }
            S[o][c] = 0;
        }
    }
    void counted_twice(int c) {                    // layer 0, q with edges in both layers: S o c = J o c, unless o is an apex at c and in layer 1 an apex at q
        int a = D.prev[c], b = c, x = T[a][1], y = T[b][0];
        for (int o : D.positions(D.region[c])) {
            int v = S[o][c] = fresh();
            need({-v, J[o][c]});
            need({-v, -E[o][a], -x}); need({-v, -E[o][b], -y});
            need({v, -J[o][c], both(E[o][a], x), both(E[o][b], y)});
        }
    }
    // F11. K and P: how many neighbours are counted at the corner c
    void number(int c) {
        int f = D.region[c];
        auto O = D.positions(f);
        if (!S[O[0]][c]) counted_twice(c);
        C count;
        for (size_t i = 0; i < O.size(); i++) {
            if (!D.edge(c)) for (int p : O) if (p != O[i]) need({-E[O[i]][p], -S[O[i]][c], S[p][c]});
            C same{S[O[i]][c]};                    // counted, and not equal to an earlier one
            int v = fresh();
            need({-v, S[O[i]][c]});
            C back{v, -S[O[i]][c]};
            for (size_t j = 0; j < i; j++) { need({-v, -E[O[i]][O[j]]}); back.push_back(E[O[i]][O[j]]); }
            need(back);
            count = count.empty() ? C{v} : sum(count, {v}, 6);
        }
        int most = D.edge(c) ? 3 : 5;              // the first and the last neighbour at c are apexes
        C others(most);
        for (int& x : others) x = fresh();
        for (int i = 1; i < most; i++) need({-others[i], others[i - 1]});
        need({-others[0], U[f]});
        need({-others[0], -A[f]});
        if (D.edge(c)) need({-others[0], -E[D.prev[c]][c]});
        count = sum(count, others, 6);
        if (count.size() > 5) need({-count[5]});
        for (int k = 1; k < 6; k++) {
            K[c][k] = k <= (int)count.size() ? count[k - 1] : no;
            P[c][k] = k <= most ? others[k - 1] : no;
        }
    }
    // F15. Common further neighbours of two corners c, d of one region
    void common(int c, int d) {
        int f = D.region[c], v = M[c][d] = M[d][c] = fresh();
        for (int i = 0; i < 2; i++) {
            int a = i ? d : c, b = i ? c : d, y = B[a][b] = fresh();
            need({-v, P[a][1]});
            need({y, P[a][1]});
            need({-y, -P[a][1], v});
            for (int k = 1; k < 6; k++) need({-y, -P[a][k], P[b][k]});
        }
        // F16. Not both ways if c and d have five neighbours each, all apexes between c and d are equal, so are those between d and c, every
        // other walk of the region is a single vertex, and no other region of this layer is used: then there is a reduction (README.md)
        auto& walks = D.walks[f];
        int home = -1;
        for (size_t i = 0; i < walks.size(); i++) if (std::count(walks[i].begin(), walks[i].end(), c)) home = i;
        if (!five || !std::count(walks[home].begin(), walks[home].end(), d)) return;
        for (size_t i = 0; i < walks.size(); i++) if ((int)i != home && walks[i].size() > 1) return;
        C no_both{-B[c][d], -B[d][c], -K[c][5], -K[d][5]};
        for (int g = 0; g < D.regions; g++) if (g != f && D.layer[g] == D.layer[f]) no_both.push_back(U[g]);
        for (int p = D.next[c]; p != d; p = D.next[p]) no_both.push_back(-E[c][p]);
        for (int p = D.next[d]; p != c; p = D.next[p]) no_both.push_back(-E[d][p]);
        need(no_both);
    }
    // F14. Every vertex of the K8 has five outside neighbours
    void degree(int q) {
        C all;
        for (int c = 0; c < D.corners; c++) if (D.at[c] == q) {
            C here;
            for (int k = 1; k < 6; k++) here.push_back(K[c][k]);
            if (V[c]) here[0] = both(K[c][1], -V[c]);
            all = all.empty() ? here : sum(all, here, 6);
        }
        total.push_back(all);
        need({-all[5]});
        if (!five) return;
        need({all[3]});
        int l = D.lonely[0][q] ? 1 : 0;            // four only if q has no edges in one layer and no used region in the other
        if (!D.lonely[0][q] && !D.lonely[1][q]) need({all[4]});
        else for (int c : D.of(q, l)) need({all[4], -U[D.region[c]]});
    }

    // the variable behind a premise
    int variable(char kind, int a, int b) const {
        int n = D.corners;
        auto in = [&](int x, int m) { return x >= 0 && x < m; };
        int v = 0;
        if (kind == 'U' && in(a, D.regions)) v = U[a];
        if (!in(a, n) && kind != 'U') fail("premise cannot be read");
        if (kind == 'E' && in(b, n)) v = E[a][b];
        if (kind == 'X' && in(b, n)) v = X[a][b];
        if (kind == 'S' && in(b, n)) v = S[a][b];
        if (kind == 'N' && in(b, 8)) v = N[a][b];
        if (kind == 'R' && in(b, D.regions)) v = R[a][b];
        if (kind == 'K' && b > 0 && b < 6) v = K[a][b];
        if (kind == 'P' && b > 0 && b < 6) v = P[a][b];
        if (kind == 'C' && in(b, n)) v = M[a][b];
        if (kind == 'B' && in(b, n)) v = B[a][b];
        if (!v) fail(string("premise without meaning: ") + kind + " " + std::to_string(a) + " " + std::to_string(b));
        return v;
    }
};

// ============================================================================================ reductions
// A reduction names some outside vertices, the vertices of the K8 they are joined to, and new edges among them:
//   A o p m      the apex of the position o of layer 0 and p of layer 1 (-1: not known in this layer)
//   G c r m      a neighbour counted at the corner c        M c r m   the same, and the apex of no position of this region
//                (several of them at one corner are named in the order of r around the corner)
//   L z x        new edges from the vertex z to all outside neighbours of x
//   C l z w      a new edge zw, drawn in layer l
// m has bit q if the vertex is used as a neighbour of q.
struct Premise { char kind; bool holds; int a, b; };
struct Named { char kind; int place[2], corner, rank, ad; };
struct Reduction {
    const Drawing& D;
    vector<Premise> premises;
    vector<Named> named;
    vector<std::array<int, 2>> links;
    vector<std::array<int, 3>> chords;

    // what the premises say
    vector<int> group, counted, others;            // equal apexes; lower bounds for the numbers at the corners
    vector<char> used, unused, dead;               // regions; corners at which no neighbour is counted
    int find(int a) const { while (group[a] != a) a = group[a]; return a; }

    Reduction(const Drawing& d, const string& line) : D(d) {
        size_t bar = line.find('|');
        if (bar == string::npos) fail("reduction cannot be read");
        std::istringstream p(line.substr(0, bar)), r(line.substr(bar + 1));
        string k;
        while (p >> k) {
            Premise x{(char)std::toupper(k[0]), std::isupper(k[0]) != 0, 0, 0};
            if (k.size() != 1 || !(p >> x.a) || (x.kind != 'U' && !(p >> x.b))) fail("premise cannot be read");
            premises.push_back(x);
        }
        int n = D.corners;
        auto corner = [&](int c) { if (c < 0 || c >= n) fail("no such corner"); return c; };
        while (r >> k) {
            if (k == "A") {
                Named z{'A', {-1, -1}, -1, 0, 0};
                if (!(r >> z.place[0] >> z.place[1] >> z.ad)) fail("reduction cannot be read");
                for (int l = 0; l < 2; l++) if (z.place[l] != -1 && (D.lay(corner(z.place[l])) != l || !D.edge(z.place[l]))) fail("no such position");
                if (z.place[0] < 0 && z.place[1] < 0) fail("a vertex without a place");
                named.push_back(z);
            } else if (k == "G" || k == "M") {
                Named z{k[0], {-1, -1}, -1, 0, 0};
                if (!(r >> z.corner >> z.rank >> z.ad)) fail("reduction cannot be read");
                if (z.ad & ~(1 << D.at[corner(z.corner)])) fail("a neighbour of one corner used at another vertex");
                named.push_back(z);
            } else if (k == "L") {
                std::array<int, 2> e;
                if (!(r >> e[0] >> e[1]) || e[1] < 0 || e[1] > 7) fail("reduction cannot be read");
                links.push_back(e);
            } else if (k == "C") {
                std::array<int, 3> e;
                if (!(r >> e[0] >> e[1] >> e[2]) || e[0] < 0 || e[0] > 1 || e[1] == e[2]) fail("reduction cannot be read");
                chords.push_back(e);
            } else fail("reduction cannot be read");
        }
        int m = named.size();
        for (auto& e : links) if (e[0] < 0 || e[0] >= m) fail("no such vertex");
        for (auto& e : chords) if (e[1] < 0 || e[1] >= m || e[2] < 0 || e[2] >= m) fail("no such vertex");
        group.resize(n); std::iota(group.begin(), group.end(), 0);
        counted.assign(n, 0); others.assign(n, 0); dead.assign(n, 0);
        used.assign(D.regions, 0); unused.assign(D.regions, 0);
        for (auto& x : premises) {
            if (x.kind == 'U') { (x.holds ? used : unused)[x.a] = 1; continue; }
            if (x.kind == 'K' && !x.holds && x.b == 1) dead[x.a] = 1;
            if (!x.holds) continue;
            if (x.kind != 'B') used[D.region[x.a]] = 1;             // B c d also holds if there are no neighbours at all
            if (x.kind == 'E' || x.kind == 'X') { used[D.region[x.b]] = 1; group[find(x.a)] = find(x.b); }
            if (x.kind == 'R') used[x.b] = 1;
            if (x.kind == 'K') counted[x.a] = std::max(counted[x.a], x.b);
            if (x.kind == 'P') others[x.a] = std::max(others[x.a], x.b);
        }
        for (int f = 0; f < D.regions; f++) if (used[f] && unused[f]) fail("premises contradict each other");
    }

    bool same(int o, int p) const { return find(o) == find(p); }
    // is the premise "not E o p", "not S o p", ... there, for some position with the same apex as o (and as p, if p is a position)?
    bool denied(char kind, int o, int p) const {
        for (auto& x : premises) if (x.kind == kind && !x.holds) {
            if (kind == 'E' && ((same(x.a, o) && same(x.b, p)) || (same(x.a, p) && same(x.b, o)))) return true;
            if (kind != 'E' && same(x.a, o) && x.b == p) return true;
        }
        return false;
    }
    int base(const Named& z) const { return z.place[0] >= 0 ? z.place[0] : z.place[1]; }
    // the region of an apex in layer l, or -1; the regions of this layer in which it may lie
    int home(const Named& z, int l) const {
        if (z.kind != 'A') return D.lay(z.corner) == l ? D.region[z.corner] : -1;
        for (int o = 0; o < D.corners; o++) if (D.lay(o) == l && D.edge(o) && same(o, base(z))) return D.region[o];
        return -1;
    }
    vector<int> regions(const Named& z, int l) const {
        int h = home(z, l);
        if (h >= 0) return {h};
        for (auto& x : premises) if (z.kind == 'A' && x.kind == 'R' && x.holds && same(x.a, base(z))) return {x.b};
        vector<int> r;
        for (int f = 0; f < D.regions; f++) if (D.layer[f] == l && !unused[f] && !(z.kind == 'A' && denied('R', base(z), f))) r.push_back(f);
        return r;
    }
    // corners of q at which the vertex is known to be counted
    vector<int> corners(const Named& z, int q) const {
        if (z.kind != 'A') return {z.corner};
        vector<int> r;
        for (auto& x : premises) if (x.kind == 'S' && x.holds && D.at[x.b] == q && same(x.a, base(z))) r.push_back(x.b);
        for (int o = 0; o < D.corners; o++) if (D.edge(o) && used[D.region[o]] && same(o, base(z)) && (D.lay(o) == 1 || D.lonely[1][q]))
            for (int c : {o, D.next[o]}) if (D.at[c] == q) r.push_back(c);                                                 // F10: always counted here
        return r;
    }

    // Rule 1. All vertices are where the reduction says, and they are different where this matters. need[c]: how many different
    // vertices at the corner c does the reduction use?
    vector<vector<int>> at_corner;                 // vertices G, M named at c, and apexes that have to differ from them
    vector<int> away;                              // a further neighbour that is chosen so that it is not counted at the corner away[z]
    bool vertices(string& why) {
        int n = named.size();
        at_corner.assign(D.corners, {});
        away.assign(n, -1);
        auto put = [&](int c, int z) { auto& v = at_corner[c]; if (std::find(v.begin(), v.end(), z) == v.end()) v.push_back(z); };
        for (int z = 0; z < n; z++) {
            auto& v = named[z];
            if (v.kind == 'A') {
                if (!used[D.region[base(v)]]) return why = "region of an apex not known to be used", false;
                if (v.place[0] >= 0 && v.place[1] >= 0 && !same(v.place[0], v.place[1])) return why = "two places not known to have the same apex", false;
                for (int q = 0; q < 8; q++) if (v.ad >> q & 1 && corners(v, q).empty()) return why = "neighbour not known to be counted", false;
            } else put(v.corner, z);
        }
        for (int z = 0; z < n; z++) for (int w = 0; w < z; w++) {
            int common = named[z].ad & named[w].ad;
            for (int q = 0; q < 8; q++) if (common >> q & 1 && !different(z, w, corners(named[z], q), corners(named[w], q), put)) return why = "two neighbours perhaps equal", false;
        }
        for (auto& e : chords) if (!ends(e[0], e[1], e[2], put)) return why = "ends of a new edge perhaps equal", false;
        for (int c = 0; c < D.corners; c++) {
            int g = 0, m = 0;
            for (int z : at_corner[c]) g += named[z].kind == 'G', m += named[z].kind == 'M';
            if (g && m) return why = "two kinds of names at one corner", false;
            if (g && counted[c] < (int)at_corner[c].size()) return why = "too few neighbours at a corner", false;
            if (m && others[c] < m) return why = "too few further neighbours at a corner", false;
            for (int z : at_corner[c]) if (away[z] >= 0 && at_corner[c].size() > 1) return why = "two conditions on the choice of a neighbour", false;
        }
        return true;
    }
    bool may_be_virtual(int c) const {
        if (D.length[c] < 3) return false;
        int x = D.at[D.prev[c]], y = D.at[D.next[c]];
        return x != y && D.in[x][y] != D.lay(c);
    }
    // z is counted at one of the corners Z, w at one of the corners W, all of them corners of the same vertex q. Then z and w are different, because every
    // neighbour is counted at one corner only - except that the edge from a virtual corner c is drawn at another one, d; then c and d have the same apexes
    template <class Put> bool different(int z, int w, const vector<int>& Z, const vector<int>& W, Put put) {
        if (named[z].kind == 'A' && named[w].kind == 'A' && apart(z, w)) return true;
        for (int c : Z) for (int d : W) {
            if (c == d) continue;
            if (D.region[c] != D.region[d] || named[z].kind == 'M' || named[w].kind == 'M') return true;
            if (!may_be_virtual(c) && !may_be_virtual(d)) return true;
            for (int o : {c, D.prev[c]}) for (int p : {d, D.prev[d]}) if (denied('E', o, p)) return true;
            if (named[z].kind == 'A' && denied('S', base(named[z]), d)) return true;
            if (named[w].kind == 'A' && denied('S', base(named[w]), c)) return true;
        }
        if (named[z].kind != 'A' && named[w].kind != 'A') return named[z].corner == named[w].corner;       // two names at one corner
        if (named[z].kind == 'A' && named[w].kind == 'A') return false;
        return beside(named[z].kind == 'A' ? z : w, named[z].kind == 'A' ? w : z, put);
    }
    bool apart(int z, int w) const {               // two apexes with different places
        for (int l = 0; l < 2; l++) { int f = home(named[z], l), g = home(named[w], l); if (f >= 0 && g >= 0 && f != g) return true; }
        return denied('E', base(named[z]), base(named[w]));
    }
    // an apex a and a vertex g named at a corner of the same region: g is no apex, or a is not counted at this corner, or g is chosen different from a
    template <class Put> bool beside(int a, int g, Put put) {
        if (named[g].kind == 'M' || denied('S', base(named[a]), named[g].corner)) return true;
        put(named[g].corner, a);
        return true;
    }
    template <class Put> bool ends(int l, int z, int w, Put put) {
        int f = home(named[z], l), g = home(named[w], l);
        for (int x : {z, w}) if (named[x].kind != 'A' && home(named[x], l) < 0) return false;              // place not known in this layer
        if (f < 0 || g < 0 || f != g) return true;                                                         // different regions, or rule 3 sees to it
        bool a = named[z].kind == 'A', b = named[w].kind == 'A';
        if (a && b) return apart(z, w);
        if (a || b) return beside(a ? z : w, a ? w : z, put);
        int c = named[z].corner, d = named[w].corner;
        if (c == d) return true;
        if (named[z].kind != 'M' || named[w].kind != 'M') return false;
        return stated('C', false, c, d) || stated('C', false, d, c) || choose(z, d) || choose(w, c);       // no common further neighbour, or one of them is chosen outside
    }
    bool stated(char kind, bool holds, int a, int b) const {
        for (auto& x : premises) if (x.kind == kind && x.holds == holds && x.a == a && x.b == b) return true;
        return false;
    }
    bool choose(int z, int d) {
        if (!stated('B', false, named[z].corner, d) || (away[z] >= 0 && away[z] != d)) return false;
        away[z] = d;
        return true;
    }

    // Rule 2. The vertex u of a link u -> x is not a neighbour of x. In a layer where u has a place this is a premise; an edge ux
    // that is only in the other layer is counted there, at a corner of x in the region of u
    bool strangers(string& why) const {
        for (auto& e : links) {
            auto& u = named[e[0]];
            if (u.kind != 'A') return why = "link from a vertex without a place", false;
            for (int l = 0; l < 2; l++) {
                bool known = false;
                for (int o = 0; o < D.corners; o++) if (D.lay(o) == l && D.edge(o) && same(o, base(u))) known = true;
                if (known) {
                    bool no = false;
                    for (auto& x : premises) if (x.kind == 'N' && !x.holds && x.b == e[1] && same(x.a, base(u)) && D.lay(x.a) == l) no = true;
                    if (!no) return why = "link perhaps to a neighbour", false;
                } else for (int f : regions(u, l)) for (int c : D.all(f)) if (D.at[c] == e[1] && !dead[c]) return why = "link perhaps to a neighbour", false;
            }
        }
        return true;
    }

    // Rule 3. Layer l without the K8, with the new edges, is planar wherever the vertices lie that the premises do not place.
    // The model has the vertices that get new edges; for every corner of a vertex x with a link u -> x a node for the neighbours there (cut into pieces by the
    // vertices named there); and for every walk with such vertices or nodes a wheel that keeps their cyclic order
    bool drawable(int l, string& why) const {
        int n = named.size(), nodes = n;
        vector<Edge> edges;
        vector<char> active(n, 0), full(D.regions, 0);
        vector<std::array<int, 2>> hubs;
        vector<int> source(8, -1);
        for (auto& e : links) {
            if (source[e[1]] >= 0) return why = "two links to one vertex", false;
            source[e[1]] = e[0];
            for (int c = 0; c < D.corners; c++) if (D.lay(c) == l && D.at[c] == e[1] && !dead[c] && !unused[D.region[c]]) active[e[0]] = 1;
        }
        auto edge = [&](int a, int b) { edges.push_back({std::min(a, b), std::max(a, b)}); };
        for (auto& e : chords) if (e[0] == l) { active[e[1]] = active[e[2]] = 1; edge(e[1], e[2]); }
        for (int f = 0; f < D.regions; f++) if (D.layer[f] == l && !unused[f]) for (auto& w : D.walks[f]) {
            vector<int> rim;
            for (int c : w) {
                int u = dead[c] ? -1 : source[D.at[c]];
                vector<std::pair<int, int>> here;
                for (int z = 0; z < n; z++) if (active[z] && named[z].kind != 'A' && named[z].corner == c) here.push_back({named[z].rank, z});
                std::sort(here.begin(), here.end());
                auto piece = [&]() { if (u >= 0) { edge(u, nodes); rim.push_back(nodes++); } };
                piece();
                for (auto& z : here) { rim.push_back(z.second); if (u >= 0) edge(u, z.second); piece(); }
                for (int z = 0; z < n; z++) if (active[z] && named[z].kind == 'A' && named[z].place[l] == c) rim.push_back(z);
            }
            if (rim.empty()) continue;
            int k = rim.size(), hub = nodes++;
            if (k < 4) for (int z : rim) edge(hub, z);
            else {
                for (int i = 0; i < k; i++) { edge(hub, nodes + i); edge(nodes + i, nodes + (i + 1) % k); edge(nodes + i, rim[i]); }
                nodes += k;
            }
            hubs.push_back({hub, f}); full[f] = 1;
        }
        std::sort(edges.begin(), edges.end());
        edges.erase(std::unique(edges.begin(), edges.end()), edges.end());
        for (auto& e : edges) if (e.first == e.second) return why = "a loop", false;
        if (!is_planar(nodes, edges)) return why = "new edges not planar", false;
        // Parts of the model and regions: each wheel, and each vertex without a place, joins a part to a region. This must be a forest
        vector<int> up(nodes + D.regions + n);
        std::iota(up.begin(), up.end(), 0);
        auto root = [](const vector<int>& t, int a) { while (t[a] != a) a = t[a]; return a; };
        auto join = [&](vector<int>& t, int a, int b) { a = root(t, a); b = root(t, b); t[a] = b; return a != b; };
        for (auto& e : edges) join(up, e.first, e.second);
        for (auto& h : hubs) if (!join(up, h[0], nodes + h[1])) return why = "two walks of a region joined", false;
        vector<int> free;
        for (int z = 0; z < n; z++) if (active[z] && (named[z].kind != 'A' ? D.lay(named[z].corner) != l : named[z].place[l] < 0)) free.push_back(z);
        // regions without a wheel: which of these vertices may share one? (groups: the regions left for each set of vertices that share one)
        std::function<bool(size_t, vector<int>, vector<vector<int>>)> place = [&](size_t i, vector<int> t, vector<vector<int>> groups) {
            if (i == free.size()) return true;
            vector<int> bare;
            for (int f : regions(named[free[i]], l)) {
                if (!full[f]) { bare.push_back(f); continue; }
                vector<int> s = t;
                if (!join(s, free[i], nodes + f) || !place(i + 1, s, groups)) return false;
            }
            if (!bare.empty()) for (size_t k = 0; k <= groups.size(); k++) {
                auto g = groups;
                if (k == groups.size()) g.push_back(bare);
                else {
                    g[k].erase(std::remove_if(g[k].begin(), g[k].end(), [&](int f) { return std::find(bare.begin(), bare.end(), f) == bare.end(); }), g[k].end());
                    if (g[k].empty()) continue;
                }
                vector<int> s = t;
                if (!join(s, free[i], nodes + D.regions + k) || !place(i + 1, s, g)) return false;
            }
            return true;
        };
        if (!place(0, up, {})) return why = "a vertex without a place", false;
        return true;
    }

    // Rule 4. No 11-colouring of the rest that keeps the new edges fails to extend to the K8 (Lemma 1 of README.md).
    // Type b: the neighbours of every q show four colours D; so at most one of the five wastes its place. Colour 0: not in D
    // Type a, x: for every q but x they show the same five colours C, each once
    bool colourings(string& why) const {
        int n = named.size();
        vector<int> near(n, 0), touch(n), col(n, -1), order(n);
        if (n > 30) return why = "too many vertices", false;
        for (auto& e : chords) near[e[1]] |= 1 << e[2], near[e[2]] |= 1 << e[1];
        for (int z = 0; z < n; z++) {
            touch[z] = named[z].ad;                // all vertices of the K8 known to be joined to z
            for (int l = 0; l < 2; l++) if (named[z].place[l] >= 0) touch[z] |= 1 << D.at[named[z].place[l]] | 1 << D.at[D.next[named[z].place[l]]];
        }
        std::iota(order.begin(), order.end(), 0);
        std::sort(order.begin(), order.end(), [&](int a, int b) { int x = __builtin_popcount(named[a].ad), y = __builtin_popcount(named[b].ad); return x != y ? x > y : a < b; });
        vector<char> source(n, 0);
        for (auto& e : links) source[e[0]] = 1;
        int shown[8] = {}, waste[8] = {};
        std::function<bool(int, int)> b = [&](int i, int top) {
            if (i == n) return true;
            int z = order[i];
            for (int c = 0; c <= (source[z] ? 0 : std::min(top + 1, 4)); c++) {
                bool ok = true;
                if (c) for (int w = 0; w < n; w++) if (near[z] >> w & 1 && col[w] == c) ok = false;
                int wasted = 0;
                for (int q = 0; q < 8; q++) if (named[z].ad >> q & 1 && (!c || shown[q] >> c & 1)) { wasted |= 1 << q; if (waste[q]) ok = false; }
                if (!ok) continue;
                for (int q = 0; q < 8; q++) if (named[z].ad >> q & 1) { if (wasted >> q & 1) waste[q]++; else shown[q] |= 1 << c; }
                col[z] = c;
                bool found = b(i + 1, std::max(top, c));
                col[z] = -1;
                for (int q = 0; q < 8; q++) if (named[z].ad >> q & 1) { if (wasted >> q & 1) waste[q]--; else shown[q] &= ~(1 << c); }
                if (found) return true;
            }
            return false;
        };
        if (b(0, 0)) return why = "a colouring of type b is left", false;
        for (int x = 0; x < 8; x++) {
            int rest = 255 & ~(1 << x);
            bool possible = true;
            vector<int> differ(n, 0);
            for (auto& e : links) {
                if (e[1] != x) { if (touch[e[0]] & rest) possible = false; }                               // colour in C and not in C
                else for (int w = 0; w < n; w++) if (named[w].ad >> x & 1) differ[e[0]] |= 1 << w, differ[w] |= 1 << e[0];
            }
            if (!possible) continue;
            for (int z = 0; z < n; z++) for (int w = 0; w < n; w++) if (z != w && (near[z] >> w & 1 || named[z].ad & named[w].ad & rest)) differ[z] |= 1 << w;
            std::fill(col.begin(), col.end(), -1);
            std::function<bool(int, int)> a = [&](int i, int top) {
                while (i < n && !(touch[order[i]] & rest)) i++;                                              // such a vertex may have another colour
                if (i == n) return true;
                int z = order[i];
                for (int c = 0; c <= std::min(top, 4); c++) {
                    bool ok = true;
                    for (int w = 0; w < n; w++) if (differ[z] >> w & 1 && col[w] == c) ok = false;
                    if (!ok) continue;
                    col[z] = c;
                    bool found = a(i + 1, std::max(top, c + 1));
                    col[z] = -1;
                    if (found) return true;
                }
                return false;
            };
            if (a(0, 0)) return why = "a colouring of type a is left", false;
        }
        return true;
    }
    bool valid(string& why) { return vertices(why) && strangers(why) && drawable(0, why) && drawable(1, why) && colourings(why); }
};

// ============================================================================================ main
static int control(const string& name) {
    std::ifstream in(name);
    string drawing, values;
    int all = 0, good = 0;
    while (std::getline(in, drawing) && std::getline(in, values)) {
        where = "placement " + std::to_string(all++);
        Drawing D{std::istringstream(drawing)};
        Refuter s;
        Facts facts(D, s, true, false);
        std::istringstream v(values);
        string k;
        int a, b, x;
        while (v >> k >> a >> b >> x) {
            if (k == "C") { if (b) s.add({facts.total[a][b - 1]}); s.add({-facts.total[a][b]}); continue; }
            int y = k == "L" ? facts.loose : k == "A" ? facts.J[a][b] : facts.variable(k[0], a, b);
            s.add({x ? y : -y});
        }
        bool ok = s.satisfiable();
        good += ok;
        if (!ok) std::cout << where << " refused\n";
    }
    std::cout << "true placements accepted: " << good << " of " << all << "\n";
    return good == all ? 0 : 1;
}
int main(int argc, char** argv) {
    vector<string> drawings;
    string cnf, line;
    bool quiet = false;
    long most = -1;
    for (int i = 1; i < argc; i++) {
        string a = argv[i];
        if (a == "-q") quiet = true;
        else if (a == "-t" && i + 1 < argc) return control(argv[++i]);
        else if (a == "-n" && i + 1 < argc) most = std::atol(argv[++i]);
        else if (a == "-c" && i + 1 < argc) cnf = argv[++i];
        else { std::ifstream f(a); if (!f) fail("cannot open " + a); while (std::getline(f, line)) drawings.push_back(line); }
    }
    std::ios::sync_with_stdio(false);
    long done = 0, reductions = 0, left = 0, steps = 0;
    double start = seconds();
    while ((most < 0 || done + left < most) && std::getline(std::cin, line)) {
        if (line.empty()) continue;
        std::istringstream head(line);
        string word;
        size_t id;
        if (!(head >> word >> id) || word != "D") continue;
        where = "drawing " + std::to_string(id);
        if (id >= drawings.size()) fail("not in the list");
        Drawing D{std::istringstream(drawings[id])};
        Refuter s;
        double t0 = seconds();
        vector<vector<Premise>> premises;
        bool ended = false, proved = false, further = false;
        while (std::getline(std::cin, line)) {
            if (line.find('|') == string::npos) { ended = true; proved = line == "PROVED"; break; }
            string why;
            Reduction r(D, line);
            if (!r.valid(why)) fail(why + "\n  " + line);
            for (auto& x : r.premises) if (x.kind == 'P' || x.kind == 'B' || x.kind == 'C') further = true;
            premises.push_back(r.premises);
        }
        if (!ended) { std::cout << where << ": input ends early\n"; break; }
        if (!proved) { left++; std::cout << id << " left open by the search\n"; continue; }
        long count = premises.size();
        double t1 = seconds();
        Facts facts(D, s, further);
        for (auto& p : premises) {
            vector<int> clause;
            for (auto& x : p) { int v = facts.variable(x.kind, x.a, x.b); clause.push_back(x.holds ? -v : v); }
            s.add(clause);
        }
        double t2 = seconds();
        if (!cnf.empty()) { std::ofstream o(cnf + "/" + std::to_string(id) + ".cnf"); s.write(o); }
        if (!s.refute()) fail("the clauses are not refuted");
        double t3 = seconds();
        done++; reductions += count; steps += s.steps;
        if (!quiet) {
            char text[200];
            std::snprintf(text, sizeof text, "%zu ok reductions %ld variables %d clauses %ld steps %ld time %.3f %.3f %.3f%s\n", id, count, s.count(), s.given(), s.steps, t1 - t0, t2 - t1, t3 - t2, further ? " with F15 and F16" : "");
            std::cout << text << std::flush;
        }
    }
    std::cout << "drawings refuted: " << done << ", left open: " << left << ", reductions checked: " << reductions << ", steps of the refutations: " << steps << ", " << (long)(seconds() - start) << " s\n";
    return left ? 2 : 0;
}
