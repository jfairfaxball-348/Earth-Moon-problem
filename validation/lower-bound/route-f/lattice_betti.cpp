// Reduced Z2 Betti numbers of the order complex of a poset of vertex sets ordered by
// inclusion (here: Lovasz's closed sets, from topo_bound.py). Input on stdin: count, then one uint64 mask per
// line, sorted by popcount. Each mask is W uint64 words (first line: count W). Output: chain counts per dimension, then reduced Betti numbers.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <array>
#include <algorithm>
#include <unordered_map>
#include <iterator>

typedef std::array<uint16_t, 12> Chain;  // [0] = length, then indices

static std::vector<std::vector<uint64_t>> L;
static std::vector<std::vector<int>> up;
static std::vector<std::vector<Chain>> by_dim;

static void dfs(Chain &c) {
    int len = c[0];
    if ((int)by_dim.size() < len) by_dim.resize(len);
    by_dim[len - 1].push_back(c);
    if (len >= 11) {
        if (!up[c[len]].empty()) { fprintf(stderr, "chain longer than 11: raise the Chain size\n"); exit(2); }
        return;
    }
    int last = c[len];
    for (int j : up[last]) {
        c[0] = len + 1; c[len + 1] = (uint16_t)j;
        dfs(c);
        c[0] = len;
    }
}

static bool less_chain(const Chain &a, const Chain &b) {
    for (int i = 1; i <= a[0]; i++) if (a[i] != b[i]) return a[i] < b[i];
    return false;
}

int main() {
    int m, W; if (scanf("%d %d", &m, &W) != 2) return 1;
    L.assign(m, std::vector<uint64_t>(W));
    for (int i = 0; i < m; i++) for (int w = 0; w < W; w++) { unsigned long long x; scanf("%llu", &x); L[i][w] = x; }
    up.assign(m, {});
    for (int i = 0; i < m; i++)
        for (int j = i + 1; j < m; j++) {
            bool sub = true, eq = true;
            for (int w = 0; w < W; w++) {
                if ((L[i][w] & L[j][w]) != L[i][w]) { sub = false; break; }
                if (L[i][w] != L[j][w]) eq = false;
            }
            if (sub && !eq) up[i].push_back(j);
        }
    for (int i = 0; i < m; i++) { Chain c{}; c[0] = 1; c[1] = (uint16_t)i; dfs(c); }
    int top = (int)by_dim.size() - 1;
    for (auto &v : by_dim) std::sort(v.begin(), v.end(), less_chain);
    printf("chains");
    for (auto &v : by_dim) printf(" %zu", v.size());
    printf("\n"); fflush(stdout);
    std::vector<long long> rank(top + 2, 0);
    std::vector<std::vector<char>> cleared(top + 2);
    for (int d = 0; d <= top; d++) cleared[d].assign(by_dim[d].size(), 0);
    for (int d = top; d >= 1; d--) {
        auto &rows = by_dim[d - 1];
        std::unordered_map<uint32_t, std::vector<uint32_t>> piv;
        piv.reserve(rows.size());
        std::vector<uint32_t> col, tmp;
        for (size_t j = 0; j < by_dim[d].size(); j++) {
            if (cleared[d][j]) continue;
            const Chain &s = by_dim[d][j];
            col.clear();
            int len = s[0];
            for (int t = 1; t <= len; t++) {
                Chain f{}; f[0] = len - 1; int k = 1;
                for (int q = 1; q <= len; q++) if (q != t) f[k++] = s[q];
                auto it = std::lower_bound(rows.begin(), rows.end(), f, less_chain);
                col.push_back((uint32_t)(it - rows.begin()));
            }
            std::sort(col.begin(), col.end());
            while (!col.empty()) {
                uint32_t low = col.back();
                auto it = piv.find(low);
                if (it == piv.end()) { piv.emplace(low, col); break; }
                const auto &p = it->second;
                tmp.clear();
                std::set_symmetric_difference(col.begin(), col.end(), p.begin(), p.end(), std::back_inserter(tmp));
                col.swap(tmp);
            }
        }
        rank[d] = (long long)piv.size();
        for (auto &kv : piv) cleared[d - 1][kv.first] = 1;
        fprintf(stderr, "dim %d rank %lld\n", d, rank[d]);
    }
    rank[0] = by_dim.empty() ? 0 : 1;
    printf("betti");
    for (int d = 0; d <= top; d++) printf(" %lld", (long long)by_dim[d].size() - rank[d] - rank[d + 1]);
    printf("\n");
    return 0;
}
