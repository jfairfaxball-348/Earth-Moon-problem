#include <iostream>
#include <vector>

int main() {
    int cases;
    if (!(std::cin >> cases)) return 1;
    while (cases--) {
        int n, m;
        std::cin >> n >> m;
        if (n < 3 || n > 26 || m > 255) return 1;
        std::vector<unsigned> adj(n, 0);
        for (int j = 0; j < m; ++j) {
            int u, v;
            std::cin >> u >> v;
            if (u < 0 || v >= n || u >= v || (adj[u] & (1u << v))) return 1;
            adj[u] |= 1u << v;
            adj[v] |= 1u << u;
        }
        std::vector<unsigned char> edges(1u << n, 0);
        for (unsigned S = 1; S < (1u << n); ++S) {
            const int v = __builtin_ctz(S);
            const unsigned R = S & (S - 1);
            edges[S] = edges[R] + __builtin_popcount(adj[v] & R);
            const int size = __builtin_popcount(S);
            if (size >= 3 && edges[S] > 6 * size - 12) return 2;
        }
        std::cout << n << "/" << m << ": every induced subset respects the Euler cap\n";
    }
}
