/*
 * mtffilter.c -- pass through graph6 graphs that are maximal triangle-free,
 * have max degree <= D, independence number <= amax and emin <= e <= emax.
 * Written independently of mtfgen.c (direct check of the definitions) and
 * used only to validate mtfgen at orders where geng -t is exhaustive.
 * Usage: geng -t n | mtffilter D amax emin emax
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int adjm[32][32];
static int N;

static int parse(const char *s) {
    N = s[0] - 63;
    memset(adjm, 0, sizeof adjm);
    const char *p = s + 1;
    int x = 0, b = 0;
    for (int j = 1; j < N; j++)
        for (int i = 0; i < j; i++) {
            if (b == 0) { x = *p++ - 63; b = 6; }
            b--;
            if ((x >> b) & 1) adjm[i][j] = adjm[j][i] = 1;
        }
    return N;
}

/* brute-force alpha via simple recursion over vertex order */
static int best;
static void rec(int v, int *sel, int k) {
    if (k + (N - v) <= best) return;
    if (v == N) { if (k > best) best = k; return; }
    int ok = 1;
    for (int i = 0; i < k; i++) if (adjm[sel[i]][v]) { ok = 0; break; }
    if (ok) { sel[k] = v; rec(v + 1, sel, k + 1); }
    rec(v + 1, sel, k);
}

int main(int argc, char **argv) {
    int D = atoi(argv[1]), amax = atoi(argv[2]), emin = atoi(argv[3]), emax = atoi(argv[4]);
    char line[512];
    long long in = 0, out = 0;
    while (fgets(line, sizeof line, stdin)) {
        if (line[0] == '>') continue;
        line[strcspn(line, "\r\n")] = 0;
        if (!line[0]) continue;
        in++;
        parse(line);
        int e = 0, ok = 1;
        for (int i = 0; i < N && ok; i++) {
            int dg = 0;
            for (int j = 0; j < N; j++) dg += adjm[i][j];
            e += dg;
            if (dg > D) ok = 0;
        }
        e /= 2;
        if (!ok || e < emin || e > emax) continue;
        for (int i = 0; i < N && ok; i++)
            for (int j = i + 1; j < N && ok; j++) {
                int common = 0;
                for (int k = 0; k < N; k++) if (adjm[i][k] && adjm[j][k]) common = 1;
                if (adjm[i][j] && common) ok = 0;      /* triangle */
                if (!adjm[i][j] && !common) ok = 0;    /* not maximal */
            }
        if (!ok) continue;
        int sel[32];
        best = 0;
        rec(0, sel, 0);
        if (best > amax) continue;
        out++;
        puts(line);
    }
    fprintf(stderr, "mtffilter: in %lld out %lld\n", in, out);
    return 0;
}
