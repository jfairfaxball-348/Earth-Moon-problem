// Exhaust all cross-matchings after the two internal partitions are fixed.
// The input is generated and the surviving quotients checked by all_seven.py.
#include <algorithm>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>

#ifdef NDEBUG
#error Keep assertions enabled
#endif

using Mask = std::uint64_t;
using std::countr_zero;
using std::popcount;
constexpr int side = 19, limit = 2 * side;

struct Graph {
    Mask row[limit]{};

    int deficit(Mask sites) const {
        int twice = 0;
        for (Mask t = sites; t; t &= t - 1)
            twice += popcount(row[countr_zero(t)] & sites);
        return 6 * popcount(sites) - 12 - twice / 2;
    }

    bool clique(Mask sites, int need) const {
        while (popcount(sites) >= need) {
            int v = countr_zero(sites);
            sites &= sites - 1;
            if (need == 1 || clique(row[v] & sites, need - 1)) return true;
        }
        return false;
    }
};

int a, b, id;
Mask left_set, right_set;
int previous[limit], partner[side];
int cost[1 << side];
bool extendible[1 << side];
long long visited = 0;

void prepare(const Graph &g) {
    left_set = (Mask(1) << a) - 1;
    right_set = ((Mask(1) << b) - 1) << a;
    for (int v = 0; v < a + b; ++v) {
        previous[v] = -1;
        assert(!(g.row[v] & (Mask(1) << v)) && g.row[v] < (Mask(1) << (a + b)));
        for (int u = 0; u < v; ++u) {
            assert(((g.row[u] >> v) & 1) == ((g.row[v] >> u) & 1));
            if ((u < a) == (v < a) &&
                (g.row[u] | (Mask(1) << u)) == (g.row[v] | (Mask(1) << v)))
                previous[v] = u;
        }
    }

    // A final matched set S on the left must satisfy
    // 6 |S| - e_L(S) <= 12 + d(L) + d(R). Ignore right endpoints here.
    const int bound = 12 + g.deficit(left_set) + g.deficit(right_set);
#ifdef AUDIT
    // Recount edges directly on each possible final set and mark its prefixes.
    std::fill_n(extendible, 1 << a, false);
    for (unsigned s = 0; s < (1u << a); ++s) {
        if (popcount(s) > b || g.deficit(s) + 12 > bound) continue;
        for (unsigned t = s; !extendible[t]; t ^= std::bit_floor(t)) {
            extendible[t] = true;
            if (!t) break;
        }
    }
#else
    cost[0] = 0;
    for (unsigned s = 1; s < (1u << a); ++s) {
        unsigned t = s & (s - 1);
        cost[s] = cost[t] + 6 - popcount(g.row[countr_zero(s)] & t);
    }
    for (int s = (1 << a) - 1; s >= 0; --s) {
        int k = popcount(unsigned(s));
        bool ok = k <= b && cost[s] <= bound;
        if (!ok && k < b) {
            // Exactly the unused left indices greater than max(S) can follow.
            for (int bit = 1 << std::bit_width(unsigned(s)); bit < (1 << a); bit *= 2)
                if (extendible[s | bit]) {
                    ok = true;
                    break;
                }
        }
        extendible[s] = ok;
    }
#endif
}

void visit(const Graph &g, int start, Mask selected, Mask used, int d) {
    ++visited;
#ifdef AUDIT
    Mask live = left_set | (right_set ^ used);
    assert(g.deficit(live) == d && popcount(selected) == popcount(used));
    for (Mask t = live; t; t &= t - 1) {
        int x = countr_zero(t);
        assert(!(g.row[x] & (~live | (Mask(1) << x))));
    }
#endif
    // Every prefix may be final. Whole-graph density does not prune children.
    if (d >= 0) {
        std::cout << id << ' ' << d;
        for (Mask s = selected; s; s &= s - 1) {
            int x = countr_zero(s);
            std::cout << ' ' << x << ' ' << partner[x] - a;
        }
        std::cout << '\n';
    }
    for (int x = start; x < a; ++x) {
        Mask s = selected | (Mask(1) << x);
        if (!extendible[s]) continue;
        Mask choices = right_set & ~(used | g.row[x]);
        int prev = previous[x];
        if (prev != -1) {
            if (!(selected & (Mask(1) << prev))) continue;
            choices &= ~((Mask(2) << partner[prev]) - 1);
        }
        while (choices) {
            int y = countr_zero(choices);
            choices &= choices - 1;
            if (previous[y] != -1 && !(used & (Mask(1) << previous[y]))) continue;
            Mask neighbours = g.row[x] | g.row[y];
            if (g.clique(neighbours, 8)) continue;
            Graph h = g;
            Mask bit = Mask(1) << y;
            h.row[x] = neighbours;
            h.row[y] = 0;
            for (Mask t = neighbours; t; t &= t - 1) {
                Mask &line = h.row[countr_zero(t)];
                line = (line & ~bit) | (Mask(1) << x);
            }
            Mask now = used | bit;
            if (h.deficit(left_set) < 0 || h.deficit((right_set ^ now) | s) < 0)
                continue;
            partner[x] = y;
            visit(h, x + 1, s, now, d + popcount(g.row[x] & g.row[y]) - 6);
        }
    }
}

int main() {
    int count;
    if (!(std::cin >> count)) return 1;
    for (id = 0; id < count; ++id) {
        if (!(std::cin >> a >> b)) return 1;
        assert(3 <= a && a <= side && 3 <= b && b <= side);
        Graph g;
        for (int v = 0; v < a + b; ++v)
            if (!(std::cin >> g.row[v])) return 1;
        prepare(g);
        visit(g, 0, 0, 0, g.deficit(left_set | right_set));
    }
    std::cout << "END " << count << ' ' << visited << '\n';
}
