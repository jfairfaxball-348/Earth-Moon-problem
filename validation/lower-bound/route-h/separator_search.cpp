// Anneal for a cut that proves a graph is not biplanar.
//
//   g++ -O3 -march=native separator_search.cpp -o separator_search
//   ./separator_search GRAPH.txt SECONDS SEED
//
// GRAPH.txt holds "n m" and then one edge "u v" per line, with n <= 128.
//
// For a vertex set U and a board B inside it, let k be the number of components of G[U] - B.
// The per-page satellite bound (lower-bound/SATELLITE_CAPACITY.md) says that a split of G[U] with
// board edges E1 and E2 in the two pages leaves at least c(E1) + c(E2) of the 6|U| - 12 places
// empty. Here c(E) = k if E is empty and max(0, k - 1 - cycle rank of E) otherwise, for k >= 2.
// The score is min over E1, E2 of c(E1) + c(E2), minus the slack 6|U| - 12 - e(U). A positive
// score proves that G[U], and so G, is not biplanar. A miss proves nothing.

#include <algorithm>
#include <chrono>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <random>
#include <utility>
#include <vector>

using Set = unsigned __int128;
using Clock = std::chrono::steady_clock;

constexpr int MAX_BOARD = 10, STEPS = 150000;
int n, m;
Set neighbours[128];

Set bit(int v) { return Set(1) << v; }

int first(Set s) {
    auto low = (unsigned long long)s;
    return low ? __builtin_ctzll(low) : 64 + __builtin_ctzll((unsigned long long)(s >> 64));
}

int size(Set s) {
    return __builtin_popcountll((unsigned long long)s) + __builtin_popcountll((unsigned long long)(s >> 64));
}

int edges_inside(Set s) {
    int twice = 0;
    for (Set rest = s; rest; rest &= rest - 1) twice += size(neighbours[first(rest)] & s);
    return twice / 2;
}

int components(Set rest) {
    int count = 0;
    for (; rest; count++) {
        Set seen = rest & -rest, fresh = seen;
        while (fresh) {
            Set next = 0;
            for (; fresh; fresh &= fresh - 1) next |= neighbours[first(fresh)];
            fresh = next & rest & ~seen;
            seen |= fresh;
        }
        rest &= ~seen;
    }
    return count;
}

int rank(const std::vector<std::pair<int, int>> &edges, int chosen) {
    int parent[MAX_BOARD], joined = 0;
    for (int i = 0; i < MAX_BOARD; i++) parent[i] = i;
    auto root = [&](int v) { while (parent[v] != v) v = parent[v]; return v; };
    for (size_t i = 0; i < edges.size(); i++)
        if (chosen >> i & 1) {
            int a = root(edges[i].first), b = root(edges[i].second);
            if (a != b) { parent[a] = b; joined++; }
        }
    return joined;
}

int least_cost(Set board, int k) {
    if (k < 2) return 0;
    std::vector<int> at;
    for (Set rest = board; rest; rest &= rest - 1) at.push_back(first(rest));
    std::vector<std::pair<int, int>> edges;
    for (size_t i = 0; i < at.size(); i++)
        for (size_t j = i + 1; j < at.size(); j++)
            if (neighbours[at[i]] >> at[j] & 1) edges.push_back({(int)i, (int)j});
    int count = edges.size();
    if (!count) return 2 * k;
    if (count > 14) {  // a weaker bound: the two cycle ranks add up to at most the rank of G[B]
        std::vector<std::pair<int, int>> head(edges.begin(), edges.begin() + std::min(count, 30));
        return std::max(0, 2 * (k - 1) - (count - rank(head, (1 << head.size()) - 1)));
    }
    int all = (1 << count) - 1, best = 2 * k;
    for (int one = 0; one <= all / 2 && best; one++) {
        int cost = 0;
        for (int part : {one, all ^ one})
            cost += part ? std::max(0, k - 1 - (__builtin_popcount(part) - rank(edges, part))) : k;
        best = std::min(best, cost);
    }
    return best;
}

int cost(Set board, int k) {
    static std::map<std::pair<Set, int>, int> known;
    if (known.size() > 2000000) known.clear();
    auto [entry, fresh] = known.try_emplace({board, k}, 0);
    if (fresh) entry->second = least_cost(board, k);
    return entry->second;
}

void print(const char *name, Set s) {
    printf(" %s={", name);
    for (; s; s &= s - 1) printf("%d%s", first(s), s & (s - 1) ? " " : "");
    printf("}");
}

int main(int argc, char **argv) {
    FILE *file = argc == 4 ? fopen(argv[1], "r") : nullptr;
    if (!file || fscanf(file, "%d %d", &n, &m) != 2 || n > 128) {
        fprintf(stderr, "usage: separator_search GRAPH.txt SECONDS SEED\n");
        return 1;
    }
    for (int u, v; fscanf(file, "%d %d", &u, &v) == 2;) neighbours[u] |= bit(v), neighbours[v] |= bit(u);
    const double seconds = atof(argv[2]);
    std::mt19937_64 random(atoi(argv[3]));
    std::uniform_real_distribution<double> uniform(0, 1);
    auto start = Clock::now();
    auto elapsed = [&] { return std::chrono::duration<double>(Clock::now() - start).count(); };

    int best = -1000, best_k = 0, restarts = 0;
    Set best_core = 0, best_board = 0;
    for (; elapsed() < seconds; restarts++) {
        Set core = n == 128 ? ~Set(0) : bit(n) - 1, board = 0;
        if (random() % 2) {  // or the neighbourhoods of a few vertices
            int v = random() % n;
            core = bit(v) | neighbours[v];
            for (int i = 0; i < 3; i++) core |= neighbours[random() % n];
        }
        for (int want = 3 + random() % 4; size(board) < want;) board |= bit(random() % n) & core;
        double score = -1000;
        for (int step = 0; step < STEPS && (step % 1024 || elapsed() < seconds); step++) {
            double temperature = 1.5 * (1 - double(step) / STEPS) + 0.15;
            Set next_core = core, next_board = board;
            int move = random() % 4, v = random() % n, w = random() % n;
            if (move < 2 && core >> v & 1) next_core &= ~bit(v), next_board &= ~bit(v);
            else if (move < 2) next_core |= bit(v), next_board |= move ? bit(v) : 0;
            else if (move == 2) next_core |= bit(v), next_board ^= bit(v);
            else if ((board >> v & 1) && !(board >> w & 1)) next_core |= bit(w), next_board ^= bit(v) | bit(w);
            else continue;
            if (size(next_board) < 2 || size(next_board) > MAX_BOARD || size(next_core) < 8) continue;
            int k = components(next_core & ~next_board);
            if (!k) continue;
            int slack = 6 * size(next_core) - 12 - edges_inside(next_core);
            int value = cost(next_board, k) - slack;
            double next_score = value - (k < 2);
            if (next_score < score && uniform(random) >= exp((next_score - score) / temperature)) continue;
            core = next_core, board = next_board, score = next_score;
            if (k >= 2 && value > best) best = value, best_k = k, best_core = core, best_board = board;
        }
    }
    printf("%s seed %s: best score %d%s, k=%d, %d restarts,", argv[1], argv[3], best,
           best > 0 ? " (NOT BIPLANAR)" : "", best_k, restarts);
    print("board", best_board);
    print("core", best_core);
    printf("\n");
}
