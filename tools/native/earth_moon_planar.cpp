// Planarity testing and Kuratowski subgraph extraction for earth_moon_solver.py.
//
// Optional: the solver falls back to NetworkX when this library has not been built, and every
// subgraph it returns is checked again in Python before it can support a verdict.
//
// The test is the left-right planarity algorithm (de Fraysseix and Rosenstiehl; Brandes),
// without the embedding phase. Extraction deletes edges while the rest stays nonplanar.
//
// Windows:  cl /O2 /EHsc /LD earth_moon_planar.cpp
// Linux:    g++ -O2 -shared -fPIC earth_moon_planar.cpp -o earth_moon_planar.so

#include <algorithm>
#include <cstdint>
#include <random>
#include <set>
#include <vector>

#ifdef _WIN32
#define API extern "C" __declspec(dllexport)
#else
#define API extern "C"
#endif

namespace {

using Edge = std::pair<int, int>;

struct Interval {
    int low = -1, high = -1;
    bool empty() const { return low < 0 && high < 0; }
};

struct Pair {
    Interval left, right;
};

// Directed edge 2i runs first -> second of edge i, and 2i + 1 the other way.
struct Tester {
    int n;
    const std::vector<Edge>& edges;
    std::vector<std::vector<int>> out, ordered;
    std::vector<int> height, parent, lowpt, lowpt2, nesting, ref, lowedge, bottom;
    std::vector<char> oriented;
    std::vector<Pair> stack;

    Tester(int n, const std::vector<Edge>& edges) : n(n), edges(edges), out(n), ordered(n), height(n, -1),
        parent(n, -1), lowpt(2 * edges.size()), lowpt2(2 * edges.size()), nesting(2 * edges.size()),
        ref(2 * edges.size(), -1), lowedge(2 * edges.size(), -1), bottom(2 * edges.size()),
        oriented(edges.size(), 0) {
        for (int i = 0; i < (int)edges.size(); ++i) {
            out[edges[i].first].push_back(2 * i);
            out[edges[i].second].push_back(2 * i + 1);
        }
    }
    int head(int e) const { return e & 1 ? edges[e >> 1].first : edges[e >> 1].second; }
    int tail(int e) const { return head(e ^ 1); }

    void orient(int v) {
        int e = parent[v];
        for (int vw : out[v]) {
            if (oriented[vw >> 1]) continue;
            oriented[vw >> 1] = 1;
            ordered[v].push_back(vw);
            int w = head(vw);
            lowpt[vw] = lowpt2[vw] = height[v];
            if (height[w] < 0) {
                parent[w] = vw;
                height[w] = height[v] + 1;
                orient(w);
            } else {
                lowpt[vw] = height[w];
            }
            nesting[vw] = 2 * lowpt[vw] + (lowpt2[vw] < height[v]);
            if (e >= 0) {
                if (lowpt[vw] < lowpt[e]) {
                    lowpt2[e] = std::min(lowpt[e], lowpt2[vw]);
                    lowpt[e] = lowpt[vw];
                } else if (lowpt[vw] > lowpt[e]) {
                    lowpt2[e] = std::min(lowpt2[e], lowpt[vw]);
                } else {
                    lowpt2[e] = std::min(lowpt2[e], lowpt2[vw]);
                }
            }
        }
    }

    bool conflicting(const Interval& i, int b) const { return !i.empty() && lowpt[i.high] > lowpt[b]; }
    int lowest(const Pair& p) const {
        if (p.left.empty()) return lowpt[p.right.low];
        if (p.right.empty()) return lowpt[p.left.low];
        return std::min(lowpt[p.left.low], lowpt[p.right.low]);
    }

    bool constrain(int ei, int e) {
        Pair p;
        while (true) {
            Pair q = stack.back();
            stack.pop_back();
            if (!q.left.empty()) std::swap(q.left, q.right);
            if (!q.left.empty()) return false;
            if (lowpt[q.right.low] > lowpt[e]) {
                if (p.right.empty()) p.right.high = q.right.high;
                else ref[p.right.low] = q.right.high;
                p.right.low = q.right.low;
            } else {
                ref[q.right.low] = lowedge[e];
            }
            if ((int)stack.size() <= bottom[ei]) break;
        }
        while (!stack.empty() && (conflicting(stack.back().left, ei) || conflicting(stack.back().right, ei))) {
            Pair q = stack.back();
            stack.pop_back();
            if (conflicting(q.right, ei)) std::swap(q.left, q.right);
            if (conflicting(q.right, ei)) return false;
            if (p.right.low >= 0) ref[p.right.low] = q.right.high;
            if (q.right.low >= 0) p.right.low = q.right.low;
            if (p.left.empty()) p.left.high = q.left.high;
            else ref[p.left.low] = q.left.high;
            p.left.low = q.left.low;
        }
        if (!(p.left.empty() && p.right.empty())) stack.push_back(p);
        return true;
    }

    void drop_back_edges(int e) {
        int u = tail(e);
        while (!stack.empty() && lowest(stack.back()) == height[u]) stack.pop_back();
        if (stack.empty()) return;
        Pair p = stack.back();
        stack.pop_back();
        while (p.left.high >= 0 && head(p.left.high) == u) p.left.high = ref[p.left.high];
        if (p.left.high < 0 && p.left.low >= 0) {
            ref[p.left.low] = p.right.low;
            p.left.low = -1;
        }
        while (p.right.high >= 0 && head(p.right.high) == u) p.right.high = ref[p.right.high];
        if (p.right.high < 0 && p.right.low >= 0) {
            ref[p.right.low] = p.left.low;
            p.right.low = -1;
        }
        stack.push_back(p);
    }

    bool test(int v) {
        int e = parent[v];
        bool first = true;
        for (int ei : ordered[v]) {
            int w = head(ei);
            bottom[ei] = (int)stack.size();
            if (ei == parent[w]) {
                if (!test(w)) return false;
            } else {
                lowedge[ei] = ei;
                Pair p;
                p.right.low = p.right.high = ei;
                stack.push_back(p);
            }
            if (lowpt[ei] < height[v]) {
                if (first) lowedge[e] = lowedge[ei];
                else if (!constrain(ei, e)) return false;
            }
            first = false;
        }
        if (e >= 0) drop_back_edges(e);
        return true;
    }

    bool planar() {
        if (n > 2 && (int)edges.size() > 3 * n - 6) return false;
        std::vector<int> roots;
        for (int v = 0; v < n; ++v)
            if (height[v] < 0) {
                height[v] = 0;
                roots.push_back(v);
                orient(v);
            }
        for (int v = 0; v < n; ++v)
            std::stable_sort(ordered[v].begin(), ordered[v].end(),
                             [&](int a, int b) { return nesting[a] < nesting[b]; });
        for (int v : roots)
            if (!test(v)) return false;
        return true;
    }
};

// Edges of a subgraph that can matter for planarity, on compact labels.
bool is_planar(int n, const std::vector<Edge>& edges) {
    std::vector<int> label(n, -1);
    std::vector<Edge> compact;
    compact.reserve(edges.size());
    int used = 0;
    for (const Edge& e : edges) {
        if (label[e.first] < 0) label[e.first] = used++;
        if (label[e.second] < 0) label[e.second] = used++;
        compact.push_back({label[e.first], label[e.second]});
    }
    if (edges.size() < 9) return true;
    return Tester(used, compact).planar();
}

std::vector<int> pick(const std::vector<Edge>& all, int n, const std::vector<int>& chosen) {
    // Vertices of degree one never lie on a Kuratowski subdivision.
    std::vector<int> degree(n, 0), keep = chosen;
    for (int i : keep) ++degree[all[i].first], ++degree[all[i].second];
    for (bool changed = true; changed;) {
        changed = false;
        std::vector<int> next;
        for (int i : keep) {
            if (degree[all[i].first] < 2 || degree[all[i].second] < 2) {
                --degree[all[i].first], --degree[all[i].second];
                changed = true;
            } else {
                next.push_back(i);
            }
        }
        keep.swap(next);
    }
    return keep;
}

bool nonplanar(int n, const std::vector<Edge>& all, const std::vector<int>& chosen) {
    std::vector<Edge> edges;
    edges.reserve(chosen.size());
    for (int i : chosen) edges.push_back(all[i]);
    return !is_planar(n, edges);
}

std::vector<int> shrink(int n, const std::vector<Edge>& all, std::vector<int> cur, std::mt19937& rng) {
    std::shuffle(cur.begin(), cur.end(), rng);
    cur = pick(all, n, cur);
    for (size_t chunk = std::max<size_t>(1, cur.size() / 4);;) {
        bool removed = false;
        for (size_t at = 0; at < cur.size();) {
            std::vector<int> rest(cur.begin(), cur.begin() + at);
            rest.insert(rest.end(), cur.begin() + std::min(cur.size(), at + chunk), cur.end());
            rest = pick(all, n, rest);
            if (nonplanar(n, all, rest)) {
                cur = rest;  // Restarting at `at` is safe: the order of the survivors is kept.
                at = std::min(at, cur.size());
                removed = true;
            } else {
                at += chunk;
            }
        }
        if (chunk > 1) chunk = std::max<size_t>(1, chunk / 2);
        else if (!removed) break;
    }
    std::sort(cur.begin(), cur.end());
    return cur;
}

std::vector<Edge> read_edges(int m, const int32_t* ends) {
    std::vector<Edge> edges(m);
    for (int i = 0; i < m; ++i) edges[i] = {ends[2 * i], ends[2 * i + 1]};
    return edges;
}

}  // namespace

API int planar_test(int n, int m, const int32_t* ends) { return is_planar(n, read_edges(m, ends)); }

// Writes up to `want` distinct minimal nonplanar edge sets, shortest first, as a length followed by
// edge numbers. Returns how many were written; 0 means the graph is planar.
API int kuratowski_sets(int n, int m, const int32_t* ends, int tries, int want, uint32_t seed,
                        int32_t* out, int room) {
    std::vector<Edge> edges = read_edges(m, ends);
    std::vector<int> all(m);
    for (int i = 0; i < m; ++i) all[i] = i;
    if (!nonplanar(n, edges, all)) return 0;
    std::mt19937 rng(seed);
    std::set<std::pair<size_t, std::vector<int>>> found;
    for (int i = 0; i < tries; ++i) {
        std::vector<int> set = shrink(n, edges, all, rng);
        found.insert({set.size(), set});
    }
    int count = 0;
    for (const auto& item : found) {
        if (count == want || room < (int)item.first + 1) break;
        *out++ = (int32_t)item.first;
        for (int i : item.second) *out++ = i;
        room -= (int)item.first + 1;
        ++count;
    }
    return count;
}

// Cheapest roots for a K9-merge cut. `one` and `two` hold, for each of `count` vertices, its distance
// to each of the eight clique vertices in the two layers. `near` has a bit for each clique vertex the
// graph joins it to. `zone` gives the zone of each clique vertex. Writes the far-layer root and then
// one near-layer root per zone, and returns the total distance, or `far` when no choice works.
API int merge_roots(int count, const int32_t* one, const int32_t* two, const int32_t* near,
                    int zones, const int32_t* zone, int32_t far, int32_t* roots) {
    int best = far;
    std::vector<int> chosen(zones);
    for (int v = 0; v < count; ++v) {
        int total = 0;
        for (int z = 0; z < zones && total < best; ++z) {
            int least = far;
            for (int u = 0; u < count; ++u) {
                int cost = 0;
                for (int i = 0; i < 8 && cost < least; ++i)
                    if (zone[i] == z && !(u == v && near[u] >> i & 1))
                        cost += std::min(one[8 * u + i], two[8 * v + i]);
                if (cost < least) least = cost, chosen[z] = u;
            }
            total += least;
        }
        if (total < best) {
            best = total;
            roots[0] = v;
            std::copy(chosen.begin(), chosen.end(), roots + 1);
        }
    }
    return best;
}
