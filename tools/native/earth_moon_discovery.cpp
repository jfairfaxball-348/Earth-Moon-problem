// Hot loops of tools/earth_moon_discovery.py: tabu colouring, DSATUR and heavy independent-set counts.
//
// These are search aids only. A colouring found here is checked again in Python before it is stored,
// and nothing here is used as evidence: certificates come from SAT, drat-trim and the planarity checks.
//
// Build (Visual Studio 2022 Build Tools): tools\native\build.bat
//   or: cl /nologo /O2 /EHsc /LD earth_moon_discovery.cpp /Fe:earth_moon_discovery.dll
// Elsewhere: g++ -O2 -shared -fPIC -o earth_moon_discovery.so earth_moon_discovery.cpp

#include <cstdint>
#include <cstring>
#include <vector>

#ifdef _WIN32
#define EXPORT extern "C" __declspec(dllexport)
#else
#define EXPORT extern "C"
#endif

namespace {

struct Rng {
    uint64_t s;
    explicit Rng(uint64_t seed) : s(seed ? seed : 0x9E3779B97F4A7C15ULL) {}
    uint64_t next() {
        s ^= s << 13;
        s ^= s >> 7;
        s ^= s << 17;
        return s;
    }
    uint32_t below(uint32_t n) { return (uint32_t)(next() % n); }
    double unit() { return (next() >> 11) * (1.0 / 9007199254740992.0); }
};

inline int lowest(uint64_t x) {
#ifdef _MSC_VER
    unsigned long index;
    _BitScanForward64(&index, x);
    return (int)index;
#else
    return __builtin_ctzll(x);
#endif
}

// Independent sets T inside `mask` with |T| <= left and weight(T) >= need, each counted once.
long long heavy(int words, const uint64_t* nonadj, const int32_t* weight, std::vector<uint64_t>& stack,
                int depth, int need, int left) {
    long long total = need <= 0 ? 1 : 0;
    if (left == 0) return total;
    uint64_t* mask = &stack[(size_t)depth * words];
    uint64_t* next = &stack[(size_t)(depth + 1) * words];
    for (int w = 0; w < words; ++w) {
        while (mask[w]) {
            int v = w * 64 + lowest(mask[w]);
            mask[w] &= mask[w] - 1;
            const uint64_t* row = nonadj + (size_t)v * words;
            bool any = false;
            for (int x = 0; x < words; ++x) {
                next[x] = (x < w ? 0 : mask[x]) & row[x];
                any |= next[x] != 0;
            }
            if (need - weight[v] <= 0) {
                total += 1;  // T + v is heavy; its heavy supersets are counted below
                if (left > 1 && any) total += heavy(words, nonadj, weight, stack, depth + 1, need - weight[v], left - 1) - 1;
            } else if (left > 1 && any) {
                total += heavy(words, nonadj, weight, stack, depth + 1, need - weight[v], left - 1);
            }
        }
    }
    return total;
}

void nonadjacency(int n, int words, const uint64_t* adj, std::vector<uint64_t>& out) {
    out.assign((size_t)n * words, 0);
    for (int v = 0; v < n; ++v)
        for (int x = 0; x < words; ++x) {
            uint64_t all = ~0ULL;
            if (x == words - 1 && n % 64) all = (1ULL << (n % 64)) - 1;
            out[(size_t)v * words + x] = ~adj[(size_t)v * words + x] & all;
        }
    for (int v = 0; v < n; ++v) out[(size_t)v * words + v / 64] &= ~(1ULL << (v % 64));
}

}  // namespace

// Heavy independent sets: weight > limit, at most limit + 1 vertices (adjacency as n rows of bitsets).
EXPORT long long heavy_count(int n, int words, const uint64_t* adj, const int32_t* weight, int limit) {
    std::vector<uint64_t> nonadj, stack((size_t)(limit + 3) * words, 0);
    nonadjacency(n, words, adj, nonadj);
    for (int v = 0; v < n; ++v) stack[v / 64] |= 1ULL << (v % 64);
    return heavy(words, nonadj.data(), weight, stack, 0, limit + 1, limit + 1);
}

// Heavy independent sets that contain both a and b (which must be nonadjacent).
EXPORT long long heavy_pair(int n, int words, const uint64_t* adj, const int32_t* weight, int limit, int a, int b) {
    std::vector<uint64_t> nonadj, stack((size_t)(limit + 3) * words, 0);
    nonadjacency(n, words, adj, nonadj);
    for (int x = 0; x < words; ++x) stack[x] = nonadj[(size_t)a * words + x] & nonadj[(size_t)b * words + x];
    stack[a / 64] &= ~(1ULL << (a % 64));
    stack[b / 64] &= ~(1ULL << (b % 64));
    if (limit - 1 < 0) return 0;
    return heavy(words, nonadj.data(), weight, stack, 0, limit + 1 - weight[a] - weight[b], limit - 1);
}

// DSATUR with k colours (overflowing vertices take their least conflicting colour).
EXPORT void dsatur(int n, const int32_t* offsets, const int32_t* nbrs, int k, int32_t* colour) {
    std::vector<uint64_t> saturated(n, 0);
    std::vector<int> satcount(n, 0);
    for (int v = 0; v < n; ++v) colour[v] = -1;
    std::vector<int> conflict(k);
    for (int step = 0; step < n; ++step) {
        int v = -1;
        for (int x = 0; x < n; ++x)
            if (colour[x] < 0 && (v < 0 || satcount[x] > satcount[v] ||
                                  (satcount[x] == satcount[v] && offsets[x + 1] - offsets[x] > offsets[v + 1] - offsets[v])))
                v = x;
        int pick = -1;
        for (int c = 0; c < k && c < 64; ++c)
            if (!(saturated[v] >> c & 1)) { pick = c; break; }
        if (pick < 0) {
            std::fill(conflict.begin(), conflict.end(), 0);
            for (int i = offsets[v]; i < offsets[v + 1]; ++i)
                if (colour[nbrs[i]] >= 0) conflict[colour[nbrs[i]]]++;
            pick = 0;
            for (int c = 1; c < k; ++c) if (conflict[c] < conflict[pick]) pick = c;
        }
        colour[v] = pick;
        for (int i = offsets[v]; i < offsets[v + 1]; ++i) {
            int u = nbrs[i];
            if (!(saturated[u] >> pick & 1)) { saturated[u] |= 1ULL << pick; satcount[u]++; }
        }
    }
}

// TabuCol from colour[] (in place: the best colouring found is written back). Returns its conflicts.
EXPORT int tabu_colour(int n, const int32_t* offsets, const int32_t* nbrs, int k, int32_t* colour,
                       long long iterations, unsigned long long seed, long long* used) {
    Rng rng(seed);
    std::vector<int> gamma((size_t)n * k, 0), col(colour, colour + n), best(col);
    std::vector<long long> tabu((size_t)n * k, -1);
    for (int v = 0; v < n; ++v)
        for (int i = offsets[v]; i < offsets[v + 1]; ++i) gamma[(size_t)v * k + col[nbrs[i]]]++;
    int conflicts = 0;
    for (int v = 0; v < n; ++v) conflicts += gamma[(size_t)v * k + col[v]];
    conflicts /= 2;
    int bestc = conflicts;
    std::vector<int> moving;
    long long step = 0;
    for (; step < iterations && conflicts > 0; ++step) {
        moving.clear();
        for (int v = 0; v < n; ++v) if (gamma[(size_t)v * k + col[v]]) moving.push_back(v);
        int cv = -1, cc = -1, cd = 0, ties = 0;
        for (int v : moving) {
            const int* row = &gamma[(size_t)v * k];
            int here = row[col[v]];
            for (int c = 0; c < k; ++c) {
                if (c == col[v]) continue;
                int delta = row[c] - here;
                if (tabu[(size_t)v * k + c] >= step && conflicts + delta >= bestc) continue;
                if (cv < 0 || delta < cd) { cv = v; cc = c; cd = delta; ties = 1; }
                else if (delta == cd && rng.below(++ties) == 0) { cv = v; cc = c; }
            }
        }
        if (cv < 0) {
            cv = moving[rng.below((uint32_t)moving.size())];
            cc = (int)rng.below((uint32_t)k);
            if (cc == col[cv]) cc = (cc + 1) % k;
            cd = gamma[(size_t)cv * k + cc] - gamma[(size_t)cv * k + col[cv]];
        }
        int old = col[cv];
        tabu[(size_t)cv * k + old] = step + 7 + rng.below(10) + (long long)moving.size() / 2;
        col[cv] = cc;
        for (int i = offsets[cv]; i < offsets[cv + 1]; ++i) {
            int u = nbrs[i];
            gamma[(size_t)u * k + old]--;
            gamma[(size_t)u * k + cc]++;
        }
        conflicts += cd;
        if (conflicts < bestc) { bestc = conflicts; best = col; }
    }
    if (conflicts == 0) best = col;
    std::memcpy(colour, best.data(), sizeof(int32_t) * n);
    if (used) *used = step;
    return bestc;
}
