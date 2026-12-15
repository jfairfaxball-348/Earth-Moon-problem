/*
 * bipfilter.c -- bipartite Euler filter for complements of graph6 graphs H.
 *
 * For disjoint vertex sets A, B of G = complement(H), the edges of G between A
 * and B form a bipartite subgraph; each page restricted to it is a planar
 * bipartite graph, with at most 2k-4 edges on k >= 3 vertices.  So a biplanar
 * G satisfies   e_G(A,B) <= 4(|A|+|B|) - 8   whenever |A|+|B| >= 3.
 * (Vertices of A u B not incident with a cross edge only weaken the bound.)
 *
 * Search: false-twin classes of H are cliques of G with equal neighbourhoods;
 * A, B are described by counts (a_i, b_i), a_i + b_i <= m_i, per class i.
 * Every count vector is tried (exhaustive over this description).  Output per
 * graph: "X g6 A-mask B-mask violation" for the best violation found, or
 * "P g6 best" when no violation exists.  The masks are explicit vertex sets,
 * so an exclusion is checked by counting edges.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static unsigned hadj[32];
static int N, K;
static int cls[32][32], csz[32];
static int qadj[32][32];      /* classes joined in G */
static int SA[32], SB[32];
static int ca[32], cb[32];
static int best, bestA[32], bestB[32];

static void parse(const char *s) {
    N = s[0] - 63;
    memset(hadj, 0, sizeof hadj);
    const char *p = s + 1;
    int x = 0, b = 0;
    for (int j = 1; j < N; j++)
        for (int i = 0; i < j; i++) {
            if (b == 0) { x = *p++ - 63; b = 6; }
            b--;
            if ((x >> b) & 1) { hadj[i] |= 1u << j; hadj[j] |= 1u << i; }
        }
}

static void rec(int i, int f, int tot) {
    if (i == K) {
        if (tot >= 3 && f + 8 > best) {
            best = f + 8;
            memcpy(bestA, ca, sizeof ca); memcpy(bestB, cb, sizeof cb);
        }
        return;
    }
    int m = csz[i];
    for (int a = 0; a <= m; a++)
        for (int b = 0; a + b <= m; b++) {
            int df = a * b - 4 * (a + b) + a * SB[i] + b * SA[i];
            ca[i] = a; cb[i] = b;
            if (a || b)
                for (int j = i + 1; j < K; j++) if (qadj[i][j]) { SA[j] += a; SB[j] += b; }
            rec(i + 1, f + df, tot + a + b);
            if (a || b)
                for (int j = i + 1; j < K; j++) if (qadj[i][j]) { SA[j] -= a; SB[j] -= b; }
        }
}

int main(void) {
    char line[512];
    while (fgets(line, sizeof line, stdin)) {
        line[strcspn(line, "\r\n")] = 0;
        if (!line[0] || line[0] == '>') continue;
        parse(line);
        /* false-twin classes */
        K = 0;
        int seen[32] = {0};
        for (int v = 0; v < N; v++) {
            if (seen[v]) continue;
            csz[K] = 0;
            for (int w = v; w < N; w++)
                if (!seen[w] && hadj[w] == hadj[v]) { seen[w] = 1; cls[K][csz[K]++] = w; }
            K++;
        }
        for (int i = 0; i < K; i++)
            for (int j = 0; j < K; j++)
                qadj[i][j] = (i != j) && !((hadj[cls[i][0]] >> cls[j][0]) & 1);
        memset(SA, 0, sizeof SA); memset(SB, 0, sizeof SB);
        best = -1000000;
        rec(0, 0, 0);
        unsigned Am = 0, Bm = 0;
        for (int i = 0; i < K; i++) {
            for (int t = 0; t < bestA[i]; t++) Am |= 1u << cls[i][t];
            for (int t = 0; t < bestB[i]; t++) Bm |= 1u << cls[i][bestA[i] + t];
        }
        if (best > 0) printf("X %s %u %u %d\n", line, Am, Bm, best);
        else printf("P %s %d\n", line, best);
        fflush(stdout);
    }
    return 0;
}
