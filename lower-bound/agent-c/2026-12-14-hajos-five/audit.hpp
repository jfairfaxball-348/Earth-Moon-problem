#pragma once
// The audit assigns the other arm first and uses decreasing labels.
// Check the class transpositions used on the marked side explicitly.
template <class Func> void omissions(const G &g, Mask base, int a, Func visit) {
    Mask singles = bit(a) | base;
    vector<Mask> parts;
    Mask pool = g.all() & ~base;
    while (pool) {
        int x = hi(pool);
        Mask W = bit(x);
        if (!(bit(x) & singles))
            EACH(y, pool & ~singles) {
                if ((g.a[x] | bit(x) | bit(y)) != (g.a[y] | bit(x) | bit(y)))
                    continue;
                auto sw = [&](int v) { return v == x ? y : v == y ? x : v; };
                EACH(i, g.all()) EACH(j, g.all()) assert(g.has(i, j) == g.has(sw(i), sw(j)));
                W |= bit(y);
            }
        parts.push_back(W);
        pool &= ~W;
    }
    auto rec = [&](auto &&self, int i, Mask W) -> void {
        if (i == (int)parts.size()) {
            if (popcount(W) <= highK)
                visit(W ^ base);
            return;
        }
        for (Mask m = parts[i];; m &= m - 1) {
            self(self, i + 1, W ^ parts[i] ^ m);
            if (!m)
                break;
        }
    };
    rec(rec, 0, g.all());
}

void complete(const Side &, const Side &, int *, Mask, int, Counts &);

void reverseMatch(Part P, Part Q, int k, bool flip, Counts &count) {
    auto &A = sides[P.id], &B = sides[Q.id];
    const G &g = A.g, &h = B.g;
    int target = 6 * k - 12 - A.d - B.d;
    int ab = min(A.d, Q.edges - target);
    int ba = min(B.d, P.edges - target);
    if (min(ab, ba) < 0)
        return;
    int f[25];
    fill_n(f, h.n, -1);
    Mask used = 0, taken = 0;
    auto seed = [&](int s, int t) {
        if (used & bit(s))
            return f[s] == t;
        if (taken & bit(t))
            return false;
        f[s] = t;
        used |= bit(s);
        taken |= bit(t);
        return true;
    };
    if (!seed(B.p, flip ? A.q : A.p) || !seed(B.q, flip ? A.p : A.q) || !seed(B.r, A.r))
        return;
    EACH(s, used) EACH(t, used & rangeMask(s)) {
        int x = f[s], y = f[t];
        if (h.has(s, t) && A.forbidden.has(x, y))
            return;
        if (g.has(x, y) && B.forbidden.has(s, t))
            return;
        ab -= h.has(s, t) && !g.has(x, y);
        ba -= g.has(x, y) && !h.has(s, t);
    }
    if (min(ab, ba) < 0)
        return;
    ++count.tried;
    // Order source cells by decreasing internal degree, with largest labels first.
    Mask parts[25];
    int n = 0;
    Mask rest = Q.W & ~used;
    while (rest) {
        int v = hi(rest);
        Mask m = bit(v);
        if (v != B.a)
            EACH(w, rest & ~bit(B.a)) if (h.twins(v, w)) m |= bit(w);
        rest ^= m;
        int j = n++;
        int d = popcount(h.a[v] & Q.W);
        while (j && popcount(h.a[hi(parts[j - 1])] & Q.W) < d) {
            parts[j] = parts[j - 1];
            --j;
        }
        parts[j] = m;
    }
    Mask cells[25];
    int u = 0;
    rest = P.W & ~taken;
    while (rest) {
        int x = hi(rest);
        Mask m = bit(x);
        if (x != A.a)
            EACH(y, rest & ~bit(A.a)) if (g.twins(x, y)) m |= bit(y);
        rest ^= m;
        cells[u++] = m;
    }
    int order[25], m = 0;
    bool fresh[25] = {};
    for (int j = 0; j < n; j++) {
        fresh[m] = true;
        for (Mask C = parts[j]; C; C ^= bit(hi(C)))
            order[m++] = hi(C);
    }
    auto rec = [&](auto &&self, int pos, Mask placed, Mask occupied, int right, int left,
                   int floor) -> void {
        if (pos == m) {
            if (f[B.a] == A.a)
                return;
            if (f[B.a] >= 0) {
                auto bridge = pairSet(f[B.a], A.a);
                if (bridge != A.e && edge(A.forbidden, bridge))
                    return;
            }
            EACH(v, placed) if (f[v] == A.a) {
                auto bridge = pairSet(v, B.a);
                if (bridge != B.e && edge(B.forbidden, bridge))
                    return;
            }
            ++count.mapped;
            complete(A, B, f, Q.W, k, count);
            EACH(i, h.all() & ~Q.W) f[i] = -1;
            return;
        }
        int i = order[pos];
        Mask r = mapped(h.a[i] & placed, f), b = mapped(B.forbidden.a[i] & placed, f);
        int need = popcount(h.a[i] & Q.W & ~placed);
        for (int j = fresh[pos] ? 0 : floor; j < u; j++) {
            Mask free = cells[j] & ~occupied;
            if (!free)
                continue;
            int x = hi(free);
            if ((i == B.a && x == A.a) || (g.a[x] & b) || (A.forbidden.a[x] & r))
                continue;
            int rx = right - popcount(r & ~g.a[x]), lx = left - popcount(g.a[x] & occupied & ~r);
            int have = popcount(g.a[x] & P.W & ~occupied);
            if (rx < max(0, need - have) || lx < max(0, have - need))
                continue;
            f[i] = x;
            self(self, pos + 1, placed | bit(i), occupied | bit(x), rx, lx, j);
            f[i] = -1;
        }
    };
    rec(rec, 0, used, taken, ab, ba, 0);
}
