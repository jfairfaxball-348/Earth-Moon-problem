/*
 * mtfgen.c -- maximal triangle-free graphs through a maximum-degree vertex.
 *
 * Usage:  geng -t -D<d-1> <r> | mtfgen n d amax emin emax > out.g6
 *         with r = n - 1 - d.
 *
 * Lemma (proved in ORDER18.md).  Let H be a maximal triangle-free graph on n
 * vertices, v a vertex of maximum degree d, N = N(v), R = V - N[v], Q = H[R].
 * Then Q is triangle-free with max degree <= d-1, and for every x in N the set
 * S_x = N(x) cap R is a MAXIMAL independent set of Q with |S_x| <= d-1; every
 * w in R lies in at least one S_x; every non-adjacent pair of Q without a
 * common Q-neighbour lies in a common S_x.  Conversely every such (Q, multiset
 * {S_x}) gives a maximal triangle-free graph with max degree d.
 *
 * For every input Q (all labelled as read) this program enumerates every
 * multiset of d maximal independent sets satisfying the conditions, the degree
 * cap deg_H <= d, emin <= e(H) <= emax and alpha(H) <= amax, and writes H in
 * graph6 (v = 0, N = 1..d, R = d+1..n-1).  Isomorphic outputs are removed
 * downstream (nauty shortg/labelg).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef unsigned int u32;
static int n, d, amax, emin, emax, r;
static u32 qadj[32];
static int qdeg[32], qe;
static u32 mis[4096];
static int misz[4096], nmis;
static int sufmax[4097];
static int cap[32];
static int mult[32];
static int chosen[16];
static u32 badpair_a[1024], badpair_b[1024];
static int nbad;
static long long leaves = 0, outputs = 0, qcount = 0;
static u32 hadj[64];

static int popc(u32 x) { return __builtin_popcount(x); }

static int read_g6(const char *s, int *nn, u32 *adj) {
    int m = s[0] - 63;
    if (m < 0 || m > 31) return 0;
    *nn = m;
    for (int i = 0; i < m; i++) adj[i] = 0;
    int k = 0;
    const char *p = s + 1;
    int bit = 0, byte = 0;
    for (int j = 1; j < m; j++)
        for (int i = 0; i < j; i++) {
            if (bit == 0) { byte = (*p ? *p++ : 63) - 63; bit = 6; }
            bit--;
            if ((byte >> bit) & 1) { adj[i] |= 1u << j; adj[j] |= 1u << i; }
            k++;
        }
    return 1;
}

static void write_g6(int nn, u32 *adj) {
    char buf[256];
    int pos = 0;
    buf[pos++] = (char)(nn + 63);
    int bit = 6, byte = 0;
    for (int j = 1; j < nn; j++)
        for (int i = 0; i < j; i++) {
            bit--;
            if ((adj[i] >> j) & 1) byte |= 1 << bit;
            if (bit == 0) { buf[pos++] = (char)(byte + 63); byte = 0; bit = 6; }
        }
    if (bit != 6) buf[pos++] = (char)(byte + 63);
    buf[pos++] = '\n';
    buf[pos] = 0;
    fputs(buf, stdout);
}

/* independence number of graph on nn<=32 vertices, restricted to set P */
static int alpha_rec(u32 P, const u32 *adj) {
    if (!P) return 0;
    /* pick vertex of max degree within P; branch */
    int best = -1, bd = -1;
    u32 t = P;
    while (t) {
        int v = __builtin_ctz(t); t &= t - 1;
        int dv = popc(adj[v] & P);
        if (dv > bd) { bd = dv; best = v; }
    }
    if (bd == 0) return popc(P);
    u32 bv = 1u << best;
    int a1 = 1 + alpha_rec(P & ~bv & ~adj[best], adj);
    int a2 = alpha_rec(P & ~bv, adj);
    return a1 > a2 ? a1 : a2;
}

static void leaf(void) {
    leaves++;
    int s = 0;
    for (int i = 0; i < d; i++) s += misz[chosen[i]];
    int e = d + qe + s;
    if (e < emin || e > emax) return;
    for (int w = 0; w < r; w++) if (mult[w] < 1) return;
    for (int b = 0; b < nbad; b++) {
        u32 pm = badpair_a[b] | badpair_b[b];
        int ok = 0;
        for (int i = 0; i < d; i++) if ((mis[chosen[i]] & pm) == pm) { ok = 1; break; }
        if (!ok) return;
    }
    /* build H: v=0, x_i = 1..d, w_j = d+1+j */
    for (int i = 0; i < n; i++) hadj[i] = 0;
    for (int i = 0; i < d; i++) { hadj[0] |= 1u << (1 + i); hadj[1 + i] |= 1u; }
    for (int i = 0; i < d; i++) {
        u32 S = mis[chosen[i]];
        while (S) {
            int w = __builtin_ctz(S); S &= S - 1;
            hadj[1 + i] |= 1u << (d + 1 + w);
            hadj[d + 1 + w] |= 1u << (1 + i);
        }
    }
    for (int w = 0; w < r; w++) hadj[d + 1 + w] |= qadj[w] << (d + 1);
    /* sanity: degrees */
    for (int i = 0; i < n; i++) if (popc(hadj[i]) > d) { fprintf(stderr, "deg bug\n"); exit(2); }
    u32 all = (n == 32) ? 0xffffffffu : ((1u << n) - 1);
    if (alpha_rec(all, hadj) > amax) return;
    outputs++;
    write_g6(n, hadj);
}

static void dfs(int i, int start, int cursum, u32 fullmask, int needsum) {
    if (i == d) { leaf(); return; }
    int rem = d - i;
    for (int k = start; k < nmis; k++) {
        if (cursum + rem * sufmax[k] < needsum) return; /* sufmax non-increasing in k */
        u32 S = mis[k];
        if (S & fullmask) continue;
        /* coverage feasibility: uncovered vertices after this choice must be coverable */
        chosen[i] = k;
        u32 nf = fullmask;
        u32 t = S;
        while (t) { int w = __builtin_ctz(t); t &= t - 1; mult[w]++; if (mult[w] >= cap[w]) nf |= 1u << w; }
        /* uncovered count bound */
        int unc = 0;
        for (int w = 0; w < r; w++) if (mult[w] == 0) unc++;
        if (unc <= (rem - 1) * (d - 1))
            dfs(i + 1, k, cursum + misz[k], nf, needsum);
        t = S;
        while (t) { int w = __builtin_ctz(t); t &= t - 1; mult[w]--; }
    }
}

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "usage: mtfgen n d amax emin emax\n"); return 1; }
    n = atoi(argv[1]); d = atoi(argv[2]); amax = atoi(argv[3]); emin = atoi(argv[4]); emax = atoi(argv[5]);
    r = n - 1 - d;
    if (n > 31 || r < 1 || d > 15) { fprintf(stderr, "bad params\n"); return 1; }
    char line[512];
    while (fgets(line, sizeof line, stdin)) {
        int len = strlen(line);
        while (len && (line[len - 1] == '\n' || line[len - 1] == '\r')) line[--len] = 0;
        if (!len || line[0] == '>') continue;
        int rr;
        if (!read_g6(line, &rr, qadj) || rr != r) { fprintf(stderr, "bad Q %s\n", line); return 1; }
        qcount++;
        qe = 0;
        int bad = 0;
        for (int w = 0; w < r; w++) {
            qdeg[w] = popc(qadj[w]); qe += qdeg[w];
            cap[w] = d - qdeg[w];
            if (cap[w] < 1) bad = 1;
        }
        qe /= 2;
        if (bad) continue;
        /* triangle-free check */
        for (int a = 0; a < r && !bad; a++)
            for (int b = a + 1; b < r; b++)
                if (((qadj[a] >> b) & 1) && (qadj[a] & qadj[b])) { bad = 1; break; }
        if (bad) { fprintf(stderr, "Q not triangle-free\n"); return 1; }
        /* alpha(Q) <= amax-1 (v joins any independent set of Q) */
        u32 allq = (1u << r) - 1;
        if (alpha_rec(allq, qadj) > amax - 1) continue;
        /* maximal independent sets of size <= d-1 */
        nmis = 0;
        for (u32 S = 1; S <= allq; S++) {
            int indep = 1;
            u32 t = S;
            while (t) { int w = __builtin_ctz(t); t &= t - 1; if (qadj[w] & S) { indep = 0; break; } }
            if (!indep) continue;
            int maximal = 1;
            for (int w = 0; w < r; w++)
                if (!((S >> w) & 1) && !(qadj[w] & S)) { maximal = 0; break; }
            if (!maximal) continue;
            if (popc(S) > d - 1) continue;
            mis[nmis] = S; misz[nmis] = popc(S); nmis++;
        }
        /* sort by size descending so that the suffix-max bound is valid */
        for (int a = 0; a < nmis; a++)
            for (int b = a + 1; b < nmis; b++)
                if (misz[b] > misz[a] || (misz[b] == misz[a] && mis[b] < mis[a])) {
                    u32 tm = mis[a]; mis[a] = mis[b]; mis[b] = tm;
                    int ts = misz[a]; misz[a] = misz[b]; misz[b] = ts;
                }
        sufmax[nmis] = 0;
        for (int k = nmis - 1; k >= 0; k--) sufmax[k] = misz[k] > sufmax[k + 1] ? misz[k] : sufmax[k + 1];
        /* bad pairs: non-adjacent, no common Q-neighbour */
        nbad = 0;
        for (int a = 0; a < r; a++)
            for (int b = a + 1; b < r; b++)
                if (!((qadj[a] >> b) & 1) && !(qadj[a] & qadj[b])) {
                    badpair_a[nbad] = 1u << a; badpair_b[nbad] = 1u << b; nbad++;
                }
        for (int w = 0; w < r; w++) mult[w] = 0;
        int needsum = emin - d - qe;
        dfs(0, 0, 0, 0, needsum);
    }
    fprintf(stderr, "mtfgen n=%d d=%d: Q read %lld, leaves %lld, outputs %lld\n", n, d, qcount, leaves, outputs);
    return 0;
}
